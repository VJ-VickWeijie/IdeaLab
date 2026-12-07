# M4-P05｜工作流契约

## 1. 目的与非目标

此契约描述如何把一个手动提交的合成事件转换为受控计划。它不创建通用自动化平台，也不实现真实 SAP/企业流程。默认结果是 `planned`，不会写源文件、发通知或调用网络。写入仅作为未来个人临时副本中的受限模拟阶段。

## 2. 输入契约

输入来自 [`../data/events.jsonl`](../data/events.jsonl)，每行是独立 JSON 对象：

| 字段 | 类型 | 要求 | 用途 |
|---|---|---|---|
| `event_id` | string | 必填、在 fixture 内唯一 | 审计标识；相同事件重放时不改变 |
| `logical_operation_id` | string | 必填；合法重传的 operation ID 保持不变 | 业务意图标识；多个投递 event 可指向同一逻辑操作 |
| `event_type` | enum | `summarize` / `simulate-write` / `simulate-failure` | allowlist 决定流程分支 |
| `record_id` | string | 必须命中 `records.json` 中的合成 ID | 绑定数据，不接受任意文件路径 |
| `record_version` | integer | 正整数 | 防止旧事件覆盖新记录 |
| `requested_action` | enum | 有限动作之一 | 与审批范围匹配；不是用户可拼装的命令 |
| `idempotency_key` | string | 稳定、非秘密 | 去重及重放识别；演练中可人工核算 |
| `requested_at` | ISO 8601 string | 含时区 | 记录事件先后；不作为权限授权依据 |
| `simulate_error` | enum/null | 只允许合成故障类别 | 控制失败演练；不得包含脚本或任意输入 |
| `approval_fixture_ref` | relative fixture ref/null | 可选，仅允许指向项目内静态合成夹具；执行器不得将它当授权 | 纸面状态机推演关联 |
| `scenario_precondition` | enum/null | 可选，必须在场景 allowlist 内；不得由用户自由写入 | 描述纸面情景的假设起点 |

未知 event type、未知 record ID、非正版本、重复 event ID 但内容不同、无效 key 或不允许字段必须在任何动作之前拒绝。输入不能包含 shell 命令、URL、磁盘路径、令牌或任意 PowerShell 片段。

## 3. 输出契约

每次处理返回一个 `run_record`，结构参见 [`../templates/run-record.json`](../templates/run-record.json)：

- `run_id`：本次调度尝试的合成/本地 ID。
- `event_id` 和 `idempotency_key`：与输入关联，但不得伪造为实际执行 ID。
- `state`：状态机中的一个受控值。
- `plan`：计划动作的枚举与目标相对路径；dry-run 只产生计划。
- `attempts`：实际已发生的尝试数，未执行则为 0。
- `approval_ref`：审批记录 ID 或 null；null 不得被解释为默认同意。
- `reason_code`：拒绝、失败或暂停的机器可读原因。
- `started_at` / `finished_at`：仅在真实运行时填写实际时间；设计稿中留空。
- `evidence_refs`：只放本地证据文件的相对引用，不能携带个人绝对路径。

## 4. 幂等键设计

教学建议：`sha256(logical_operation_id + "|" + event_type + "|" + record_id + "|" + record_version + "|" + requested_action)`，经过规范序列化后计算。`event_id` 是一次投递/审计 ID，投递重试时可能变化；逻辑操作 ID 与业务意图保持不变，因此两个 ID 不可混为一谈。若不使用哈希，也可采用这些稳定字段组成的显式 key。不得把当前时间、随机 UUID 或运行次数加入幂等键，否则每次重放都成为“新动作”。

幂等键用于识别重复意图，不证明写入成功。只有在状态日志能证明某操作已完成，且目标输出与该 key 绑定时，重放才可返回“已有结果”。若状态与文件不一致或记录缺失，则停止进入 `needs-review`，不得推测成功或再写一次。

## 5. 执行策略顺序

1. 读取事件字节并解析 JSON；拒绝 schema 外字段/格式。
2. 在固定 fixture 清单查 `record_id`；不得以输入拼接路径。
3. 比较版本与 event ID；检查相同 key 的持久状态。
4. 生成只读 plan，列出 action enum、源记录 ID、目标目录 ID、预期写入数、必要审批字段。
5. 以 `dry_run=true` 返回 `planned` 并结束。默认值永远是 true。
6. 若请求实际模拟写入，必须有现场新建的受限临时根路径、范围相符且未过期的独立审批记录和显式二次开关。项目内 `approval_fixture_ref` 与任何 fixture 绝不能满足该实际审批门；缺一项都以阻断 reason 结束，不触碰磁盘。
7. 每次动作前再次验证目标位于新建个人临时根目录之内且不会覆盖已存在文件。拒绝路径跳转、UNC/network share、系统目录和路径重解析异常。
8. 写完一个原子化的小步骤，立刻记录 checkpoint；不一次执行整批无检查动作。
9. 发生可重试失败时检查 key 与实际输出，再按有上限的退避策略重试；未知结果或非幂等动作不自动重试。
10. 最后比较运行状态、文件清单和 dry-run 计划；任何不一致都标 `needs-review`。

上述顺序是规范，不对应任何已经执行的产品命令。

## 6. 安全不变量

- 用户输入与审批均是数据，不是权限本身；系统配置/权限策略才决定可执行范围。
- 第一次交付只允许 dry-run；执行标志必须显式，审批单独验证。
- 同一 key 的 `completed` 操作不会再次产生副作用。
- 事件数据不能指定任意文件路径或命令。
- 最大重试次数固定有界；错误未知时 fail closed。
- 单次写入不得越出个人练习目录；不覆盖源文件。
- 当前版本不含通知、HTTP、邮件、SAP、GitHub 写入或任务调度动作。
- 记录尽量用 ID 和摘要，不持久化秘密或完整业务正文。

## 7. 预期状态映射

逐事件的预期可见 [`../answers/expected-outcomes.md`](../answers/expected-outcomes.md)。事件 fixture 的输出仅为人工预期，不是模拟器运行实际输出。

### EVT-006 的两种解释边界

- **纸面状态机情景：** `scenario_precondition=paper-only-prior-write-attempt-assumed` 和 `approval_fixture_ref` 仅用于练习者推演“已假设通过审批、已假设尝试写入、结果未知”的恢复分支。纯纸面评估器可读其字段进行状态推演，但真实副作用执行器必须忽略该引用；合成 approval 不授予权限，项目也没有实际产生输出。
- **实际执行门：** 如果未来学习者真的尝试执行 `copy-summary`，静态合成夹具一律不算现场审批。缺少当前、独立、绑定具体计划摘要/目标目录的真实审批时，状态应为 `blocked`，写入动作不得开始。只有一个已经有可验证写入尝试记录的运行，才可在现场审批合规后把不确定结果分类为 `needs-review`。
- 两条是不同证据域：答案中的 `needs-review` 只是纸面前提下的状态演算；实际运行状态依旧 `not-run`。

