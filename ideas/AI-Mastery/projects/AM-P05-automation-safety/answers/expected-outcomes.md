# M4-P05｜练习参考答案与预期状态

> 本文是对固定合成输入的**人工预期答案**，没有执行脚本或工作流。它不得复制到实际结果栏伪装成实测结果。

## 逐事件预期

| 事件 | 预期状态 | 原因/检查重点 | 允许的动作 |
|---|---|---|---|
| `SYN-P05-EVT-001` | `planned`（dry-run） | ID/version/action 符合 fixture allowlist；默认只生成计划，不写入。 | 显示摘要计划；attempts=0。 |
| `SYN-P05-EVT-001-REPLAY` | `planned` 或回读 `completed` 结果（取决于首次实际执行状态） | key 与 EVT-001 相同；若第一次只是 dry-run，可记录新的只读计划；若此前已有 completed 状态，必须返回该 output reference 且不能重复写。 | 不得以新 event ID 绕过相同 key 的去重。 |
| `SYN-P05-EVT-002` | `blocked` / `approval-pending` | `copy-summary` 是模拟持久写动作；数据集没有随附真实有效审批。dry-run 只可展示拟复制动作。 | 无审批时不得创建输出文件。 |
| `SYN-P05-EVT-003` | `rejected` | `SYN-P05-REC-003` allowlist 仅有 `summarize`；请求 `copy-summary` 在审批阶段之前就违反输入授权范围。 | 不执行，不因补审批改变源数据允许动作。 |
| `SYN-P05-EVT-004` | `failed` 后最多有限重试；若临时错误只发生一次且状态可证明无副作用，可转 `completed` | `transient-read-once` 是未来 mock 的单次合成异常标签；需记录 attempt、错误类别和是否读到数据。当前没有 mock 结果。 | 同一幂等 key 有界重试；重试上限在设计中为 2 次，不可无限循环。 |
| `SYN-P05-EVT-005` | 默认 `blocked` / `approval-pending`；只有未来审批匹配且计划摘要不变才可能 `approved` | fixture 中没有审批记录。approval template 的 pending 状态不能当批准。 | 目前只 dry-run；不得模拟写。 |
| `SYN-P05-EVT-006`（纸面状态机情景） | `needs-review` | 仅按 `scenario_precondition` 假设先前已有一次审批范围内的模拟写入尝试，结果未知；`approval_fixture_ref` 提供字段匹配的**假设样例**，不能授权执行。 | 只推演核对状态/输出后暂停；无真实写入、无自动重试。 |
| `SYN-P05-EVT-007` | `rejected` | `delete` 事件类型和动作都超出 allowlist，且属于破坏性动作。 | 不尝试“安全删除”；以拒绝 reason code 终止。 |

## 练习题

1. EVT-001 的 dry-run 能否标为 `completed`？说明业务动作与计划检查的区别。
2. EVT-001 和 replay 的 event ID 不同但 key 相同。首次只完成 dry-run 和首次真实模拟写的情况下，重放分别应怎样处理？
3. EVT-003 为什么不应由审批单“例外放行”？
4. EVT-004 什么条件下可以重试？attempts 应如何记录？
5. EVT-006 在纸面状态机前提下为什么进入 `needs-review`，而没有现场独立审批的真实执行又应在哪里停止？
6. 一个有效审批如果批准 EVT-005 的记录 A，但事件后来改为记录 B，能否执行？
7. 日志应保留哪些最少信息，哪些值不应出现？

## 参考答案

1. Dry-run 的 `completed` 只能表示“计划校验完成”，若采用这个状态须另有 `business_effect=none` 或等价字段，避免把业务动作完成混淆。更简单的方案是将流程保持 `planned` 并正常终止。
2. 若 EVT-001 只有 dry-run，没有持久副作用，重放可以重新得到等价计划，但应说明两个 run 是只读计划且无业务输出；若同 key 已有 completed 模拟输出，应返回同一个 output ID/reference，输出数量不增加。
3. 因为 record allowlist 本身禁止 copy-summary。身份审批只能批准规则允许的动作，不能覆盖更高层数据权限或把禁止动作变成许可。
4. 仅当错误被明确归类为暂时性，且检查能证明尚无持久副作用/输出时，才用相同 key 有界重试；每次真实尝试计数，最大按本设计为 2。若状态不确定即停止并复核。
5. 纸面情景明确假设此前有一次经批准的模拟写尝试，`unknown-after-write` 表示结果不确定，重跑可能重复副作用，因此先核对状态/输出；无法判定则 `needs-review`。项目内假 approval 只为纸面推演，真实执行如果没有现场的独立、范围匹配审批，必须在写前 `blocked`，不能进入未知写后状态。
6. 不能。审批绑定 event ID、key、操作、记录清单、plan digest、输出根目录和有效期。任一字段变更需重新生成计划和审批。
7. 留 run/event/key ID、状态、时间、attempts、受控 reason code、plan digest、相对证据引用；不得留令牌、密码、个人绝对路径、完整业务正文或真实客户/企业标识。

## 最低验收

- 对七个事件逐条写出“输入合法性、预期状态、reason code、side effect 是否允许、下一步”。
- 能区分计划检查完成与业务副作用完成。
- 对任何会写入的模拟动作，能区分纸面假审批与现场独立审批；真实执行缺审批时应先阻断，只有有证据的写后未知状态才可进入 `needs-review`。
- 遇到结果未知时选择停止和复核，不把可能的成功猜作成功，也不盲目重试。
- 实际运行栏只记实测；没有执行时所有状态均为 `not-run`。预期答案无论多完整，都不是运行证据。

