---
id: AM-05-05
title: 定时运行、休眠与运行环境
module: "05"
lesson: "05"
prerequisites: [AM-05-01, AM-05-04]
capability_tags: [AUTO, SYS]
reading_minutes: 35
practice_minutes: 60
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: About the Task Scheduler
    url: https://learn.microsoft.com/en-us/windows/win32/taskschd/about-the-task-scheduler
    source_version: "Windows Task Scheduler 2.0 documentation; page revision not-stated"
    checked_on: 2026-12-07
    source_type: official
  - title: TaskSettings.WakeToRun property
    url: https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-waketorun
    source_version: "Task Scheduler API reference; page revision not-stated"
    checked_on: 2026-12-07
    source_type: official
  - title: StartWhenAvailable setting
    url: https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-startwhenavailable-settingstype-element
    source_version: "Task Scheduler schema documentation; page revision not-stated"
    checked_on: 2026-12-07
    source_type: official
  - title: Workflow syntax for GitHub Actions
    url: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: official
---

# AM-05-05｜定时运行、休眠与运行环境

> 适用对象：需要判断自动任务“何时能跑、在哪跑、错过后怎么办”的个人 AI 使用者　理论阅读：约 35 分钟　个人实操：约 60 分钟（未运行）
> 能力映射：AUTO、SYS　前置课程：[AM-05-01](AM-05-01-event-conditions-triggers.md)、[AM-05-04](AM-05-04-idempotency-retry-state.md)

## 1. 学习目标与前置知识

完成本课后你应能选择 Windows 本机、NAS 家庭环境或托管 runner 的触发方案；画出计划时间、开机/睡眠、网络、用户登录、凭据和外部依赖之间的时间窗；说明错过计划、错过时区切换和任务重复启动的恢复策略；为定时任务写明允许范围、停止条件和观测方式。

先修 [AM-05-01](AM-05-01-event-conditions-triggers.md)（触发器）与 [AM-05-04](AM-05-04-idempotency-retry-state.md)（幂等和持久状态）。本课阅读无需登录或设备；练习只设计 Windows 个人临时任务。除非明确核实 NAS 型号/固件，不得将 DXP4800 的一般特性或 UGOS 具体菜单假定为可用。最低验收：提交一份本地任务定义，包含 trigger、运行用户、工作目录、时区、休眠/网络条件、失败补跑与清理计划。

## 2. 基本概念与专业术语

- **Trigger（触发器）**：按时间、事件或登录等条件启动任务；触发时刻不等于任务完成时刻。
- **Scheduler（调度器）**：在运行环境中匹配触发器、条件和动作的服务，例如 Windows Task Scheduler。
- **Runner / worker（执行器）**：实际运行脚本或作业的机器/进程；任务未被调度不等于 runner 有能力执行。
- **StartWhenAvailable**：Windows Task Scheduler 对错过的定时任务可在之后启动的设置；可能晚于原时间，不等同于精确补偿或保证仅执行一次。
- **WakeToRun**：计划任务到点时尝试唤醒电脑的选项。受设备固件、电源状态和系统策略限制，不能保证每台机器都能唤醒。
- **Time zone / DST**：时区与夏令时会让本地钟表时间与 UTC 发生偏移；记录运行时间时宜同时保存 UTC 时间戳和时区。
- **Misfire window（错过窗口）**：设备关闭、休眠、无网络或 runner 离线导致预期触发错过的区间。
- **Working directory（工作目录）**：脚本相对路径解析的起点。计划任务环境常不同于交互式终端，不能依赖当前目录或用户 profile。

## 3. 底层运作原理

定时自动化分为两阶段：调度器判断触发器，执行器创建进程并传入环境；脚本再访问文件、API、模型等依赖。只有调度器、机器、电源、账号权限、网络、文件和依赖都满足，任务才可能成功。

~~~text
计划时间 → scheduler 评估 trigger + 条件 → runner 进程启动
                                  ├─ 机器关机/休眠/服务不可用 → 错过或延迟
                                  ├─ 网络/文件/凭据缺失 → 运行失败
                                  └─ 成功执行 → 持久状态/日志 → 检查下次触发
~~~

Windows 官方文档描述 Task Scheduler 可根据时间或事件启动任务，Task Scheduler 2.0 是现代开发目标。StartWhenAvailable 是“计划时间过去后在可用时启动”的选项；WakeToRun 是请求唤醒设备的属性。两者不是可靠性承诺。设置任务时还需判断其使用交互用户、储存凭据还是服务账户；最小权限运行，不能为了躲过登录限制保存公司或个人主密码。

托管 runner 的生命周期由服务商决定。GitHub Actions 的 scheduled workflow 按 UTC 运行（并提供文档支持的时区配置），针对默认分支的最新提交；高负载可能延迟。它适合仓库自动检查，不应因为个人电脑睡眠就默认适合访问家用文件、NAS 或私人模型。

## 4. 主流工具及技术方案比较

| 方案 | 长处 | 运行前提与限制 | 合适场景 |
|---|---|---|---|
| Windows Task Scheduler | 本机原生按时间/事件启动；不引入托管服务。 | 机器、电源、账号、路径和网络都影响任务；唤醒并非保证；凭据与权限需管理。 | 个人文件整理、离线脚本、需访问本地 GPU 的任务。 |
| GitHub Actions schedule | 无需个人电脑在线；与仓库工作流、日志集成。 | 托管环境按平台限制运行；UTC/时区和延迟要考虑；不能直接读取个人 PC/NAS 本地文件。 | 仓库中的只读 lint、链接检查、定期报告。 |
| NAS 定时任务 | 设备常开时可访问家庭存储。 | SKU、UGOS、权限、容器/任务能力、更新策略需按设备版本核实；NAS 可能停机、休眠或断网。 | 家庭副本的备份核查或本地文件任务。 |
| Power Automate 等托管工作流 | 与受支持云服务和连接器集成。 | 连接器权限、租户策略、计划/配额/价格和审批能力随账户/地区变化；需重新核实。 | 明确批准的云资料自动化，不用于本课无授权数据。 |

选择顺序：先决定数据应该留在哪里，再选 runner；然后核对在线窗口、最小权限和失败证据，最后设计幂等和补跑。不存在脱离数据位置与安全要求的“最佳调度器”。

## 5. 贴合学习者需求的应用案例

模拟场景：每周从个人 GitHub 课程仓库读取已公开或合成的 Markdown 目录，生成本地学习索引。脚本只读公开仓库、不写回 GitHub、不发通知。个人 Windows Task Scheduler 若周日 10:00 触发时电脑关机，补跑取决于任务设置；记录实际启动时间，再利用 [AM-05-04](AM-05-04-idempotency-retry-state.md) 的稳定键避免同一版本重复构建。若要读取公司的 SAP 文件或在公司电脑运行，应停止本方案，不把个人任务迁入公司边界。

ComfyUI GPU 任务不适合仅按钟表启动：需先确认 GPU 空闲、显存、模型文件和许可；任务若等待 GPU 时设备休眠或驱动升级，必须记录失败状态而非继续盲跑。NAS 方案先核对确切硬件 SKU、固件和任务能力；本教材不作设备实测声明。

## 6. 公司阅读｜理论部分

不用启动工具，按四个检查点分析定时任务：

1. **时钟：**计划时间用哪个时区？夏令时地区是否会跳过/重复本地时间？日志是否含 UTC 与本地时区？
2. **机器：**到点时电脑开机、睡眠还是关机？允许唤醒吗？设备重启后是否补跑？
3. **身份：**用户是否登录？该账号能否访问工作目录、网络盘、GPU 或密钥库？权限是否过大？
4. **依赖：**网络、DNS、VPN、API、NAS、模型文件和服务是否同时可用？任务会在依赖恢复后重试还是进入人工复核？

将期望时间、最晚开始、最大运行时长、错过处理和幂等键写进一张窄表。环境不确定时，将任务状态定为 needs-platform-validation，不把设计预期当成实测结果。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows 10/11 个人电脑；具体版本、PowerShell 版本和电源行为将在未来运行时记录。本课没有创建计划任务。
- 不需要管理员权限。只用个人临时目录中的虚构输入；不调用网络/API、不访问 NAS、SAP 或公司 VPN。若工作电脑策略阻止计划任务，停止并保留设计稿，不尝试绕过策略。
- 若任务可能自动覆盖文件，先使用 dry-run 输出计划；任务脚本应固定工作目录、全路径、超时和本地日志，不嵌入密码。

### 操作步骤

1. 写出任务说明：名字 AI-Mastery-SYN-Index，输入路径为个人临时目录，输出至独立 out 目录，动作是只读扫描并生成新文件；没有 GitHub 写入、消息发送或删除动作。
2. 用纸面方式打开 Windows Task Scheduler，规划每周一次的时间触发器。记录开始时间、时区、错过计划后的处理、网络/电源要求、运行账户。未执行 UI 操作时不报告任务创建成功。
3. 规划动作程序：PowerShell 可执行文件用绝对路径，脚本路径和工作目录明确设置。脚本启动时写入 run ID、开始时间与输入版本摘要；不依赖交互弹窗。
4. 审查条件：是否只有登录后运行？是否需网络连接？若设备休眠，WakeToRun 是否可用？不为了定时运行关闭系统睡眠策略；唤醒不可保证时，按错过任务并在下次可用时安全补跑设计。
5. 写出验证计划：查看 Task Scheduler 最近运行时间/结果，和脚本自己的状态文件、日志对照；空闲状态不等于成功，日志成功也应核对预期输出文件及内容摘要。
6. 写出故障场景：关机、睡眠、断网、时区错配、PowerShell 路径更新、凭据失效。对每种标注自动补跑、有限重试或人工处理，并引用稳定幂等键。
7. 只有在未来个人练习并获准时，才创建一次性的测试任务；当场核对触发时间和输出后禁用并删除该测试任务。不要建立长期常驻任务。

### 清理与回退

若未来建立了临时任务，先按准确任务名和任务路径停止/禁用，再删除该任务；核对未误删其他任务。只删除此次练习建立且已核实的输出目录。若任务读写范围不清，先禁用，不用广泛的批量删除命令清理。

## 8. 常见错误及解决方案

- **终端能跑，计划任务失败 →** 交互 profile、当前目录或权限不同 → 记录 executable、参数、用户和工作目录 → 改用绝对路径与明确环境变量 → 遇到组织策略限制时停止，联系管理员。
- **计划时间已过但没跑 →** 电脑关机/任务条件不满足/错过任务设置未启用 → 对照 scheduler 历史、开机时间和条件 → 设计可接受的补跑窗口与 StartWhenAvailable → 不要把延迟启动误报为准时运行。
- **WakeToRun 未唤醒电脑 →** 固件、电源计划或设备状态不支持 → 查硬件/电源记录与官方说明 → 把睡眠定义成可能的任务错过并安排补跑 → 不通过绕过固件/电源策略强制常开。
- **UTC 和本地时间差一小时/一天 →** 时区或夏令时边界错 → 查看时间戳是否带偏移 → 用明示时区并存储 UTC+本地信息 → 跨时区任务逐季核验。
- **NAS 定时任务菜单不存在 →** SKU/固件不同或功能未核实 → 查看设备确切型号、固件和厂商当前文档 → 暂用本机模拟计划 → 不猜菜单、不开放公网访问。
- **同一时段启动多次 →** 多触发器/并发实例/补跑和手工启动重叠 → 核对运行记录和并发策略 → 设置单实例/互斥和幂等 key → 执行状态未知时停止自动重触发。

## 9. 课后练习、参考答案与验收标准

**练习：**设计一个每周一早上 09:00 检查个人合成课程文件的任务。写出时区、机器睡眠、休眠唤醒、网络、登录用户、运行目录、错过时间、幂等键和停止条件。不得真正注册任务或访问公司文件。

<details><summary>展开参考答案</summary>

应明确本地时区（例如 Asia/Shanghai；若服务只用 UTC 则换算并注明）、触发窗口和最晚补跑时间。任务运行在个人 PC 的低权限账户，以绝对路径启动脚本并固定个人临时目录；输入只读合成文件，输出新建至 out。电脑关机时本次跳过；休眠唤醒只作为尽力配置，不保证成功；开机后在规定窗口内补跑一次。稳定 key 为 week-id + input-version + index-schema，重复启动复用输出。网络不可用可本地继续，否则限次重试；超过截止时间写 needs-review。运行日志写 UTC 和时区偏移；不发送通知、不覆盖、不访问 NAS 或 SAP。

</details>

**验收标准：**计划含 trigger、时区、身份、工作目录、机器与依赖条件、错过任务策略、重试与去重、观测和停止清理。说明 Windows、NAS 与托管 runner 的边界。不应宣称设置 WakeToRun 一定唤醒；不应将一次静态设计称已验证运行。提交任务定义和至少 6 项故障矩阵即可，不需真正创建任务。

## 10. 知识延伸及跨领域应用

衔接 [AM-05-04](AM-05-04-idempotency-retry-state.md) 的幂等、[AM-05-06](AM-05-06-logs-notifications-observability.md) 的日志、[AM-05-08](AM-05-08-approval-rollback-recovery.md) 的审批；在 [AM-08-06](../08-ai-system-integration/AM-08-06-end-to-end-workflow.md) 家庭原型中使用仅局域网的个人试验环境时，再核查设备/固件和网络权限。SAP 教学批处理只能使用模拟输入和本地纯逻辑检查；实际 SAP Job 的授权、变式和调度必须由组织系统管理员确认。ComfyUI 长时任务还要记录显卡驱动、模型、显存和作业队列状态，不能将“计划触发”推导为“成功生成”。

## 11. 官方参考资料、版本及核实日期

- [About the Task Scheduler](https://learn.microsoft.com/en-us/windows/win32/taskschd/about-the-task-scheduler)：Microsoft Windows Task Scheduler 2.0 文档；页面未标修订版本；适用于 Windows 桌面任务机制；2026-12-07 核实。
- [TaskSettings.WakeToRun](https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-waketorun)：Microsoft Task Scheduler API 文档；版本未注明；说明请求唤醒语义，不承诺硬件支持；2026-12-07 核实。
- [StartWhenAvailable setting](https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-startwhenavailable-settingstype-element)：Microsoft Task Scheduler schema；版本未注明；说明错过定时任务后的可用时启动；2026-12-07 核实。
- [GitHub Actions workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)：GitHub Docs，页面版本未注明；schedule 的 UTC、默认分支和可用时区配置等说明；2026-12-07 核实。

**待核实项：** Windows 版本和设备固件、电源设置影响实际唤醒；DXP4800 SKU/UGOS 的定时任务能力未核实。GitHub Actions 延迟、额度、账号计划和时区支持在实际执行前复核。

### 实验与证据记录

- **检查项：** Windows 个人计划任务定义与失败窗口演练
- **状态：** not-run
- **日期：** 未运行
- **环境/版本：** 未执行；Windows/PowerShell/固件未记录
- **操作或命令：** 未创建任务
- **预期结果：** 任务定义列出计划和环境依赖；能解释错过计划后的安全补跑方式
- **实际结果：** 未运行
- **证据位置与限制：** 待个人学习时记录；官方 API 说明不证明本机唤醒/网络/账号配置可用。

