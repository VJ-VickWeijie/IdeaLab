---
id: AM-02-02
title: Windows CLI 与终端操作
module: "02"
lesson: "02"
prerequisites: [AM-07-01]
capability_tags: [TOOLS, EXT, SAFE]
reading_minutes: 35
practice_minutes: 45
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: Get-Location (Microsoft.PowerShell.Management)
    url: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-location
    source_version: PowerShell documentation; page not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: Get-ChildItem (Microsoft.PowerShell.Management)
    url: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem?view=powershell-7.6
    source_version: PowerShell 7.6 documentation
    checked_on: 2026-12-07
    source_type: official
  - title: about_Automatic_Variables
    url: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_automatic_variables?view=powershell-7.6
    source_version: PowerShell 7.6 documentation
    checked_on: 2026-12-07
    source_type: official
---

# AM-02-02｜Windows CLI 与终端操作

> 适用对象：需要安全检查 Windows 文件、运行开发命令并能解释结果的学习者　理论阅读：约 35 分钟　个人实操：约 45 分钟
> 能力映射：TOOLS、EXT、SAFE　前置课程：[AM-07-01](../07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)

## 1. 学习目标与前置知识

完成本课后，你能够：

1. 区分终端窗口、shell、命令、参数、工作目录和进程。
2. 解释标准输入、标准输出、标准错误，以及 PowerShell 命令状态与原生程序退出码的差异。
3. 在临时目录进行只读盘点，并记录命令、输出和状态结果。
4. 在运行命令前识别工作目录、引号、通配符和副作用风险。

先修 [AM-07-01](../07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)（最小权限与能力清单）。只需个人 Windows 电脑及系统自带 PowerShell；不要在公司设备或真实仓库执行练习。父任务阶段只撰写可复现步骤，作者没有运行这些命令；正文证据状态为 not-run。

## 2. 基本概念与专业术语

- **CLI（Command-Line Interface）**：用文本输入命令、获取文本/结构化结果的交互方式。
- **终端模拟器（terminal emulator）**：显示 shell 会话和接收键盘输入的窗口程序，例如 Windows Terminal；它本身通常不负责解释 PowerShell 语法。
- **Shell**：解析命令、变量、管道、重定向并启动命令的程序。Windows 常见有 PowerShell、Windows PowerShell 和 cmd.exe；它们语法并不完全相同。
- **命令（command）**：可为 PowerShell cmdlet、函数、别名、脚本或外部原生程序。
- **参数（parameter/argument）**：传给命令的选项和值；空格、引号和转义影响参数如何分组。
- **工作目录（working directory）**：相对路径解释的起点。PowerShell 的 provider location 可不同于某些原生进程的当前目录，因此教学练习尽量用明确路径。
- **管道（pipeline）**：把前一命令产生的对象/文本传给后一命令处理。PowerShell 常传对象，cmd.exe 更常传文本流。
- **标准流（standard streams）**：stdin（标准输入）、stdout（标准输出）、stderr（标准错误）。重定向可改变输出流目的地。
- **退出码（exit code）**：原生进程结束时返回的整数状态。PowerShell 的自动变量 LASTEXITCODE 保存最近原生程序或特定脚本的退出码。
- **PowerShell 成功状态（$?）**：反映最近执行命令是否成功的布尔值，不等于任意 PowerShell cmdlet 的通用进程退出码。
- **副作用（side effect）**：改变文件、系统设置、进程或远端状态。只读盘点通常不改目标内容，但仍会读取数据并可能泄露输出。

## 3. 底层运作原理

输入行先由当前 shell 解析，再由 shell 判断是 cmdlet、函数、脚本还是原生进程。参数绑定后，命令对当前目录或显式路径执行操作，并产生对象/文本和错误信息。外部程序结束后 shell 可看到进程退出码；PowerShell 自身的 cmdlet 通常以对象输出、错误记录和自动变量表达结果。

    键入命令
      → PowerShell解析名称、参数、引号、管道和重定向
      → 命令读取输入/文件或调用外部进程
      → stdout / stderr / 对象 / 状态
      → 操作者核对路径、输出、成功标志或退出码

PowerShell 的 Get-Location 显示当前 runspace 的位置；Get-ChildItem 列出路径内项目。显式指定 LiteralPath 可减少路径通配符被解释的可能。相对路径依赖当前位置，因此运行脚本前先核对位置。对含空格路径加引号，并尽量避免把未经审阅的变量直接拼成可执行命令。

PowerShell 的 $? 是最近命令的成功状态；LASTEXITCODE 是最近原生程序的退出码，在执行 cmdlet 后它可能保留前一个原生程序值，不能当作该 cmdlet 的结果。使用前先标记刚才运行的是哪种命令，再读对应状态。执行链中如使用 ; 连接多项，状态变量只反映最近一项，故要分步记录。

## 4. 主流工具及技术方案比较

| 工具/方式 | 解释语言与输出 | 优势 | 风险/选择条件 |
|---|---|---|---|
| Windows Terminal + PowerShell 7 | PowerShell 语法；对象管道 | 可管理多个终端标签，PowerShell 7 跨平台 | 7.x需另外安装；不要假设当前机器已安装 |
| Windows PowerShell 5.1 | PowerShell 语法，随部分 Windows 环境提供 | 传统 Windows 系统可用 | 与 PowerShell 7 有版本和行为差异；按 $PSVersionTable 确认 |
| cmd.exe | CMD 内置命令和批处理语法；文本管道 | 兼容旧批处理和部分原生工具 | 不理解 PowerShell 的 cmdlet、对象管道和变量语法 |
| 文件资源管理器 | 图形化导航/查看 | 新手容易看到目录位置 | 多步重复操作不易留完整命令和状态证据 |
| Codex/Work 中的命令代理 | 是否在本地、容器或其他运行时执行由产品/会话决定 | 可协助解释或建议命令 | 不因能生成命令就有执行授权；执行前检查目标、权限、网络、输入和副作用 |

不要用两种 shell 的相似别名推断它们语义相同；例如 ls 在 PowerShell 中可能是 Get-ChildItem 的别名，在 cmd.exe 中则不是相同对象管道命令。首学阶段使用明确的 PowerShell cmdlet 名称，减少歧义。

## 5. 贴合学习者需求的应用案例

**个人合成仓库盘点：** 在一个临时文件夹中放入两份虚构文件名，如 demo-readme.md 和 demo-quantity.abap.txt。练习只读取目录项和元数据，不读取任何工作文件、不运行 SAP、不提交 GitHub。

安全盘点的目标是回答“当前在哪个目录？”“目标目录存在吗？”“有哪些一级文件？”“PowerShell 版本是什么？”不进行递归扫描、不改文件、不调用 Git、不访问网络。若 Codex 建议执行递归搜索或批量处理，先检查路径范围和副作用，不照抄执行。

SAP 静态教学资料可以在纯文本合成仓库中保存，但文件名、内容和业务规则都应人为虚构。命令列出文件，不等于 ABAP 语法检查或 SAP 运行测试。练习记录的退出码也只说明该命令进程的状态，不说明教学目标、业务逻辑或文件内容正确。

## 6. 公司阅读｜理论部分

本节可在公司只读阅读，不打开终端、不使用公司目录。对任一命令先做五项预检查：

1. 当前 shell 是 PowerShell 还是 cmd.exe？版本是多少？
2. 当前工作目录是什么？相对路径会指向哪里？
3. 命令是只读还是会写文件、删文件、启进程、联网或访问远端？
4. 参数是否有空格、通配符、环境变量或重定向？引号是否正确？
5. 预期输出与失败表现是什么？要看 $? 还是进程退出码？

**安全心智模型：** 命令执行权限来自当前 shell 身份、文件 ACL、进程权限及所在环境，不来自 AI 文本。模型可能建议删除、覆盖、联网或提权命令；在执行前应拆解每个参数并核实作用范围。需要不确定的写操作时先停止、查文档并建立可回退副本；本课练习只读，因此无需管理员权限。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows 个人设备；建议 PowerShell 7.x 或系统已有 Windows PowerShell 5.1。先记录实际版本，不为本课安装软件。
- 仅使用 TEMP 下的个人临时目录和人工合成文件；无企业文件、账号、凭据、网络访问或管理员权限。
- 以下命令提供给学习者日后执行，作者本次未运行。建立练习目录和样例文件是准备动作；盘点环节只读。若路径解析与预期不同，停止并先核对位置。

### 操作步骤

1. 打开 Windows Terminal 或 PowerShell，输入：

       $PSVersionTable.PSVersion

   预期输出 PowerShell 主/次版本号。记录完整输出；若窗口实际为 cmd.exe，先关闭并打开 PowerShell，不要粘贴 PowerShell 语法。

2. 设定练习目录并创建它。目录只在个人临时区：

       $practiceDir = Join-Path $env:TEMP 'ai-cli-course'
       New-Item -ItemType Directory -Path $practiceDir -Force
       Set-Location -LiteralPath $practiceDir
       Get-Location

   预期当前位置以 ai-cli-course 结束。若已有同名目录，先用 Get-ChildItem 检查其内容；不要在不清楚来源时覆盖或清理。

3. 使用文本编辑器在该目录手工新建两个无敏感内容的样例文件：demo-readme.md 和 demo-quantity.abap.txt。文件只写一句虚构说明。检查保存位置确实在练习目录。若路径不一致，停止并更正，不对其他文件夹操作。

4. 进行只读目录盘点，分步运行并记录每个命令的原文与输出：

       Get-Location
       Get-ChildItem -LiteralPath $practiceDir -File

   预期列出两个合成文件。对于 PowerShell cmdlet，紧接命令可记录成功标志：

       $cmdletSuccess = $?
       "PowerShellSuccess=$cmdletSuccess"

   该布尔值是 PowerShell 命令状态，不要把它误写成原生进程退出码。

5. 从 PowerShell 启动只读的 cmd.exe 目录列表并记录原生退出码：

       & $env:ComSpec /d /c dir /b
       $nativeExitCode = $LASTEXITCODE
       "NativeExitCode=$nativeExitCode"

   执行前确认当前目录仍是练习目录。预期显示两个文件名并返回 0；若结果不同，记录原文和退出码，不要重试带写操作的替代命令。要记录的证据：执行 shell/版本、当前目录、命令、stdout/stderr（如有）、$? 或原生退出码，以及观察到的限制。

### 清理与回退

先使用 Get-Location 确认目标，再用文件资源管理器打开显示的 TEMP 路径并检查 ai-cli-course 中只有自己创建的两份样例文件。确认无误后，在资源管理器中手动删除该单独练习目录；若内容不符，不删除并请人工检查。勿使用宽泛的递归删除命令。本课未安装包、创建服务或凭据，因此没有其他回退步骤。

## 8. 常见错误及解决方案

- **现象：** 找不到文件但目录里确实有。**原因：** 相对路径基于另一工作目录，或文件扩展名被编辑器隐藏/自动追加。**确认：** 运行 Get-Location 并列出显式目标路径。**修复：** 切换到临时目录或使用 LiteralPath 全路径。**边界：** 不确定目录身份时停止，不做递归搜索。
- **现象：** PowerShell 报不识别命令。**原因：** 实际运行在 cmd.exe，或命令拼写/模块环境不同。**确认：** 查看提示符与 $PSVersionTable。**修复：** 开正确 shell，使用完整 cmdlet 名称。**边界：** 不为解决拼写问题下载未知脚本。
- **现象：** 路径含空格被拆成多个参数。**原因：** 未加引号或未用 LiteralPath。**确认：** 查看参数解析和报错中的路径片段。**修复：** 将路径作为带引号的单一参数传入。**边界：** 引号并不能消除命令注入风险，含动态输入仍需安全设计。
- **现象：** PowerShell 命令后 LASTEXITCODE 显示旧值。**原因：** 变量保存的是最近原生进程退出码，不是最近 cmdlet 的状态。**确认：** 查看前一条是否启动原生程序。**修复：** 对 PowerShell 命令记录 $?；对原生进程立即读取 LASTEXITCODE。**边界：** 串联复杂脚本需专门设计错误传播。
- **现象：** AI 给出的命令范围过大。**原因：** 命令参数未审查或把递归当作普通列表。**确认：** 逐项查看路径、-Recurse、删除/覆盖、重定向、网络和提权参数。**修复：** 缩小到明确临时目录并优先只读。**边界：** 不理解的命令不要执行。

## 9. 课后练习、参考答案与验收标准

**练习：** 在个人临时目录进行一级只读盘点。记录 shell/版本、当前目录、列目录命令、输出、PowerShell 状态和原生退出码。不要递归进入其他目录。

**参考答案示意：**

    Shell：PowerShell（记录实际 5.1 或 7.x 版本）
    目录：TEMP 下的 ai-cli-course
    Get-ChildItem -LiteralPath $practiceDir -File
    输出：demo-readme.md、demo-quantity.abap.txt
    PowerShell 状态：True（需紧接 cmdlet 读取 $?）
    cmd.exe dir /b 进程退出码：0（需在进程结束后读取 LASTEXITCODE）
    限制：仅目录清单；未读取代码、未做 ABAP 静态检查或 SAP 测试

实际输出可能因路径、权限和文件名不同而变化，参考值不应伪造为本机结果。

**提交证据：** 一段纯文本日志，包含环境版本、命令、输出、状态/退出码和个人临时目录路径。可去除用户名路径中不必要部分。

**验收标准：** 命令只作用于临时目录；有至少两条只读盘点命令；区分 PowerShell 成功标志和原生退出码；解释退出值；没有真实代码/企业目录；实际练习未做则保持 not-run。只有截图没有命令与结果说明，不满足证据要求。

## 10. 知识延伸及跨领域应用

- 下一步 [AM-02-03](AM-02-03-http-rest-api-lifecycle.md) 学 HTTP/API；[AM-07-02](../07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md) 学 Windows 沙盒，[AM-07-03](../07-security-resource-management/AM-07-03-secrets-tokens-authentication.md) 学密钥保护。
- Git 工作流会使用状态、差异和退出码；先看工作目录和仓库范围，再运行只读 status/diff，之后课程再讨论写操作与回退。
- 对本地 AI/ComfyUI，模型下载、启动脚本、监听端口、显存和输出路径都涉及资源或权限。命令可显示状态，但不能代替来源核验、恶意代码检查和网络暴露评估。

## 11. 官方参考资料、版本及核实日期

- Microsoft Learn，[Get-Location](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-location)，PowerShell cmdlet 文档版本未固定（not-stated）；说明当前 PowerShell runspace location；查阅 2026-12-07。
- Microsoft Learn，[Get-ChildItem](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem?view=powershell-7.6)，PowerShell 7.6 文档；列举路径项目、LiteralPath 与递归选项；查阅 2026-12-07。Windows PowerShell 5.1 的行为和选项请用本机版本文档核对。
- Microsoft Learn，[about_Automatic_Variables](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_automatic_variables?view=powershell-7.6)，PowerShell 7.6 文档；说明 $? 与 LASTEXITCODE 等变量；查阅 2026-12-07。PowerShell/原生进程的错误传播细节会因版本和调用方式变化，实践前复核。

### 实验与证据记录

- **检查项：** 在个人临时目录进行只读盘点并记录命令、输出、退出码
- **状态：** not-run
- **日期：** 未运行
- **环境/版本：** 目标为个人 Windows；实际 PowerShell 版本待学习者记录
- **操作或命令：** 未执行；第7节命令是未来可复现练习
- **预期结果：** 列出两份合成文件并正确区分 PowerShell 状态与原生进程退出码
- **实际结果：** 未运行
- **证据位置与限制：** 待个人练习后保存；本课写作不证明命令在特定 Windows 配置运行通过
