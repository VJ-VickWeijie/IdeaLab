# M4-P05｜状态机与幂等

## 状态集合

| 状态 | 含义 | 允许的后继 |
|---|---|---|
| `received` | 已读取事件但尚未解析/处理 | `validated`, `rejected` |
| `validated` | schema、ID、版本、allowlist 均有效 | `planned`, `rejected` |
| `planned` | 已生成 dry-run 计划，无持久业务副作用 | `approval-pending`, `completed`, `blocked` |
| `approval-pending` | 请求受控写入，等待明确审批 | `approved`, `blocked` |
| `approved` | 审批有效且范围匹配；尚未开始动作 | `running`, `blocked` |
| `running` | 执行一个受控小步骤 | `checkpointed`, `failed`, `needs-review` |
| `checkpointed` | 阶段输出/状态已持久化并校验 | `running`, `completed`, `needs-review` |
| `completed` | 全部所需步骤和状态核对成功 | `completed`（重复事件读出既有结果） |
| `blocked` | 权限/审批/范围/策略阻止流程 | 只允许新事件或人工复核后新 run |
| `rejected` | 输入格式或内容不符合契约 | 终态；修正为新 event ID 再提交 |
| `failed` | 确定的执行错误，重试耗尽或不可重试 | `needs-review` 或人工批准的新 run |
| `needs-review` | 输出状态未知、状态/文件不一致或部分写入 | 仅人工检查后恢复；不得自动重放 |

## 转换前置条件

- `received → validated`：必需字段齐全、类型/范围正确、记录 ID 存在、事件 schema 版本支持。
- `validated → planned`：只读分析完成，plan 中每一动作都映射到白名单动作。
- `planned → completed`：仅对纯只读摘要，且全部验收都只检查输入与计划；不能把“计划完成”写成“文件已更新”。
- `planned → approval-pending → approved`：审批单在有效期、动作/记录/目录范围精确匹配，并满足独立审批人规则。聊天中一句“可以”不能替代授权系统和审计格式。
- `approved → running`：显式的第二次确认存在，dry-run plan 与批准的计划摘要相同；目标目录为本次新建空目录。
- `running → checkpointed`：写入新副本成功，目标校验通过，状态落盘；原数据仍只读。
- 任一阶段若发生重复 event key：读取已有状态，不重新产生副作用。

## 幂等检查表

1. 确认 key 是由事件内容的稳定字段产生，重放时不变。
2. 保存 `event_id ↔ key ↔ output_id ↔ completed_state` 的关联。
3. 重复事件且状态 `completed`：返回原 output ID，不再新建。
4. 重复事件且状态 `running` 或 `checkpointed`：先核对 checkpoint 和目标内容；状态未知进入 `needs-review`。
5. 相同 event ID 但内容 hash 不同：拒绝并触发异常审计事件，不能覆盖原事件。
6. 只是生成 dry-run 报告：报告可重生，但须使用 run ID 隔离并标 `dry-run`，不得冒称业务结果。

## 状态一致性

业务状态采用“先记录意图，再执行受控一步，再记录完成并校验”的模式。跨文件系统的状态更新可能无法天然原子化，因此需要明确 checkpoint 与恢复审查；不能声称将 JSON 状态文件和其他写入放在同一数据库事务中。若目标已经存在但状态不存在，停止并人工核对，不可覆盖。

### EVT-006 纸面路径与真实执行路径

- 纸面推演读取 `../approvals/SYN-P05-APPROVAL-006-SCENARIO.json` 后，可在**假设路径**中演算 `approved → running（假定曾尝试写入）→ needs-review`，以练习未知结果时先检查 checkpoint、不盲目重放。
- 该 approval fixture 的 `execution_authorization=false`，没有创建任何输出，也不能被实际副作用执行器消费。它只供纸面状态机评估器或未来不产生副作用的状态模拟器读取。
- 真实运行若没有新的现场独立审批、且 plan/action/record/output root 完全匹配，必须停在 `blocked`，不得进入 `running`。只有在实际运行证据证明已尝试写入且结果未知时，才可实际记录 `needs-review`；当前项目没有这样的运行，状态仍为 `not-run`。

本文件用于人工设计和未来状态表演练；未实现或运行状态机代码。

