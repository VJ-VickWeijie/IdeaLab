---
id: AM-05-04
title: 幂等、重试与持久状态
module: "05"
lesson: "04"
prerequisites: [AM-05-03, AM-03-08]
capability_tags: [AUTO, SAFE]
reading_minutes: 35
practice_minutes: 60
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: RFC 9110 §9.2.2 Idempotent Methods
    url: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2
    source_version: "RFC 9110, June 2022"
    checked_on: 2026-12-07
    source_type: official
  - title: RFC 9110 §13 Conditional Requests
    url: https://www.rfc-editor.org/rfc/rfc9110.html#section-13
    source_version: "RFC 9110, June 2022"
    checked_on: 2026-12-07
    source_type: official
  - title: GitHub Actions workflow syntax
    url: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: official
---

# AM-05-04｜幂等、重试与持久状态

> 适用对象：需要让定时任务、批处理或 AI 工作流在超时、重启后安全继续的学习者　理论阅读：约 35 分钟　个人实操：约 60 分钟（未运行）
> 能力映射：AUTO、SAFE　前置课程：[AM-05-03](AM-05-03-workflow-orchestration-state.md)、[AM-03-08](../03-tasks-agents/AM-03-08-retry-recovery.md)

## 1. 学习目标与前置知识

完成本课后，你应能：

1. 用“同一输入执行一次或多次，目标状态相同”定义任务幂等，而不把“脚本没报错”当作幂等证明。
2. 为合成批次定义稳定的 run_id / idempotency_key，把已完成检查点写入本地状态文件。
3. 区分可重试的暂时故障、需要人工处理的永久故障和结果未知的超时，并设计有限次数退避。
4. 用前后状态对比说明重跑为何不会产生重复副作用，并保留恢复记录。

前置知识：[AM-05-03](AM-05-03-workflow-orchestration-state.md) 的工作流状态传递、[AM-03-08](../03-tasks-agents/AM-03-08-retry-recovery.md) 的暂停/交接。只需个人 Windows 与文本编辑器/PowerShell；无需 GitHub 凭据、API、NAS、SAP 或网络。最低验收：提交一份合成任务状态机、幂等键规则、两次相同输入的预期状态对照，以及“写入后回执丢失”的恢复方案。

## 2. 基本概念与专业术语

- **Idempotency（幂等）**：重复执行同一请求所要求的目标效果，与执行一次相同。RFC 9110 的定义限定在用户请求的意图效果，不保证每个旁路日志或实现副作用只发生一次。
- **At-least-once delivery（至少一次投递）**：故障恢复可能重送任务，因此消费者要能识别重复任务。
- **Exactly-once effect（恰好一次效果）**：业务状态、去重记录和副作用共同设计的目标；不能只凭队列或重试库宣称“恰好执行一次”。
- **Idempotency key（幂等键）**：在业务定义的重复范围内唯一且稳定的请求标识，如 task-id + source-version + operation。同一逻辑重试复用旧键；新版本或新意图必须产生新键。
- **Checkpoint（检查点）**：持久化的已完成阶段及输入/输出摘要，使进程中断后可判断从哪里继续。
- **Retry / backoff（重试/退避）**：遇到临时错误后等待再试；指数退避可加随机抖动，但需有上限、截止时间和总尝试数。
- **Unknown outcome（结果未知）**：请求可能已生效、但调用方未收到确认。先按键/目标状态查询，再决定重试，不能盲目重复非幂等写入。
- **Compensation（补偿）**：用另一个业务动作纠正已发生效果，不等同于恢复数据库或文件的原始快照。

## 3. 底层运作原理

把一次自动任务看作“输入身份 + 目标状态 + 持久状态 + 副作用”的组合。推荐状态为 planned → running → completed，并额外明确 retryable-failed、needs-review 和 cancelled。启动时读取状态；若同一 key 已 completed，返回原结果而不再写入；若 running 超过租约，应先检查目标状态，而不是假定失败。

~~~text
接收 (key, input_version)
        ↓
持久记录 planned ──校验权限/输入──→ running
        ↓                              ↓
同 key 已完成则返回旧结果          执行可重复或可核验操作
                                       ↓
                         保存目标状态 → completed + 结果摘要
                         失败/超时 → 查询目标/键 → retry 或人工介入
~~~

如果外部写入成功、状态文件尚未落盘时崩溃，重启后本地状态不够；必须用目标系统的幂等键、条件更新、可查回执或操作前后核验，协调跨系统状态。RFC 9110 将 PUT、DELETE 和 safe 方法定义为幂等方法，但强调应用效果由资源语义决定；DELETE 也不等于后端所有副本已物理清除。不能从 HTTP method 名称推断自定义 API 的业务副作用。

教学伪代码：

~~~text
key = stable(task_id, input_version, operation)
if state[key] == completed: return saved_result
if state[key] == running: inspect_target_before_retry
persist(running, attempt+1)
try:
    result = apply_operation_with_key(key)
    verify_target_state(result)
    persist(completed, result_reference)
except timeout:
    outcome = query_target_by_key_or_state(key)
    if outcome == applied: persist(completed, outcome)
    elif outcome == not_applied and within_retry_budget: schedule_retry
    else: persist(needs_review)
~~~

只对暂时性错误重试；输入校验、权限不足、格式错误通常应失败关闭。退避不能无限延长任务，也不能因重试而扩大权限。

## 4. 主流工具及技术方案比较

| 方案 | 优点 | 限制与前提 | 合适场景 |
|---|---|---|---|
| 单机脚本 + JSON 状态文件 | 易读、零服务依赖、适合个人合成练习。 | 并发写入、断电、文件损坏和多机共享需额外处理；不构成数据库事务。 | 小规模个人流程、dry-run。 |
| SQLite/本地事务库 | 可将去重记录和状态更新放进事务，支持查询。 | 外部副作用与数据库不在同一事务；备份/锁需设计。 | 单机结构化作业。 |
| 队列 + 消费者去重 | 适用于可重投消息和横向扩展。 | broker 的投递保证不自动让业务操作恰好一次；保留期和幂等键存储关键。 | 多工作节点的服务系统。 |
| 目标 API 原生 idempotency key / 条件写入 | 可在服务边界防止重复请求，且能查询冲突。 | 各厂商支持、键保留时间和语义不同；需核对当前 API 文档和账户能力。 | 有明确 API 契约的受控集成。 |
| GitHub Actions concurrency / workflow artifacts | 适合仓库 CI；可控制同一组工作流并发、保存作业输出。 | concurrency 不等于通用业务幂等；重跑/取消行为与副作用需分别设计。 | 只读校验、草稿产物、PR 检查。 |

本课选择“合成队列 + 本地状态文件”作为概念演练；需要并发、跨设备或外部写入时，应先评估事务/服务端去重并设审批，不应自行把教学 JSON 文件扩展到生产。

## 5. 贴合学习者需求的应用案例

**合成课程资料归档：** 每日扫描一个个人练习目录，把新版本课程索引写入 out/manifest.json。任务键为 lesson_id + Git commit SHA + index-schema-version。重跑相同 commit 不新增重复条目；新的 commit 会生成新版本。任务输出只写入临时 out-preview，人工检查后再替换个人副本。素材虚构，不包含 SAP 客户代码、企业项目资料或个人凭据。

AI-Workflow 多角色协作时，run_id 记录一次工作流，task_id 记录一个角色交付，输入摘要用于发现交接材料变化；同一 agent 因网络中断重试不应重复发 PR、覆盖他人文件或重复通知。Codex/CLI/API 工具的重试能力要分层核对：工具调用可能已产生副作用但响应未返回，必须先检查 GitHub 当前状态，再采取写入动作。

## 6. 公司阅读｜理论部分

在手机或电脑阅读即可。设一个批次有三份合成文件 A、B、C。脚本完成 A 和 B 后进程中断。若 checkpoint 只写“第 2 项已处理”，但输入目录排序后来改变，重启可能把不同文件当成 C，导致漏项或重复；用稳定文件 ID/内容版本绑定每个结果更可靠。

| 失败现象 | 先问的问题 | 建议动作 |
|---|---|---|
| 本地读文件临时被占用 | 目标状态有没有变化？ | 等待有限时间后重试读取。 |
| 请求超时、响应缺失 | 服务是否已接受写入？能否按 key 查询？ | 查询回执或目标状态，再决定重试/人工复核。 |
| 403/权限不足 | 权限是否被明确授权？ | 停止，不靠重复请求或管理员权限“修复”。 |
| 400/字段无效 | 输入契约是否错误？ | 记录错误、修正输入，避免自动重试原请求。 |
| 任务重复触发 | key 是否稳定？完成状态是否持久？ | 按 key 返回旧结果，保留 attempt 记录。 |

## 7. 回家实践｜实操步骤

### 环境和安全边界

- 只在个人 Windows 新临时目录开展纸面练习/以后个人练习；本课当前没有执行任何命令。只用手工构造的 SYN-ITEM-001/002，不连接 SAP、NAS、GitHub API、公司 VPN 或外部 API。
- 目录中仅放 input.json、state.json、results.json 和 run-log.jsonl。不要把 access token、真实文件路径、业务数据或人员信息写入日志。
- 停止条件：若执行步骤需要连接外部系统、使用真实凭据、覆盖已有目录或状态含义不清，切换为 dry-run 文本记录并请系统管理员评估。

### 操作步骤

1. 在个人临时路径手工建立两项输入，字段仅含 task_id、version、payload_hash，例如 SYN-ITEM-001、v1、h-demo-001。检查没有姓名、邮箱、客户号或真实路径。
2. 设计任务键 SYN-ITEM-001|v1|index-v1，在 state.json 写 planned。同一逻辑重试保留该键；改变版本或索引规则版本时生成新键。
3. 把 state 改为 running 并把 attempt 设为 1；将计划输出写到新的临时结果文件。不要覆盖已有真实数据。预期：任务记录与输入版本一一对应。
4. 模拟“输出已写、completed 尚未记录”这一故障窗口：保留 running，重新开始前先检查结果文件的 key、版本和摘要。如果一致，把任务标记为已完成；如果不一致，移到 needs-review，不重复应用写入。
5. 用完全相同的输入再模拟一次触发。预期：读取已完成键并复用结果摘要，不新增第二条业务结果；单独记录新的 attempt 检查事件。
6. 设计有限重试记录：仅将“临时文件占用”标 retryable，错误输入标 failed-permanent，未知外部写入结果标 needs-review。写出等待序列和最大重试数，超过边界转人工处理。
7. 对照两次状态与结果清单，形成状态转移表，并检查其中没有任何 API 调用或真实副作用。

上述为学习者将来操作步骤，本稿未执行；仅创建本课程不会创建、删除或修改用户文件。

### 清理与回退

练习若实际进行，只处理本次人工确认的唯一临时目录。清理前列出完整路径与文件名；不得使用不限定目录的递归删除。需要保留证据时先留存去敏文本版，再删除本地副本。状态不一致时停止，不通过重试掩盖差异。

## 8. 常见错误及解决方案

- **每次执行都生成新的 key →** 重试无法识别重复 → 对照稳定任务 ID、输入版本和操作类型 → 统一 key 算法并持久记录 → 已发生重复副作用时人工盘点后再修正。
- **把时间戳当成幂等键 →** 同一任务重试得到不同时间戳 → 比较重跑的业务输入 → 以逻辑任务身份/版本作键，时间只作运行元数据 → 输入版本无法识别时先补版本身份。
- **超时后盲目重发非幂等请求 →** 初次写入可能已成功 → 按服务文档查 key/状态/回执 → 只有确认未应用或服务端去重后才重试 → 无法查证则 needs-review。
- **先做外部副作用、后记录 checkpoint →** 进程崩溃留下未知状态 → 设计操作前意图记录和操作后目标核验 → 优先使用原生去重/条件写入 → 外部系统不可查时停止自动重试。
- **无限重试 →** 永久错误变成高频请求或资源耗尽 → 查看次数、耗时及错误类别 → 有限退避、抖动、总时限和人工队列 → 费用/限流不清时禁用外部重试。
- **并行运行共享 JSON 文件 →** 最后写入覆盖他人状态 → 检查并发与写锁/事务能力 → 单写者或选择事务存储 → 单机文件方案不支持安全并行时不要扩展使用。

## 9. 课后练习、参考答案与验收标准

**练习输入：** 虚构批次 R-17 有 3 个稳定项；第二项在“输出写入、状态提交”之间断电。设计重启流程，分别处理一次成功重跑、一次 403 和一次响应超时。

<details><summary>展开参考答案</summary>

每个项用 batch-id|item-id|source-version|operation-version 构成稳定 key，并持久保存输入摘要。重启时列出已有目标结果：若 key、版本及摘要匹配，核验后补 completed，不再次创建；无结果且确认请求未应用才有限重试。403 是权限错误，立刻停止并记录 needs-review，不能提高权限。响应超时先按幂等 key 查询：已应用则记录结果，未应用才在预算内重试，无法确认时不猜。每个判断记录时间、attempt、错误分类、核验依据和状态迁移。本示例是设计答案，不是运行结果。

</details>

**验收标准：** 提交 key 规则、状态图、三种故障决策表和至少两轮输入/输出对照；重跑相同 key 不新增业务结果；永久错误不重试；未知效果不盲写；日志不含秘密。没有输入版本/去重依据，或把静态设计称为实际系统恰好一次保证，不通过。

## 10. 知识延伸及跨领域应用

接 [AM-05-05](AM-05-05-scheduling-runtime.md) 的时间触发和 [AM-05-08](AM-05-08-approval-rollback-recovery.md) 的人工审批；后续 [AM-08-07](../08-ai-system-integration/AM-08-07-monitoring-backup-recovery.md) 可把检查点用于备份恢复。SAP 教学可用合成订单 ID 检验“重复导入不重复创建”的纯逻辑，但 Python/abaplint 只能验证其执行范围，不能替代 SAP ABAP Unit 或真实事务验证。ComfyUI 批量生成也可用输入 hash 防重复排队，但结果文件和 GPU 占用仍需核对实际工作流状态。

## 11. 官方参考资料、版本及核实日期

- [RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)：IETF HTTP Semantics，RFC 9110（2022-06）；幂等定义与安全重试边界；2026-12-07 核实。
- [RFC 9110 §13](https://www.rfc-editor.org/rfc/rfc9110.html#section-13)：IETF HTTP Semantics，RFC 9110；条件请求用于防止并发更新覆盖；2026-12-07 核实。
- [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)：GitHub Docs，具体页面版本未注明；记录 concurrency 等工作流语义，不能泛化为业务端幂等；2026-12-07 核实。

**待核实项：** 目标 API 是否支持幂等键、键保留期、请求重放语义和账户限制依实际厂商文档；GitHub Actions 并发/重跑的产品细节随文档变化，使用时重查。

### 实验与证据记录

- **检查项：** 同一 key 重跑与未知结果恢复的本地合成演练
- **状态：** not-run
- **日期：** 未运行
- **环境/版本：** 未执行；目标 Windows/PowerShell 版本待学习时记录
- **操作或命令：** 未执行
- **预期结果：** 相同输入复用唯一结果；未确认的外部效果进入人工复核
- **实际结果：** 未运行
- **证据位置与限制：** 待个人练习记录；RFC 概念引用不能证明某 API 或工作流已实现幂等。

