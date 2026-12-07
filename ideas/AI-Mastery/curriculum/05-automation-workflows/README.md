# 模块 05｜AI 自动化与工作流

> M4 模块 05 八课及 AM-P05 已通过独立内容审查，八课标为 `reviewed`，待项目所有者验收；所有实操证据保持 `not-run`。本模块仅用个人 Windows 临时目录和合成资料设计练习，当前没有运行脚本、计划任务、工作流、通知、网络写入或外部系统连接。

本模块从事件与条件开始，逐步建立受控本地工具、工作流状态、幂等与重试、定时环境、可观测性、自动回归检查，并以人工审批、回退和中断恢复收束。核心原则是自动化必须能解释状态、限制副作用，并在权限或证据不足时安全停止。

## 课程

| ID | 课程 | 教材 |
|---|---|---|
| AM-05-01 | 事件、条件与触发器 | [教材](AM-05-01-event-conditions-triggers.md) |
| AM-05-02 | 本地脚本与可控工具 | [教材](AM-05-02-local-scripts-controlled-tools.md) |
| AM-05-03 | 工作流编排与状态传递 | [教材](AM-05-03-workflow-orchestration-state.md) |
| AM-05-04 | 幂等、重试与持久状态 | [教材](AM-05-04-idempotency-retry-state.md) |
| AM-05-05 | 定时运行、休眠与运行环境 | [教材](AM-05-05-scheduling-runtime.md) |
| AM-05-06 | 日志、通知与可观测性 | [教材](AM-05-06-logs-notifications-observability.md) |
| AM-05-07 | 自动检查与回归验证 | [教材](AM-05-07-automated-checks-regression.md) |
| AM-05-08 | 审批、回退与中断恢复 | [教材](AM-05-08-approval-rollback-recovery.md) |

## 模块综合项目

- [AM-P05｜幂等自动化与审批回退](../../projects/AM-P05-automation-safety/README.md)

P05 的 JSON/JSONL 仅是虚构输入，工作流配置是静态教学契约；审批样例、期望状态和验收矩阵均不是实际执行记录。PowerShell、Windows Task Scheduler、GitHub Actions 或其他服务的当前功能、账户资格及权限，须在 2027 年个人实操前重新核验。

