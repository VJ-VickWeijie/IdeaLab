# AM-P05｜运行与证据日志

> 当前为项目设计阶段，所有断言均为 `not-run`；本文件不是脚本运行日志。不得把预期答案或计划写成实际输出。

## 项目状态

- 项目：AM-P05 幂等自动化与审批回退
- 合成数据：`data/records.json`、`data/events.jsonl`
- 当前阶段：设计稿
- 脚本/工作流执行：`not-run`
- Windows Task Scheduler：未创建
- GitHub Actions / 外部通知：未配置、未运行
- SAP / NAS / 公司系统 / 外网：未连接
- API 费用：未产生调用
- 个人临时输出：不存在/未创建
- `SYN-P05-APPROVAL-006-SCENARIO.json`：纸面状态机假审批 fixture，不是实际审批；不得由真实执行流程消费或作为执行证据。

## 检查项

### 输入 schema 与事件 allowlist

- 状态：`not-run`
- 日期/时区：未运行
- 工具/版本：未运行
- 命令/操作：未执行
- 预期：正常合成输入通过；未知动作和 ID 在动作前拒绝
- 实际：未运行
- 证据：无

### Dry-run 与幂等重放

- 状态：`not-run`
- 日期/时区：未运行
- 工具/版本：未运行
- 命令/操作：未执行
- 预期：dry-run 无业务副作用；同 key 重放不增加 output ID
- 实际：未运行
- 证据：无

### 审批阻断与失败恢复

- 状态：`not-run`
- 日期/时区：未运行
- 工具/版本：未运行
- 命令/操作：未执行
- 预期：无匹配审批阻止写入；错误结果未知时停为 `needs-review`
- 实际：未运行
- 证据：无
- EVT-006 的 `needs-review` 只对应纸面假设的“此前已有获批模拟尝试但结果未知”；真实流程缺少现场独立审批时必须先 `blocked`。

### 日志、隔离及清理

- 状态：`not-run`
- 日期/时区：未运行
- 工具/版本：未运行
- 命令/操作：未执行
- 预期：只存最少合成字段；临时目录由学习者人工边界确认
- 实际：未运行
- 证据：无

## 未来追加记录模板

```text
run_id:
event_id / idempotency_key:
date_time_timezone:
operator_synthetic_id:
reviewer_synthetic_id:
OS_build / PowerShell_version:
source_fixture_ref:
dry_run_default_and_actual_switch:
approved_plan_digest_or_none:
temporary_root_id (not absolute path):
actions_planned / actions_observed:
attempt_count / checkpoint:
state / reason_code:
exit_code:
duplicate_replay_output_count:
external_connections_or_notifications: none (verify)
cleanup_and_process_stop_evidence:
status: not-run
limitations:
```

在实际观察之前，不得把 `status` 从 `not-run` 改为通过。不要在日志或截图中放任何真实令牌、公司文本、用户名或绝对路径。

