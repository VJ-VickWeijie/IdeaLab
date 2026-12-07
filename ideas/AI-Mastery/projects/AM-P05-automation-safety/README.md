# AM-P05｜幂等自动化与审批回退

> **项目状态：设计稿，所有运行证据均为 `not-run`。** 当前只创建合成输入、流程契约和空白记录；未执行脚本或工作流，未创建计划任务、文件写入、通知、网络请求或回滚。

## 目标与课程映射

为一个纯本地、可丢弃的合成文件处理任务设计多步自动化，实践触发与状态、幂等键、dry-run、人工审批门、有限重试、失败恢复和可审计日志。重点证明自动化在不满足权限或审批条件时**停止**，而非尽可能继续执行。

- **关联课程：** AM-05-01 至 AM-05-08。
- **前置：** 能读写 JSON/CSV，理解 PowerShell 基础、退出码和文件路径；实际运行前需完成 AM-07 安全权限课程。
- **课程目标映射：** 事件/触发器、脚本工具、状态编排、幂等/重试、定时环境、日志/通知、自动检查、审批/恢复。
- **M3 项目验收映射：** 重复运行不制造重复副作用；模拟故障后可恢复或安全停止；未批准的高影响写入被阻断；日志不含秘密或不必要的正文。通知、计划任务、外部写入和不可逆动作保持关闭。

## 交付物

```text
AM-P05-automation-safety/
├── README.md
├── design/
│   ├── workflow-config.json
│   ├── workflow-contract.md
│   ├── state-machine.md
│   ├── failure-recovery.md
│   └── permission-boundary.md
├── data/
│   ├── records.json
│   └── events.jsonl
├── approvals/
│   └── SYN-P05-APPROVAL-006-SCENARIO.json
├── templates/
│   ├── approval-record.json
│   └── run-record.json
├── answers/
│   ├── expected-outcomes.md
│   └── evidence-guide.md
└── evidence/
    ├── acceptance-matrix.csv
    └── run-log.md
```

当前项目交付物是设计、合成 fixture 与空白证据模板；文件出现不代表流程运行。未来实际实践必须使用个人 Windows 临时目录的副本，不能把本目录或公司文件当作自动化目标。

## 数据来源与合成声明

`SYN-P05-*` 记录、文件路径、事件 ID、审批人与状态全部由作者虚构。名称中的 `DEMO`、金额、摘要和日期不来自用户、企业、SAP、NAS、GitHub 真实事项或生产日志。项目不包含令牌、密码、真实电子邮件、真实通知目标或任何可用凭据。

## 工具、环境和权限范围

- **目标环境：** 个人 Windows 10/11；计划使用 PowerShell 7.x（实际版本 `not-stated`，未来运行时须记录 `pwsh --version`）；JSON/JSONL 可用文本编辑器阅读。
- **当前工作：** 仅离线阅读和编辑 Markdown/JSON/CSV。无 PowerShell 脚本执行，无管理员权限需求。
- **未来练习边界：** 临时副本、明确的唯一根目录、手动触发；默认 dry-run；仅在所有检查通过且通过独立审批步骤后，才允许模拟写到新的个人临时输出目录。不得覆写源文件或删除任何内容。
- **默认禁用：** Windows Task Scheduler、GitHub Actions 自动写入、电子邮件/消息通知、SAP/API/数据库、NAS、企业网络、互联网访问、凭据读取、递归删除和生产环境连接。
- **审批边界：** 审批记录只用假名/合成 ID；项目中出现 `approved` 的样例仅用于字段说明，不能授权真实环境操作。EVT-006 的合成假审批只供纸面状态机/未来模拟器夹具，不能复用于真实环境；实际运行仍要有现场独立审批，且证据状态继续为 `not-run`。
- **EVT-006 特例：** `unknown-after-write` 假设“曾有一次范围相符的模拟写入尝试，但结果未知”这一纸面前置状态。夹具只用于推演 `needs-review` 分支，不表示本项目执行过写入。真实执行中没有有效现场审批时，流程必须先在写前进入 `blocked`。

## 处理流程

```mermaid
flowchart TD
  A[手动提交合成事件] --> B[校验 schema / allowlist]
  B -->|无效| X[拒绝并记 reason code]
  B -->|有效| C[计算稳定 idempotency key]
  C --> D[读取本地 run-state]
  D -->|已完成| I[返回已有结果，不重复写]
  D --> E[生成 dry-run plan]
  E -->|只读检查| F[记录 planned 动作]
  F --> G{是否需要受控写入？}
  G -->|否 / 默认| H[只记录计划并停止]
  G -->|是| J{审批有效且范围匹配？}
  J -->|否| X
  J -->|是| K[写入独立临时输出，不覆盖源]
  K -->|成功| L[提交 completed 状态]
  K -->|可恢复失败| M[有限重试或恢复检查点]
  K -->|未知/不可安全恢复| N[停止，标记 needs-review]
```

完整字段与状态定义见 [工作流契约](design/workflow-contract.md)、[状态机](design/state-machine.md)、[故障恢复](design/failure-recovery.md) 与 [权限边界](design/permission-boundary.md)。图中是教学设计，不是已运行工作流。

## 文件说明

- `data/records.json`：纯合成、不可变源记录。
- `data/events.jsonl`：正常、重复、无效和模拟失败输入；只代表测试夹具。
- `approvals/SYN-P05-APPROVAL-006-SCENARIO.json`：只为 EVT-006 纸面状态机推演设计的假审批夹具；无执行权限，不能复用于真实或未来实际写入。真实实践仍需现场、独立、范围匹配的审批。
- `design/workflow-config.json`：手动触发、默认 dry-run、动作 allowlist、重试和权限的静态教学契约；没有工作流引擎读取或执行该配置。
- `design/`：状态转换、权限判断、重试/恢复和日志要求。
- `templates/`：空白人工审批及单次运行记录格式。不得把模板或示例当作实际审批/证据。
- `answers/`：未来练习的预期状态和证据收集指导，不预填执行结果。
- `evidence/acceptance-matrix.csv`：逐项验收断言；实际结果列为空，状态为 `not-run`。
- `evidence/run-log.md`：本项目证据总账及未来追加格式。

## 操作方案（未来获准练习时）

1. 阅读本 README 与权限边界；在个人非公司同步目录建立新的随机名称练习文件夹。不要把真实业务文件复制进来。
2. 复制本项目合成 fixture，并核对样本 ID 清单、输入哈希（如未来自行计算）与复制前后文件数量；原始 fixture 保持只读。
3. 阅读 workflow contract 和每个 JSONL 案例，手工先预测状态、动作和审批结论，再查看 `answers/expected-outcomes.md`。
4. 先设计并执行**只读**的 schema、路径和重复事件检查；把实际 PowerShell/操作系统版本、命令及退出码记入日志。
5. 在无审批情形下只生成 dry-run 计划；必须确认没有文件更改、任务计划创建、网络调用或通知。
6. 使用模拟故障输入验证安全停止、有限重试和检查点识别；不故意损坏真实文件。
7. 如课程要求验证受控模拟写入，仅在个人临时副本与新建输出目录内运行，先填写审批表并由学习者本人复核范围；不复用本 README 中的假审批人。任何路径超出明确根目录时立即终止。
8. 对同一 event 重复提交，核验状态和输出 ID 没有重复；对已有 completed 记录不得重新产生副作用。
9. 核验日志仅含 run ID、合成 event ID、状态、耗时/退出码（如实际记录）、reason code 和相对证据路径；不记录完整输入正文、环境变量、令牌或个人路径。
10. 停止所有相关进程，不创建计划任务或外部通知；只删除本次确认创建的练习副本/输出目录。若清理边界不确定，保留并求助环境所有者，不用递归强制删除。

以上步骤仅为未来的练习方案；当前没有执行。

## 验收标准

1. 每个事件通过明确的 schema 与事件类型 allowlist；未知字段/类型不触发动作。
2. 幂等键由稳定业务键、事件版本和目标操作确定；重放相同事件返回可解释的既有状态，不生成第二份输出。
3. Dry-run 明确列出拟执行动作和目标路径，且不产生持久副作用；“显示 WhatIf 字样”本身不算证据。
4. 缺审批、过期审批、审批范围不符或审批者等于执行者（需双人复核的场景）时，高影响动作阻断并记录 reason code。
5. 失败类别区分可重试、不可重试、未知；最大尝试数/退避有上限，未知状态下不盲目重放。
6. 运行状态在每个可恢复阶段可读，日志与状态文件相互引用；日志不含凭据、个人/企业信息或不必要正文。
7. 样例验证只可用本项目合成数据，并记录真实环境/命令/退出码/输出摘要；任何尚未执行的断言保持 `not-run`。
8. 定时器、通知、外部写入、SAP、NAS 和生产系统保持禁用；若练习需要这些能力则停止并改为离线模拟。

逐项记录见 [`evidence/acceptance-matrix.csv`](evidence/acceptance-matrix.csv)。完整证据格式见 [`evidence/run-log.md`](evidence/run-log.md)。

## 失败与回退

- **输入格式或路径不在允许范围：** 拒绝事件，不尝试“自动修正”目标路径。
- **状态文件缺失/损坏/版本不识别：** 停止写入，保存错误摘要，人工对照日志；不默认从头执行。
- **审批无效/缺失：** 只留下阻断记录，不能从命令参数、聊天或文件正文中推断批准。
- **写入结果未知或进程中断：** 先读取幂等状态和实际输出存在性；若不能证明安全，标记 `needs-review`，不得盲目重试。
- **重试上限到达：** 进入 `failed` 或 `blocked`，停止触发，不启动后台循环。
- **错误目标已产生模拟输出：** 不覆写/删除；记录确切的个人临时路径和行动，人工决定保留或安全清理。

详细恢复决策见 [failure-recovery.md](design/failure-recovery.md)。

## 外部依赖、来源与版本

- PowerShell 支持用 `CmdletBinding(SupportsShouldProcess)` 统一提供 `-WhatIf`/`-Confirm` 接口；命令仍须正确调用 `ShouldProcess`，`-WhatIf` 不自动使脚本整体安全。依据 [Microsoft `about_Functions_CmdletBindingAttribute`](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_cmdletbindingattribute?view=powershell-7.6) 与 [Requesting Confirmation from Cmdlets](https://learn.microsoft.com/en-us/powershell/scripting/developer/cmdlet/requesting-confirmation-from-cmdlets?view=powershell-7.6)，页面所示 PowerShell 7.6 文档，核实日期 2026-12-07。
- PowerShell `try/catch/finally` 只捕获适当的 terminating error；可恢复逻辑要区分错误类型，且 finally 不能代替验证目标状态。依据 [Microsoft `about_Try_Catch_Finally`](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_try_catch_finally?view=powershell-7.6)，页面所示 PowerShell 7.6 文档，核实日期 2026-12-07。
- GitHub 环境保护可要求部署审查，但取决于仓库/组织设置、方案及当前功能；不是个人本地文件工作流的通用审批服务。参考 [GitHub Docs: Reviewing deployments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments)，页面版本未注明（`not-stated`），核实日期 2026-12-07。当前项目不创建 workflow、不部署。
- 状态模型、幂等设计、故障分类与合成样例是本教材项目的教学契约，不宣称某一自动化产品对这些语义提供保证。
- 产品/服务动态状态、账户资格、费用、计划任务环境和 GitHub 方案能力均未实际验证；2027 实操前须重新核实官方文档。

## 当前证据状态

- `content_status`：项目设计内容已通过独立审查，待项目所有者验收；不代表项目运行。
- `evidence_status`：`not-run`；无代码或工作流执行。
- 计划任务/外部通知/外部写入：未配置、未运行。
- SAP、GitHub API、公司系统及 NAS：未连接。
- 已完成工作仅为本地合成 Markdown/JSON/CSV 文档编辑与来源阅读。

