---
id: AM-05-02
title: 本地脚本与可控工具
module: "05"
lesson: "02"
prerequisites: [AM-02-02, AM-02-04, AM-07-02]
capability_tags: [AUTO, TOOLS, EXT, SAFE]
reading_minutes: 40
practice_minutes: 70
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: PowerShell scripting documentation
    url: https://learn.microsoft.com/en-us/powershell/scripting/overview?view=powershell-7.6
    source_version: PowerShell 7.6 documentation view; verify installed version before practice
    checked_on: 2026-12-07
    source_type: official
  - title: about_Scripts
    url: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_scripts?view=powershell-7.6
    source_version: PowerShell 7.6 documentation view
    checked_on: 2026-12-07
    source_type: official
  - title: about_Try_Catch_Finally
    url: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_try_catch_finally?view=powershell-7.6
    source_version: PowerShell 7.6 documentation view
    checked_on: 2026-12-07
    source_type: official
  - title: Statements: return and exit
    url: https://learn.microsoft.com/en-us/powershell/scripting/lang-spec/chapter-08?view=powershell-7.5
    source_version: PowerShell language specification 7.5 documentation view
    checked_on: 2026-12-08
    source_type: official
  - title: about_Error_Handling
    url: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_error_handling?view=powershell-7.6
    source_version: PowerShell 7.6 documentation view
    checked_on: 2026-12-08
    source_type: official
  - title: JsonElement.GetProperty and ValueKind
    url: https://learn.microsoft.com/en-us/dotnet/api/system.text.json.jsonelement
    source_version: .NET System.Text.Json API documentation; version not-stated
    checked_on: 2026-12-08
    source_type: official
  - title: JsonDocument.Parse
    url: https://learn.microsoft.com/en-us/dotnet/api/system.text.json.jsondocument.parse
    source_version: .NET System.Text.Json API documentation; version not-stated
    checked_on: 2026-12-08
    source_type: official
---

# AM-05-02｜本地脚本与可控工具

> 适用对象：希望把重复检查变成可重复、有限权限的 Windows 脚本的学习者　理论阅读：约 40 分钟　个人实操：约 70 分钟  
> 能力映射：AUTO、TOOLS、EXT、SAFE　前置课程：[AM-02-02](../02-tools-operations/AM-02-02-windows-cli.md)、[AM-02-04](../02-tools-operations/AM-02-04-json-schema-auth.md)、[AM-07-02](../07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md)

## 1. 学习目标与前置知识

完成本课后，你能够：

1. 解释脚本参数、工作目录、标准输出/错误输出、退出码和副作用。
2. 为输入路径、数据结构和执行模式设置验证；将默认行为限定为只读或 dry-run。
3. 用错误处理和清理步骤让脚本在失败后停止于可理解状态。
4. 审查 AI 生成的脚本是否超出文件范围、写入范围或授权边界。

**前置知识：** Windows CLI 的工作目录、参数和退出码（[AM-02-02](../02-tools-operations/AM-02-02-windows-cli.md)），JSON/schema 与虚构认证样例（[AM-02-04](../02-tools-operations/AM-02-04-json-schema-auth.md)），本地临时环境和最小权限（[AM-07-02](../07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md)）。实操需要 Windows 10/11 和 PowerShell 7；不需要管理员权限、网络、SAP、GPU、NAS、API 密钥或 GitHub 写权限。可先阅读，不必安装 PowerShell。

**最低验收：** 提交一个读取合成 JSON 的脚本，包含必填参数校验、允许根目录约束、JSON 结构/原始 token 类型/字段验证、可预测退出码和一组成功/失败案例。此练习采用代码内的明确契约检查，不声称使用 JSON Schema。脚本不得删除、覆盖、上传或修改数据；执行状态只能由真实个人运行日志决定。

## 2. 基本概念与专业术语

- **Script（脚本）：** 由 shell 或运行时解释执行的命令文件。扩展名 `.ps1` 表示 PowerShell 脚本。
- **Parameter（参数）：** 调用者提供的输入；需要声明类型、是否必填、默认值和允许范围。
- **Working directory（工作目录）：** 相对路径解析和命令副作用的当前目录；不得假设它是脚本所在目录。
- **Standard output / error（标准输出/错误）：** 两条不同的信息流。可将结果与诊断分离，避免脚本把错误当作正常输出。
- **Exit code（退出码）：** 进程结束时向调用方返回的整数状态。约定需稳定，例如 `0` 成功、`2` 参数或输入错误、`1` 未预期失败；具体值由脚本接口定义。
- **Validation（验证）：** 执行动作前检查参数、路径、格式、字段范围和状态。
- **Dry-run（演练模式）：** 输出“将要做什么”但不实施副作用。它只降低动作风险，并不自动证明模拟覆盖所有真实行为。
- **Idempotency（幂等性）：** 同一输入重复运行不会让最终状态不断变化；只读检查天然更容易满足，但写文件仍需专门设计。
- **Least privilege（最小权限）：** 仅获得完成任务所需的最低文件、网络和系统权限。
- **Allowlist（白名单）：** 明确允许的路径、字段、命令或目标集合；在受限工具中优于只列黑名单。
- **Terminating error（终止错误）：** PowerShell 进入 `catch` 并停止当前受控流程的错误。部分错误默认不会终止，可用适当错误策略将重要错误变为终止错误。

## 3. 底层运作原理

脚本是“输入 → 验证 → 计划 → 执行 → 输出 → 退出码”的小型接口：

```text
调用者参数 + 文件
       ↓ JSON 结构/原始类型/路径/字段验证
失败 ─→ stderr + 稳定非零退出码
通过
       ↓
生成动作计划 / dry-run 预览
       ↓ 权限、路径与动作复核
执行受限操作 → stdout/stderr → 退出码
       ↓
finally 清理临时资源（若有）
```

AI 提供的脚本文本不等于受信任工具。执行前必须逐行检查：它访问哪些目录、调用哪些子进程、是否联网、是否读取环境变量或凭据、是否写入或删除文件、是否修改权限、如何报错和退出。拒绝将隐藏的下载/执行、编码命令、宽泛通配符、提权或秘密上传作为“自动化便利”。

脚本输入的路径要规范化并限制在显式根目录内；JSON 语法校验不等于业务校验，格式正确的 JSON 仍可能缺字段、引用越界路径或包含异常值。只对允许范围内的数据执行只读动作。

PowerShell 的 `try/catch/finally` 可处理终止错误并在结束时释放临时资源。要注意 cmdlet 的非终止错误不一定自动跳到 `catch`；需按课程操作明确错误策略。PowerShell 执行策略是运行策略控制的一层，并非恶意脚本安全沙盒；不能用调低策略替代代码审查和最小权限。

## 4. 主流工具及技术方案比较

| 方案 | 适用场景 | 优点 | 风险/成本与边界 |
|---|---|---|---|
| PowerShell 7 脚本 | Windows 文件检查、JSON 处理和受控本地流程 | Windows 工具生态；可用参数、对象管线和结构化错误处理。 | 版本差异、执行策略、路径/编码与权限需核查；本课脚本只读，不提升权限。 |
| Python CLI | 跨平台文本/数据处理、已有 Python 项目 | 丰富第三方库、测试生态。 | 需要管理解释器/依赖和供应链；本课不为简单只读任务引入依赖。 |
| 批处理 `.cmd` | 简单启动已有程序 | Windows 内置，可用于简单包装。 | 错误处理、数据结构和可读性较弱；复杂规则不优先选择。 |
| GitHub Actions | 仓库内 CI 检查 | 有事件日志和 PR 检查上下文。 | 运行在远端 runner，数据范围和 token 权限不同；不能当作本机验证的替代物。 |
| AI 工具调用/Skill | 由模型提出结构化请求，再由应用执行允许的工具 | 可用自然语言描述目标，重复动作可封装。 | 工具授权与模型内容分离；要校验参数并向用户说明副作用，不能只相信模型输出。 |

先选择最小环境可运行的方案。纯规则读取/校验可用 PowerShell 或 Python；如果结果会写 GitHub/API，则把远端权限和人工批准设计成单独阶段，避免在通用脚本中硬编码访问令牌。

## 5. 贴合学习者需求的应用案例

**SAP 合成案例：** 在个人 Windows 临时目录读取人工编写的 ABAP 风格教学片段清单 JSON。调用者只提供 `ManifestPath`；使用 `System.Text.Json.JsonDocument` 检查原始 JSON token，严格要求顶层是对象、`items` 是数组、每项是对象、`id` 与 `file` 是非空字符串。路径必须落在 `%LOCALAPPDATA%\AI-Mastery-Practice\AM-05-02-<GUID>` 随机命名练习子目录，拒绝 UNC/网络路径、profile 外路径和任一层 reparse point。脚本仅报告每个条目的虚构 ID、文件名、字符数和是否为空。不读取真实 SAP 工作区，不连接 SAP、公司 GitHub、RFC 或数据库。

输入例子：

```json
{
  "items": [
    {"id": "SYN-ABAP-001", "file": "sample_001.abap"},
    {"id": "SYN-ABAP-002", "file": "sample_002.abap"}
  ]
}
```

脚本契约：调用者只提供 `ManifestPath`，不能传入任意 `Root`。脚本限定文件必须位于 `$env:LOCALAPPDATA\AI-Mastery-Practice\AM-05-02-<32位GUID>\` 下，逐层拒绝 profile 外、UNC/网络路径和 reparse point。JSON 顶层必须是对象，`items` 必须是数组，每项必须是对象，`id` 与 `file` 必须是非空 JSON 字符串；JSON number、array、object、boolean 和 null 均不能被转换成字符串接受。文件必须是根目录内简单文件名。脚本只读。条目级失败逐项记录并继续检查其余条目；若任何条目失败，整批不输出成功清单，只输出错误并统一返回非零码。报告不评价 ABAP 语义，也不宣称 `abaplint` 或 SAP 运行通过。

## 6. 公司阅读｜理论部分

阅读脚本时沿着接口逐项追踪：

1. **入口：** 参数是否明确、必填校验是否发生在任何副作用之前？
2. **范围：** 脚本用相对路径时从哪里开始？是否规范化并拒绝根外路径？
3. **输入：** 只检查 JSON 可解析，还是也检查字段、类型、必填项、空字符串和文件是否存在？
4. **权限：** 为什么需要读取哪些目录？是否存在联网、创建任务、写入、删除或提权？
5. **失败：** 失败后退出码是否非零？错误信息是否能定位问题且不泄露秘密？
6. **复跑：** 相同输入再运行是否覆盖、重复创建或留下垃圾？
7. **证据：** 记录脚本哈希/版本、输入合成样例、命令、退出码和输出；日志本身也不能放入凭据。

对于 ABAP 场景，可以在没有 SAP 环境时用人工合成源码做文本规则检查或用 Python 编写逻辑参考测试；这些分别只说明静态规则或参考实现的结果，不能证明真实 ABAP 运行时与 SAP 表/业务集成正确。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows 10/11、PowerShell 7；个人用户权限；文本编辑器。首次执行前用 `$PSVersionTable.PSVersion` 确认版本并记录。
- 仅在 `%LOCALAPPDATA%\AI-Mastery-Practice` 个人目录创建合成 JSON 和空 `.abap` 文本文件。勿置于企业同步目录、共享盘或 NAS。
- 禁止管理员会话、联网请求、第三方模块、令牌、公司数据、文件写入/删除和 `Invoke-Expression`。先静态审代码；本课建议只读并把输出打印到终端。
- 若终端显示路径不在指定个人练习目录，或出现计划外网络/写入行为，立即停止并关闭会话。

### 操作步骤

1. 建立合成目录与清单：

   ```powershell
   $profileFull = [IO.Path]::GetFullPath($env:USERPROFILE).TrimEnd([IO.Path]::DirectorySeparatorChar)
   if ($profileFull.StartsWith('\\') -or ((Get-Item -LiteralPath $profileFull -Force).Attributes -band [IO.FileAttributes]::ReparsePoint)) {
       throw 'User profile is not a verified local directory; stop.'
   }
   $profileDrive = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($profileFull))
   if ($profileDrive.DriveType -ne [IO.DriveType]::Fixed) { throw 'User profile is not on a fixed local drive; stop.' }
   $localDataFull = [IO.Path]::GetFullPath($env:LOCALAPPDATA).TrimEnd([IO.Path]::DirectorySeparatorChar)
   $profilePrefix = $profileFull + [IO.Path]::DirectorySeparatorChar
   if (-not $localDataFull.StartsWith($profilePrefix, [StringComparison]::OrdinalIgnoreCase) -or $localDataFull.StartsWith('\\')) {
       throw 'LOCALAPPDATA is not inside the local user profile; stop.'
   }
   $localDrive = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($localDataFull))
   if ($localDrive.DriveType -ne [IO.DriveType]::Fixed) { throw 'LOCALAPPDATA is not on a fixed local drive; stop.' }
   $localDataRelative = $localDataFull.Substring($profilePrefix.Length)
   $pathCheck = $profileFull
   foreach ($segment in ($localDataRelative -split '[\\/]')) {
       if ([string]::IsNullOrWhiteSpace($segment)) { continue }
       $pathCheck = Join-Path $pathCheck $segment
       if (Test-Path -LiteralPath $pathCheck) {
           if ((Get-Item -LiteralPath $pathCheck -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
               throw 'LOCALAPPDATA has a reparse point in its path; stop.'
           }
       }
   }
   if ((Get-Item -LiteralPath $localDataFull -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
       throw 'LOCALAPPDATA is a reparse point; stop.'
   }
   $practiceBase = Join-Path $localDataFull 'AI-Mastery-Practice'
   if (-not (Test-Path -LiteralPath $practiceBase)) { New-Item -ItemType Directory -Path $practiceBase }
   if ((Get-Item -LiteralPath $practiceBase -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
       throw 'Practice base is a reparse point; stop.'
   }
   $root = Join-Path $practiceBase ('AM-05-02-' + [guid]::NewGuid().ToString('N'))
   if (Test-Path -LiteralPath $root) { throw 'The generated practice folder already exists; stop and choose a new GUID.' }
   New-Item -ItemType Directory -Path $root
   @'
   {"items":[{"id":"SYN-ABAP-001","file":"sample_001.abap"},{"id":"SYN-ABAP-002","file":"sample_002.abap"}]}
   '@ | Set-Content -Encoding utf8 (Join-Path $root 'manifest.json')
   'REPORT z_synthetic_001.' | Set-Content -Encoding utf8 (Join-Path $root 'sample_001.abap')
   '' | Set-Content -Encoding utf8 (Join-Path $root 'sample_002.abap')
   ```

   预期：目录仅含两份合成文件和 JSON；若 `root` 不是本机用户的 `%LOCALAPPDATA%` 固定磁盘路径，停止，不继续。

2. 在同一目录新建 `Inspect-SyntheticManifest.ps1`，写入只读脚本：

   ```powershell
   [CmdletBinding()]
   param(
       [Parameter(Mandatory)]
       [string] $ManifestPath
   )

   Set-StrictMode -Version Latest
   $ErrorActionPreference = 'Stop'

   $results = [Collections.Generic.List[object]]::new()
   $errors = [Collections.Generic.List[string]]::new()
   $jsonDoc = $null
   $itemsElement = $null
   $rootFull = $null
   $profileFull = $null
   $profilePrefix = $null
   $practiceBase = $null
   $practiceBasePrefix = $null

   function Assert-NoReparsePointWithinProfile {
       param([Parameter(Mandatory)][string] $Path)

       $fullPath = [IO.Path]::GetFullPath($Path)
       if (-not $fullPath.StartsWith($profilePrefix, [StringComparison]::OrdinalIgnoreCase)) {
           throw 'Path is outside the local user profile.'
       }
       $relative = $fullPath.Substring($profilePrefix.Length)
       $current = $profileFull
       foreach ($segment in ($relative -split '[\\/]')) {
           if ([string]::IsNullOrWhiteSpace($segment)) { continue }
           $current = Join-Path $current $segment
           if (Test-Path -LiteralPath $current) {
               $entry = Get-Item -LiteralPath $current -Force
               if (($entry.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
                   throw "Reparse points are not accepted in the practice path: $current"
               }
           }
       }
   }

   # Manifest-level failures stop item processing; item-level failures are collected
   # so later entries can still be inspected safely.
   try {
       if ($ManifestPath.StartsWith('\\') -or $ManifestPath.StartsWith('//')) {
           throw 'UNC and network paths are not accepted.'
       }
       $profileFull = [IO.Path]::GetFullPath($env:USERPROFILE).TrimEnd([IO.Path]::DirectorySeparatorChar)
       if ($profileFull.StartsWith('\\') -or $profileFull.StartsWith('//')) {
           throw 'The user profile resolves to a network path; stop and use a verified local profile.'
       }
       $profileDrive = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($profileFull))
       if ($profileDrive.DriveType -ne [IO.DriveType]::Fixed) {
           throw 'The user profile is not on a fixed local drive; stop.'
       }
       $profilePrefix = $profileFull + [IO.Path]::DirectorySeparatorChar
       $profileInfo = Get-Item -LiteralPath $profileFull -Force
       if (($profileInfo.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
           throw 'The user profile itself is a reparse point; stop.'
       }
       $localDataFull = [IO.Path]::GetFullPath($env:LOCALAPPDATA).TrimEnd([IO.Path]::DirectorySeparatorChar)
       if (-not $localDataFull.StartsWith($profilePrefix, [StringComparison]::OrdinalIgnoreCase) -or $localDataFull.StartsWith('\\')) {
           throw 'LOCALAPPDATA is not inside the local user profile.'
       }
       $localDrive = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($localDataFull))
       if ($localDrive.DriveType -ne [IO.DriveType]::Fixed) {
           throw 'LOCALAPPDATA is not on a fixed local drive.'
       }
       $practiceBase = [IO.Path]::GetFullPath((Join-Path $localDataFull 'AI-Mastery-Practice'))
       $practiceBasePrefix = $practiceBase.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
       $manifestFull = [IO.Path]::GetFullPath($ManifestPath)
       if (-not $manifestFull.StartsWith($practiceBasePrefix, [StringComparison]::OrdinalIgnoreCase)) {
           throw 'ManifestPath must be inside the personal LOCALAPPDATA\AI-Mastery-Practice folder.'
       }
       $rootFull = [IO.Path]::GetFullPath((Split-Path -Parent $manifestFull))
       if ((Split-Path -Parent $rootFull) -ne $practiceBase -or (Split-Path -Leaf $rootFull) -notmatch '^AM-05-02-[0-9a-fA-F]{32}$') {
           throw 'Root must be one randomly named AM-05-02-GUID child of the personal practice folder.'
       }
       $rootPrefix = $rootFull.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
       Assert-NoReparsePointWithinProfile -Path $manifestFull
       if (-not (Test-Path -LiteralPath $manifestFull -PathType Leaf)) {
           throw 'Manifest file does not exist.'
       }

       $text = Get-Content -LiteralPath $manifestFull -Raw
       $jsonDoc = [System.Text.Json.JsonDocument]::Parse($text)
       $jsonRoot = $jsonDoc.RootElement
       if ($jsonRoot.ValueKind -ne [System.Text.Json.JsonValueKind]::Object) {
           throw 'Manifest top level must be a JSON object.'
       }
       $itemsCandidate = $jsonRoot.GetProperty('items')
       if ($itemsCandidate.ValueKind -ne [System.Text.Json.JsonValueKind]::Array) {
           throw 'The items property must be a JSON array.'
       }
       if ($itemsCandidate.GetArrayLength() -eq 0) {
           throw 'The items array must not be empty.'
       }
       $itemsElement = $itemsCandidate
   }
   catch {
       $errors.Add(('Manifest: {0}' -f $_.Exception.Message))
   }

   if ($null -ne $itemsElement) {
       $itemIndex = 0
       foreach ($item in $itemsElement.EnumerateArray()) {
           $itemIndex++
           $itemId = '<missing-or-invalid-id>'
           try {
               if ($item.ValueKind -ne [System.Text.Json.JsonValueKind]::Object) {
                   throw 'Each items entry must be a JSON object.'
               }
               $idToken = $item.GetProperty('id')
               if ($idToken.ValueKind -ne [System.Text.Json.JsonValueKind]::String) {
                   throw 'id must be a JSON string.'
               }
               $itemId = $idToken.GetString()
               if ([string]::IsNullOrWhiteSpace($itemId)) {
                   throw 'id must be a non-empty JSON string.'
               }

               $fileToken = $item.GetProperty('file')
               if ($fileToken.ValueKind -ne [System.Text.Json.JsonValueKind]::String) {
                   throw 'file must be a JSON string.'
               }
               $fileName = $fileToken.GetString()
               if ([string]::IsNullOrWhiteSpace($fileName)) {
                   throw 'file must be a non-empty JSON string.'
               }
               if ($fileName -match '[\\/:]' -or $fileName -eq '.' -or $fileName -eq '..') {
                   throw 'File must be a simple file name, not a path.'
               }
               $candidate = [IO.Path]::GetFullPath((Join-Path $rootFull $fileName))
               if (-not $candidate.StartsWith($rootPrefix, [StringComparison]::OrdinalIgnoreCase)) {
                   throw 'Resolved file is outside Root.'
               }
               Assert-NoReparsePointWithinProfile -Path $candidate
               if (-not (Test-Path -LiteralPath $candidate -PathType Leaf)) {
                   throw 'Synthetic file not found.'
               }

               $info = Get-Item -LiteralPath $candidate
               if (($info.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
                   throw 'Reparse points are not accepted.'
               }
               $results.Add([pscustomobject]@{
                   Id = $itemId
                   File = [IO.Path]::GetFileName($candidate)
                   Characters = (Get-Content -LiteralPath $candidate -Raw).Length
                   Empty = ($info.Length -eq 0)
               })
           }
           catch {
               $errors.Add(('Item[{0}] ({1}): {2}' -f $itemIndex, $itemId, $_.Exception.Message))
               continue
           }
       }
   }

   # Dispose before reporting. If any item failed, suppress the partial success
   # list so callers cannot mistake a partial scan for a complete manifest result.
   if ($null -ne $jsonDoc) { $jsonDoc.Dispose() }
   if ($errors.Count -eq 0) {
       foreach ($result in $results) { Write-Output $result }
   }
   else {
       foreach ($errorMessage in $errors) { [Console]::Error.WriteLine($errorMessage) }
   }
   # One process exit decision, after every item has been examined.
   if ($errors.Count -gt 0) { exit 2 }
   exit 0
   ```

   预期：脚本仅列出 manifest 指向的文件名和长度；若 PowerShell 7 环境不能解析 `System.Text.Json` 类型，记录版本/错误并停止，不安装新模块或尝试替代转换。

3. 静态审查脚本后，从当前窗口启动一个 PowerShell 子进程运行（避免脚本中的 `exit` 结束当前交互 shell）：

   ```powershell
   $script = Join-Path $root 'Inspect-SyntheticManifest.ps1'
   $manifest = Join-Path $root 'manifest.json'
   pwsh -NoProfile -File $script -ManifestPath $manifest
   $LASTEXITCODE
   ```

   预期：所有项有效时列出两个合成 ID 和退出码 `0`。如有任何项无效，脚本先遍历并记录各项错误，再只输出错误、不输出部分成功清单，最终统一退出 `2`。脚本仅输出，不写报告文件。若输出或路径与预期不同，保留错误信息并停止；不要用管理员身份或放宽执行策略来绕过错误。

4. 复制 manifest 到同一随机练习子目录的 `manifest-invalid.json`，只在副本中将一个 `file` 改为 `..\outside.abap`，运行脚本验证路径越界被该项拒绝且后续条目仍被处理；最终应非零退出，stderr 含该项错误，stdout 不包含部分成功清单。若越界路径被接受或脚本在第一项错误后不检查后续项，停止，不用于其他数据。

5. 在副本中逐项构造无效输入：坏 JSON、顶层数组、`items` 是单一对象而非数组、`items` 含非对象元素、缺少 `id`、`id` 为 number/array、`file` 为 number/array。每次独立运行。预期：结构错误作为 manifest 级错误退出；条目级类型错误逐项记录且剩余条目继续检查；任一错误时不输出成功清单。这里检查 JSON 原始 token 类型，不使用 JSON Schema。

### 清理与回退

记录并确认 `$root` 的完整路径。确认其中只含本练习的合成文件后，可用资源管理器删除该唯一目录；若路径与预期不一致或目录内出现其他文件，停止删除，手工检查。练习没有创建计划任务、GitHub workflow、网络连接或凭据。

## 8. 常见错误及解决方案

- **双击脚本一闪而过 →** 宿主窗口关闭、错误输出看不到 → 从已打开的终端运行并检查 `$LASTEXITCODE` → 保持 shell 窗口 → 不要以管理员模式重跑。
- **PowerShell 7 中找不到 `System.Text.Json` →** 实际宿主或运行时不符 → 查看 `$PSVersionTable`、`$PSHOME` 和错误 → 停止并标 `blocked`，核对受支持环境 → 不下载模块或转用不等价的强制类型转换。
- **路径验证允许 `..`、映射盘或 junction →** 只检查输入字符串/盘符，没有规范化或核查父目录 → 检查规范化路径、固定本地盘、随机子目录名和每级属性 → 仅允许固定的 LOCALAPPDATA 基路径并拒绝任一 reparse point → 归属不明时停止。
- **JSON number 被当作字符串 ID →** 强制类型转换掩盖原始 token 类型 → 检查 `JsonElement.ValueKind` → 仅接受 `String` kind 后再取值并验证非空 → 不把 `[string]` 转换当作类型校验。
- **JSON 能解析但字段不符 →** 语法正确不代表结构/字段契约有效 → 查看顶层 kind、`items` kind 和字段 kind → 逐层检查 object/array/string；本练习不使用 JSON Schema → 契约不清楚时停止，不猜默认值。
- **第一条失败就中止，或错误后仍输出部分结果 →** 条目错误和批次结果契约不清 → 检查 item-local `try/catch`、循环后汇总和统一退出点 → 每项错误收集后继续；有错误时抑制成功清单并统一返回非零 → 确认日志列出全部拒绝项。
- **PowerShell 提示执行策略阻止 →** 用户/设备策略不允许该脚本 → 查看当前策略且遵守管理策略 → 先在允许的环境中审阅与练习，联系管理员解决授权 → 不要用绕过策略的命令或降低全局策略。
- **输出显示空文件但字符数异常 →** 空格、换行或 BOM 仍可能占字节/字符 → 检查字节长度与文本长度的区别 → 把“文件字节为零”定义为本案例空文件标准 → 不对内容含义作推断。

## 9. 课后练习、参考答案与验收标准

### 练习

扩展合成 manifest 检查器，使它拒绝：缺少 `items`、`items` 不是数组、数组元素不是对象、重复 ID、`id` 非字符串、`file` 非字符串、指向根外路径、缺文件。保留有效输入与所有负向样例；另构造一个同时含有效和无效 item 的混合输入，记录检查条目、输出流和退出码。不得加入写文件能力。

### 参考答案

<details><summary>展开参考答案</summary>

1. 用 `JsonDocument.RootElement.ValueKind` 要求顶层为 object，以 `GetProperty('items').ValueKind` 要求 items 为 array，且长度大于零；不用 `@($value).Count` 推断原始 JSON 数组类型。
2. 每个数组元素必须为 object；通过 `GetProperty` 取字段后，先要求 `id`、`file` 的 `ValueKind` 均为 String，再 `GetString()` 并检查非空。缺字段或类型不符在该 item 的 catch 中收集。
3. 在循环前用集合记录 ID；重复 ID 作为条目验证错误收集并继续遍历。
4. 先限制 `file` 是单一文件名，再计算完整路径；规范化后的路径必须在随机根目录内，并检查用户 profile 下的路径每一层都不是 reparse point。
5. 对每个目标用 `Test-Path -LiteralPath ... -PathType Leaf` 检查；缺文件时收集错误。循环结束后，如有任一错误，只输出全部错误到 stderr、不输出部分成功列表并统一退出非零；仅全数有效才输出结果并退出 0。不得创建/更改文件。

</details>

**验收标准：** 参数固定且路径只限随机 LOCALAPPDATA 练习子目录；拒绝 UNC/网络/映射盘、profile 外路径和 reparse point。严格检查 JSON object/array/object/string 原始类型，不将数字/数组强转成字符串。全有效时输出清单并退出 0；结构或条目错误退出非零；条目错误后仍检查剩余项；混合输入不输出部分成功清单，所有错误集中报告。保存脚本、合成样例、PowerShell 版本、命令、终端输出与退出码。未运行则逐项标 `not-run`，静态审查不能算实际运行证据。

## 10. 知识延伸及跨领域应用

- [AM-05-01](AM-05-01-event-conditions-triggers.md) 定义何时启动，[AM-05-03](AM-05-03-workflow-orchestration-state.md) 将脚本作为工作流中的一步传递显式状态。
- [AM-05-04](AM-05-04-idempotency-retry-state.md) 学习重复运行下的幂等和重试；涉及写文件前先为旧值/新值建立回退策略。
- SAP 脱离环境的代码检查可使用合成 ABAP 输入、`abaplint` 规则和 Python 纯逻辑参考测试；三者证明范围不同，不能互相替代。
- 使用 Codex/Skills 调用脚本时，Skill 说明不是执行授权；由宿主提供的工具权限、参数验证、确认步骤和实际执行日志分别核实。

## 11. 官方参考资料、版本及核实日期

- [PowerShell scripting documentation](https://learn.microsoft.com/en-us/powershell/scripting/overview?view=powershell-7.6)：Microsoft Learn，PowerShell 7.6 文档视图；概览脚本/自动化，核实日 2026-12-07。
- [about_Scripts](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_scripts?view=powershell-7.6)：Microsoft Learn，PowerShell 7.6 文档视图；脚本执行、参数与运行说明。执行策略不应误当为安全边界，核实日 2026-12-07。
- [about_Try_Catch_Finally](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_try_catch_finally?view=powershell-7.6)：Microsoft Learn，PowerShell 7.6 文档视图；终止错误、`try/catch/finally` 和资源清理，核实日 2026-12-07。
- [Statements: return and exit](https://learn.microsoft.com/en-us/powershell/scripting/lang-spec/chapter-08?view=powershell-7.5)：Microsoft PowerShell 语言规范 7.5 文档视图；`exit` 结束当前脚本并返回退出码；核实日 2026-12-08。本例仅在遍历和输出汇总后调用。
- [about_Error_Handling](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_error_handling?view=powershell-7.6)：Microsoft Learn PowerShell 7.6 文档视图；多输入处理时的错误范围和 `try/catch` 行为；核实日 2026-12-08。
- [JsonElement](https://learn.microsoft.com/en-us/dotnet/api/system.text.json.jsonelement) 与 [JsonDocument.Parse](https://learn.microsoft.com/en-us/dotnet/api/system.text.json.jsondocument.parse)：Microsoft .NET 官方 System.Text.Json API 文档，页面版本未标（`not-stated`）；用原始 JSON token 的 `ValueKind` 和 `GetProperty` 做结构/字段类型检查；核实日 2026-12-08。

**待核实项：** 设备预装 PowerShell 版本、执行策略、PowerShell 7.6/.NET 运行时在个人设备上的安装/更新状态均未核实；不需要安装即可阅读。本脚本手工验证 JSON 原始结构和字段类型，不声明 JSON Schema 验证；代码未运行。

### 实验与证据记录

- **检查项：** 合成清单读取与路径拒绝脚本
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 未运行；目标环境 PowerShell 7（待个人练习时记录精确版本）
- **操作或命令：** 未执行
- **预期结果：** 有效清单只读列出范围内文件；无效输入返回非零且不产生副作用
- **实际结果：** 未运行
- **证据位置与限制：** 此处示例代码为教材设计，未由作者执行；不能声称命令或安全性质已运行验证。

