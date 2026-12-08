---
id: AM-05-06
title: 日志、通知与可观测性
module: "05"
lesson: "06"
prerequisites: [AM-05-03, AM-05-04]
capability_tags: [AUTO, SAFE]
reading_minutes: 35
practice_minutes: 55
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: Start-Transcript
    url: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.host/start-transcript?view=powershell-7.5
    source_version: "PowerShell 7.5 documentation view; verify against installed version"
    checked_on: 2026-12-07
    source_type: official
  - title: Signals | OpenTelemetry
    url: https://opentelemetry.io/docs/concepts/signals/
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: official
  - title: Logging Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: authoritative community guidance
---

# AM-05-06｜日志、通知与可观测性

> 适用对象：希望定位自动任务失效、确认运行范围并安全传递异常的个人 AI 使用者　理论阅读：约 35 分钟　个人实操：约 55 分钟（未运行）
> 能力映射：AUTO、SAFE　前置课程：[AM-05-03](AM-05-03-workflow-orchestration-state.md)、[AM-05-04](AM-05-04-idempotency-retry-state.md)

## 1. 学习目标与前置知识

完成本课后，你应能给每次任务记录运行身份、run ID、输入摘要、代码/配置版本、开始结束时间、状态和错误类别；区分 logs、metrics、traces 和人工通知的作用；设计一份不含秘密的结构化日志；为严重错误拟定“本地待处理”通知方案，并保留失败记录。先修 [AM-05-03](AM-05-03-workflow-orchestration-state.md) 工作流状态和 [AM-05-04](AM-05-04-idempotency-retry-state.md) 幂等/重试。只需个人 Windows 与文本编辑器，不需外部监控平台或通知账号。最低验收：提交脱敏日志 schema，并对成功、可重试失败和人工阻断三种模拟结果分别写一条记录。

## 2. 基本概念与专业术语

- **Log（日志）**：关于某次离散事件的记录，可说明何时发生什么、由哪个组件报告。
- **Metric（指标）**：在一段时间可聚合的数值测量，如成功次数、队列长度、耗时分位数。
- **Trace（追踪）**：一个请求跨多个组件的路径，并用 span 表示各步骤及父子关系。
- **Correlation ID / trace ID**：把同一任务、跨步骤日志关联起来的标识；不能放入 API key 或个人信息。
- **Structured logging（结构化日志）**：将事件写成具有固定字段的 JSON/其他 schema，而非只写难解析的自由文本。
- **Observability（可观测性）**：利用系统输出信号理解内部状态；“有日志”不等于可观测，更不保证记录完整或正确。
- **Alert / notification（告警/通知）**：根据规则提醒负责者采取行动；通知是传递通道，不是状态数据库。
- **Redaction / minimization（脱敏/最小化）**：从日志排除、遮蔽或摘要化不需要保留的敏感内容。

## 3. 底层运作原理

自动化每个阶段产生事件：scheduled → started → validated → action-planned → action-completed/failed → cleanup。日志事件应包含统一 run ID 和 task ID；阶段计数可汇总为指标；跨服务耗时通过 trace 关联。告警由阈值或状态规则触发，例如“同一任务连续失败”或“待人工确认超时”，而不是每一行日志都发消息。

~~~json
{"ts":"2026-12-07T09:00:00+08:00","run_id":"SYN-RUN-001",
 "task_id":"SYN-INDEX","stage":"validate","status":"ok",
 "input_ref":"synthetic:v1","duration_ms":12,"attempt":1,
 "error_code":null,"summary":"2 synthetic records inspected"}
~~~

不要记录完整输入/输出正文、session token、access token、密码、真实 SAP 代码/业务数据或完整私有路径。OWASP Logging Cheat Sheet 提醒日志中的敏感信息和换行符可能造成泄露/日志注入风险；JSON 字段也应限制长度和转义不可信字符串。日志留存、访问控制和删除周期应遵循数据策略，不能默认“越多越好”。

## 4. 主流工具及技术方案比较

| 方案 | 优点 | 代价/边界 | 适用场景 |
|---|---|---|---|
| JSONL 本地文件 | 简单，可用文本编辑器/PowerShell 检查；每行一个事件。 | 无自动聚合；访问控制和轮转需设计；日志与结果可能被一起修改。 | 个人脚本、合成练习。 |
| PowerShell Start-Transcript | 快速记录命令输入和控制台输出。 | 可能捕获过多输入/输出，不是结构化事件格式；需检查是否泄露秘密。 | 受控调试 session，结合脱敏检查。 |
| Windows Event Log | 与系统事件查看器集成，适合操作系统/服务事件。 | 写入 source 和读取权限需核查；脚本事件本身还要设计 schema。 | 受管理的 Windows 服务。 |
| OpenTelemetry + collector/backend | 统一 traces/metrics/logs 信号与多后端导出。 | 需要 SDK、collector、存储、网络与数据治理；不是个人练习的必要前提。 | 多服务系统和团队观测平台。 |
| 手动状态文件 + 本地待处理通知 | 简单、不会自动向外发送。 | 需人工查看；通知响应时间不保证。 | 未获准外发渠道的课程实验。 |

本课实践选择 JSONL + 本地待处理清单。Slack、邮件、手机推送、Teams、云日志平台均需独立核对账户、权限、费用、数据目的地和保留政策，不在练习中打开。

## 5. 贴合学习者需求的应用案例

一项合成 ABAP 代码目录检查任务只记录仓库快照 ID、规则集版本、文件数、检查成功/失败数和脱敏错误代码，不上传源代码，不记录 GitHub token。日志失败后由操作者通过本地 pending-review.md 查看；“通知已送达”不能当作检查通过，也不能表示 abaplint 或 SAP 运行结果。AI-Workflow 多角色交接应写出 role、输入版本、产物链接和状态，而不要把整段含敏感上下文的聊天记录复制到长期日志。

## 6. 公司阅读｜理论部分

读日志时先问：能否唯一识别一轮运行？输入版本是否可复核？耗时从哪两个时间点计算？错误类别是否可用于决定下一步？有没有记录 secret、body、用户身份？一条 success 是指阶段成功，还是整个作业通过验收？推荐字段有 ts_utc、timezone、run_id、task_id、component、input_ref、config_version、stage、status、attempt、duration_ms、error_code、summary、evidence_ref。避免 raw_prompt、请求/响应正文、完整路径、token 和业务字段。发生异常时可告警“需要人工检查”，但严禁通知正文携带完整敏感上下文。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- 个人 Windows；PowerShell 5.1/7.x 具体版本以未来运行时记录为准。当前无操作、无安装、不连接外部服务。
- 创建个人临时目录和人工合成 SYN-RUN-001 输入。日志中只放合成 task ID、版本和错误分类，不使用真实数据、账户名、邮箱、绝对公司路径、API key 或完整模型 prompt。
- 通知只写到同目录的 pending-review.md；本练习不调用邮件、聊天应用、Webhook 或告警服务。

### 操作步骤

1. 设计 JSONL schema，字段包括时间、run ID、task ID、输入版本、stage、status、attempt、duration、error code、summary。每条事件单独一行。
2. 写下日志最小化规则：内容字段只允许类别、计数、摘要；不允许原始输入、token、个人身份、SAP 代码或客户数据。未知字段先排除。
3. 手工构造成功记录：validate/ok、write-preview/ok；让状态停在本地预览，不写外部系统。
4. 构造可重试失败记录：read/failed，error_code=FILE_BUSY，attempt=1。另写下一次重试时间和预算，不假装已经重试。
5. 构造人工阻断记录：approval/blocked，原因 external_write_not_authorized；在本地待处理列表写责任人角色（不是个人敏感信息）和下一步。
6. 检查同一 run ID 的时间顺序、状态闭环、摘要长度、JSON 格式和秘密泄露；确认日志不是完整聊天/代码输出副本。
7. 设计汇总指标 failure_count_by_error_code 和告警规则“一个任务耗尽重试预算后产生待处理事项”；明确告警只能由批准的通道发送。当前练习只写设计，不发送。

### 清理与回退

未来个人实践后，只清理本次练习的合成目录；若保留日志作业，应注明保留期限。发现误写凭据时停止复制/分享，按凭据管理流程轮换并限制日志访问，不能只在显示时遮挡。删除副本前核查云同步/备份范围。

## 8. 常见错误及解决方案

- **记录整段 prompt/响应 →** 为了调试而过度采集 → 搜索 token、邮箱、路径、业务字段和长正文 → 改为输入版本、摘要和证据引用 → 已进入外部日志时按泄露事件流程处置。
- **只有 failed 没有阶段/错误码 →** schema 不够细 → 按 run ID 重建步骤 → 补 stage、error_code、attempt 和时间 → 日志缺失时标记 unknown，不猜根因。
- **重复通知淹没用户 →** 每次重试都通知 → 查看通知数与任务状态 → 同 run 合并事件，只在耗尽预算或出现审批阻断时升级 → 通知渠道未批准则保留本地待处理项。
- **终端 transcript 里意外包含 token →** transcript 会记录输入和输出 → 安全检查本地文本 → 删除可控副本、按风险轮换凭据并禁用未来 transcript → 不上传未复核的 transcript。
- **日志一行拆成多行造成伪造事件 →** 未转义用户控制换行符 → 检查 JSON parser/行数 → 结构化编码、限定长度、剔除控制字符 → 无法安全编码时丢弃该字段。
- **把 metric/trace 当原始事实 →** 指标聚合丢失事件细节，trace 采样可能缺失 → 回看原始保留记录及采样配置 → 清楚标明信号来源和覆盖率 → 没有证据则不做完整性声称。

## 9. 课后练习、参考答案与验收标准

**练习：**为合成流程记录三条 JSONL：正常完成、文件暂时被占用、审批阻断。另写一条通知规则和不发送的本地待处理消息。

<details><summary>展开参考答案</summary>

三条事件共享唯一 run_id，但可使用不同 event_id；含 UTC 时间戳、时区、输入版本、stage/status、错误类别和短摘要。成功摘要只写“2 synthetic records”；临时错误记录 FILE_BUSY、attempt 与计划重试，不自动外发；审批阻断写 external_write_not_authorized，状态为 blocked 并转本地待处理。规则在同任务预算耗尽或出现权限阻断时通知经授权的负责人，只发送 run ID、状态和脱敏链接，不包括正文/凭据。本课示例是设计答案，不是运行日志。

</details>

**验收标准：** schema 可机器读取；三种状态区分清楚；至少一个关联 ID；时间/耗时有定义；通知需有条件、目的地授权和脱敏范围；不含密钥、企业/SAP真实数据或整段 prompt。不要把文中示例 JSON 声称为实际运行结果。

## 10. 知识延伸及跨领域应用

接 [AM-05-08](AM-05-08-approval-rollback-recovery.md) 的审批/恢复日志和 [AM-08-07](../08-ai-system-integration/AM-08-07-monitoring-backup-recovery.md) 的家庭服务监控。若未来在 ComfyUI 记录批量任务，记录 model/checkpoint 版本、node graph hash 和输出计数，不公开 prompt/私有图像。SAP 练习只记录合成用例 ID、静态 lint 版本和模拟结果；企业日志等级、保存期和传输位置必须按公司政策审查。多模态素材要另设隐私/许可约束，图片或音频本体不要塞进通用日志。

## 11. 官方参考资料、版本及核实日期

- [Start-Transcript](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.host/start-transcript?view=powershell-7.5)：Microsoft PowerShell 7.5 文档页面；实际 cmdlet 行为以安装版本为准；说明 transcript 保存会话输入/输出；2026-12-07 核实。
- [OpenTelemetry Signals](https://opentelemetry.io/docs/concepts/signals/)：OpenTelemetry 官方概念文档，版本未注明；Logs、Metrics、Traces 等信号边界；2026-12-07 核实。
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)：OWASP 社区安全指导，页面版本未注明；敏感数据排除、日志注入、访问与留存注意事项；2026-12-07 核实。其建议不是法律/公司留存政策。

**待核实项：** PowerShell 版本、Windows Event Log 权限、采集平台、日志留存/访问策略和通知连接器均未在目标环境验证。外部通知功能、账户资格、费用和数据落点需在使用前单独核对与批准。

### 实验与证据记录

- **检查项：** 合成日志 schema、脱敏和状态序列
- **状态：** not-run
- **日期：** 未运行
- **环境/版本：** 未执行
- **操作或命令：** 未执行
- **预期结果：** 三类事件字段一致、无秘密、能关联到 run/task
- **实际结果：** 未运行
- **证据位置与限制：** 未来个人练习记录；示例 JSON 不是系统日志或通知送达凭证。

