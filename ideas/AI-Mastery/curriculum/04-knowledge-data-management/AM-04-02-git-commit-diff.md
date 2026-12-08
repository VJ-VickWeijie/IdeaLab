---
id: AM-04-02
title: Git、提交与版本差异
module: "04"
lesson: "02"
prerequisites: [AM-02-02, AM-07-02]
capability_tags: [KNOW, TOOLS, SAFE]
reading_minutes: 35
practice_minutes: 55
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: Git User Manual
    url: https://git-scm.com/docs/user-manual
    source_version: "2.56.0 manual; latest patch listed 2.56.1"
    checked_on: 2026-12-07
    source_type: official
  - title: git-status
    url: https://git-scm.com/docs/git-status
    source_version: "current manual; exact page revision not-stated"
    checked_on: 2026-12-07
    source_type: official
  - title: git-diff
    url: https://git-scm.com/docs/git-diff
    source_version: "current manual; exact page revision not-stated"
    checked_on: 2026-12-07
    source_type: official
  - title: About pull requests
    url: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests
    source_version: "not-stated"
    checked_on: 2026-12-07
    source_type: official
---

# AM-04-02｜Git、提交与版本差异

> 适用对象：希望能追溯、审阅并安全恢复个人项目变更的 Windows/GitHub 使用者　理论阅读：约 35 分钟　个人实操：约 55 分钟  
> 能力映射：KNOW、TOOLS、SAFE　前置课程：[AM-02-02](../02-tools-operations/AM-02-02-windows-cli.md)、[AM-07-02](../07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md)

## 1. 学习目标与前置知识

学完后，你能够：

1. 区分工作目录、暂存区、提交和远程分支，解释某文件当前处于哪一层。
2. 用 `git status`、`git diff`、`git log` 盘点修改、确认暂存内容并阅读提交历史。
3. 在一次小型合成更改中创建明确提交，并用差异确认提交的文件和内容。
4. 在提交前发现凭据、企业源码或无关文件，决定停止、隔离或安全撤回。
5. 区分本地提交、推送到远程和创建 GitHub PR；Git 操作完成不代表审查或合并完成。

**先修：** [AM-02-02](../02-tools-operations/AM-02-02-windows-cli.md) 的 Windows CLI 基础、[AM-07-02](../07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md) 的隔离环境与最小权限。练习需要 Git for Windows；没有安装时先阅读理论、按课程外官方安装步骤核验来源与许可。不要在真实 SAP 项目或公司仓库里学习危险的 restore/reset 命令。

**最低验收：** 在独立临时仓库完成两次提交，分别观察 unstaged/staged/committed 状态，保存 `git status`、`git diff` 和 `git log` 摘要，并解释如何回退而不碰真实项目。

## 2. 基本概念与专业术语

| 术语 | 含义 | 重要边界 |
|---|---|---|
| Git | 分布式版本控制系统，记录文件内容和历史。 | 本地 Git 不会自动上传；联网行为由具体 `fetch/push` 等命令触发。 |
| Repository / 仓库 | Git 管理的文件和对象数据库，通常有隐藏的 `.git` 目录。 | 有 `.git` 不表示该仓库安全或私有。 |
| 工作目录（working tree） | 你正在查看和编辑的文件树。 | 未提交编辑都在此处。 |
| 暂存区 / index | 下一次 commit 计划包含的内容快照。 | `git add` 加入暂存区，不代表已提交或推送。 |
| Commit / 提交 | 指向根 tree 的不可变历史节点，含作者、时间、说明和 parent commit。 | 后续可以追加修正；已经推送的历史改写需谨慎。 |
| Branch / 分支 | 指向某提交的可移动引用名。 | 新分支可隔离一组工作；合并前仍需审阅。 |
| Remote / 远程 | 例如 `origin` 这样的远端仓库别名。 | 拉取和推送可能把代码/资料发送到网络服务。 |
| Diff / 差异 | 两个内容状态之间的增删变化。 | 差异输出也可能含密钥、个人信息或被删除敏感内容。 |
| HEAD | 当前检出的提交引用。 | `HEAD` 是相对概念；检查 `git status`/`git log` 了解当前点。 |
| Fast-forward | 当前分支引用可沿提交链向前移动而无需新合并提交的更新方式。 | 具体合并策略由仓库和平台配置决定。 |
| Restore | 从 index 或某个提交恢复工作树/暂存路径的命令。 | 可丢弃编辑；仅在明确的临时练习文件使用。 |

## 3. 底层运作原理

```text
编辑文件 → 工作目录修改
                    ↓ git add（选择要进入下一提交的内容）
                 暂存区
                    ↓ git commit（创建本地提交对象）
本地提交历史 ←──────┘
    ↓ git push（将提交发送到远端）
GitHub branch → Pull Request → 审阅/检查 → 人工决定合并
```

Git 以对象记录内容：blob 保存文件内容，tree 记录目录和 blob/tree 的连接，commit 引用根 tree 与父提交。每次提交保存整个项目状态的快照；相邻版本之间可以计算差异。用户日常不用直接操作底层对象，但“快照”模型有助理解：暂存区是下一快照的候选，commit 是本地历史节点，remote 是另一个仓库副本。

`git diff` 默认查看工作目录相对于暂存区的差别；`git diff --staged` 查看暂存区相对于当前 HEAD 的差别；`git diff HEAD` 综合显示工作目录与当前提交差别。阅读 PR diff 则是远端平台呈现两个分支/基线间改动，额外可能附检查、评论和审批信息。

### 状态机

| 状态 | 常用查看 | 可做什么 | 易犯误解 |
|---|---|---|---|
| 未跟踪（untracked） | `git status --short` | 检查文件是否属于本次任务再决定 add | Git 未跟踪不表示文件里没有秘密。 |
| 已修改未暂存 | `git diff -- path` | 逐段审阅并修正 | 普通 `git diff` 不显示已暂存版本。 |
| 已暂存 | `git diff --staged -- path` | 检查下次 commit 的确切内容 | `git add .` 可能带入所有未预期文件。 |
| 已提交 | `git log --oneline -n 5` | 查看提交说明/父链，比较版本 | 提交不是上传，更不等于 PR 合并。 |
| 已推送 | `git branch -vv` / GitHub 页面 | 检查远程跟踪关系和远端变更 | 已推送就可能被他人获取；删除本地不会收回副本。 |

**教学简化：** 分支、rebase 和 merge 的复杂冲突处理不在本课首次练习里。遇到不熟悉的冲突，不做 force push 或历史改写，先备份、记录状态并求助。

## 4. 主流工具及技术方案比较

| 方案 | 做什么 | 优点 | 限制/适用条件 |
|---|---|---|---|
| Git CLI | 直接运行 `status/add/diff/commit/log/restore` 等命令。 | 可复现、精确、能写清命令和路径。 | 路径和 restore/reset 选项易造成数据丢失；必须检查状态和参数。 |
| GitHub Desktop | 图形查看更改、选中文件并提交/推送。 | 视觉呈现变更，适合初学者审阅。 | 文件夹/差异操作受 GUI 支持范围限制；提交也可能泄密。 |
| GitHub PR 页面 | 展示分支差异、审阅评论和检查。 | 适合团队审阅和通过明确审批合并。 | PR 本身不是本地备份；公开仓库的内容可能已经可见。 |
| Codex/AI 辅助读 diff | 对人工提交的差异提出摘要和风险点。 | 可找遗漏、生成检查清单。 | AI 反馈不等于 Git 状态事实或完整安全扫描；需要人工对照实际 diff。 |
| 网页直接编辑 GitHub 文件 | 快速编辑少量文档。 | 不必先配置 Git CLI。 | 不便比较完整本地项目，权限和提交记录同样会对远端生效。 |

选择：对该学习者的 IdeaLab 教材，先在分支或独立练习仓库修改，使用 `git status` 与完整 diff 复核，再经 PR 进入审阅。原始任务库、SAP 生产代码和公司凭据都不是练习材料。

## 5. 贴合学习者需求的应用案例

**合成场景：** 个人 IdeaLab 风格的课程仓库中增加一段虚构 ABAP 教学说明与 JSON 测试向量。文件名为 `examples/demo-quantity.abap.txt` 和 `examples/demo-vectors.json`；值如 `SYN-ITEM-001`、数量 `0`、`3`、`-1` 均为人工构造。

修改后依次检查：

1. `git status` 中仅出现预期两个文件。
2. `git diff --` 检查编辑后的文本；若新文件未被追踪，先用 `git diff --no-index -- /dev/null examples/demo-vectors.json` 或先 add 到暂存区再看 staged diff。
3. `git diff --staged --check` 查找空白问题；然后逐文件用 `git diff --staged -- path` 看确切提交内容。
4. 以描述“增加合成数量边界样例”的提交说明创建本地提交。
5. `git show --stat --oneline HEAD` 与 `git show --format=fuller --no-ext-diff HEAD` 复核提交文件和正文。

此流程没有连接 SAP，不执行 ABAP 检查，也不代表 JSON/业务规则测试通过。若在个人仓库后来创建 PR，检查变更范围、分支名、公开性、密钥和 reviewer；合并由项目授权流程决定。

## 6. 公司阅读｜理论部分

Git 的价值不只在“能撤销”，还在于把改变拆成可读证据。一次高质量提交可回答：**改什么、为何改、怎么验证、还有什么没验证？** 一个逻辑目的对应一组尽量聚焦的文件，提交说明用动词和目的，差异让审阅者能独立检查。

在公司代码情境中，读 diff 要先看文件列表和范围，再看每个关键逻辑分支；不要因文件名熟悉就忽略删除/重命名。SAP 相关教学采用纯合成源码和虚构业务规则；生产代码的分支/提交必须按公司审批和系统权限操作，不受本课程指引替代。

差异检查是代码审阅的一环而非全体：它能显示文本变化，却不能单独证明代码在目标环境可编译、性能合格、业务规则无遗漏或密钥已经从历史/附件里移除。写作、静态检查、测试与平台验收须分别记录。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- 个人 Windows 10/11；安装并记录 Git for Windows 的版本，练习使用 PowerShell。若缺少 Git，只阅读本节；后续按 `git-scm.com` 官方安装入口操作。
- 仅在新建的个人临时目录运行。**禁止**在实际 IdeaLab、公司代码、SAP 工作树或 NAS 同步目录运行恢复/清理命令。
- 不连接远程，不设置 Git 凭据，不推送；只使用两份虚构文本。运行命令前用 `Get-Location` 确认目录。
- 危险恢复命令只对下方确切临时文件演示；出现未预料文件或初始 `git status` 非空时停止，不执行 `restore/reset/clean`。

### 操作步骤

1. 在 PowerShell 手工创建并进入空临时目录 `Documents\git-practice-demo`；执行 `git --version`、`git init`、`git status --short --branch`。预期：目录初始化为本地仓库且工作树干净；失败时记录错误，不在其他仓库重试。
2. 用编辑器新建 `README.md`，写 `# Synthetic Git Lab` 和一行说明，保存；执行 `git status --short` 与 `git diff -- README.md`。预期：文件显示为未跟踪，因此普通 diff 可能没有内容。
3. 执行 `git add -- README.md`；再执行 `git status --short`、`git diff --staged -- README.md`。预期：状态显示暂存，staged diff 显示新文件内容。若有个人文件被一并暂存，立即用该文件路径执行 `git restore --staged -- <确切路径>`，再核对状态。
4. 执行 `git commit -m "Add synthetic lab README"`。提交身份未配置时不要使用真实邮箱；只在临时环境设置虚构或个人认可的本地 identity，或停止并记录未完成。预期：本地 commit 建立，未上传远程。
5. 再次修改 README，添加“只供合成数据练习”。执行 `git diff -- README.md`，随后 `git add -- README.md`、`git diff --staged --check` 和 `git diff --staged -- README.md`。预期：先看到未暂存差异，后看到待提交差异。发现秘密/真实资料立即停止，不提交。
6. 执行 `git commit -m "Clarify synthetic-only scope"`，再运行 `git status --short --branch`、`git log --oneline -n 3` 和 `git show --stat --oneline HEAD`。预期：工作树干净，历史中有两个清晰本地提交。
7. **恢复演练仅在此临时仓库进行：** 编辑 `README.md` 添加一行 `temporary-draft`，执行 `git status --short`、`git diff -- README.md`，口头判断此修改未暂存且应保留历史。然后用 `git restore -- README.md` 丢弃这条未暂存的临时编辑，并运行 `git status --short`。预期：工作树回到第二次 commit，不再显示修改。若路径或目录确认不一致，跳过 restore，直接停止。
8. 不运行 `git push`、`git clean`、`git reset --hard`、`git rebase`。在个人仓库未来 PR 中，通过 GitHub 页面阅读完整 Files changed 和 base/head；记录审阅意见，不点击 merge。

### 清理与回退

演练可保留 `git-practice-demo` 作为教材笔记。需要删除时先关闭 PowerShell，人工确认路径只指向专用临时目录且里面没有其他资料，再通过资源管理器删除。练习无远程、无凭据、无 SAP 环境，因此不需要撤销远端权限。

## 8. 常见错误及解决方案

| 现象 | 可能原因 | 如何确认 | 修复步骤 | 无法解决时 |
|---|---|---|---|---|
| 提交后 `git status` 仍有修改 | commit 前修改了另一个文件，或只暂存了部分内容 | 比较 staged/unstaged 状态与 `git show --stat HEAD`。 | 逐项复核；需要时另做清楚说明的提交。 | 不用 `add .` 掩盖差异。 |
| 新文件不出现在 `git diff` | 未跟踪文件不在普通 diff 范围 | 看 `git status --short` 中 `??`。 | `git add -- <确切文件>` 后看 staged diff；不确定时不 add。 | 文件来自公司/真实 SAP 环境就立即停止。 |
| `git restore` 后内容消失 | 从 index/HEAD 恢复覆盖工作区修改 | 临时目录的 `git status` 和 `git log`。 | 若内容仍重要，不继续写入，先从编辑器 undo/备份尝试恢复；避免误报已恢复。 | Git 通常不能恢复未提交的任意编辑；靠备份，故先限于临时文件。 |
| diff 中意外出现 token/个人信息 | 文件、`.env`、截图或历史内容混入 | 搜索 diff 和文件列表；不复制其值进报告。 | 停止提交；若未提交，从暂存和工作区移除并确认；若已推送，按安全流程轮换/删除并通知 owner。 | 仅从当前文件删除不保证历史副本消失。 |
| commit identity 错误 | 全局 Git 用户名/邮箱未设或不匹配 | `git log --format=fuller -1`。 | 在临时仓库设置 local identity；若真实项目已提交错误作者，按授权流程处理。 | 不借用他人/公司邮箱伪造身份。 |
| 本地有 commit，但 GitHub 没有 | 尚未推送或当前 remote/branch 不匹配 | `git status -sb`、`git remote -v`；只读检查。 | 对课程练习先保留本地；真实项目先确认远端和权限再推送。 | 不盲目 `git push --force`。 |
| 无法理解冲突或历史重写 | 操作超出初学范围 | `git status` 显示 merge/rebase 中状态。 | 停止执行命令，备份目录并找负责人复核。 | 不在真实 SAP/生产仓库试错。 |

## 9. 课后练习、参考答案与验收标准

**输入：** 临时仓库里有 `README.md`（已提交）、`examples/case.json`（未跟踪）、`notes.md`（已跟踪且修改）。运行 `git status --short` 输出：

```text
 M notes.md
?? examples/case.json
```

**任务：** 只把 `case.json` 加入下一提交；检查它的准确差异；不要提交 `notes.md`；最后解释哪些证据能证明文件留在本地。

<details>
<summary>展开参考答案</summary>

```powershell
git add -- examples/case.json
git status --short
git diff --staged -- examples/case.json
git diff --staged --check
git diff -- notes.md
```

预期 status 里 `examples/case.json` 标记为 staged 新文件、`notes.md` 仍是 unstaged。审阅 staged diff 后才 commit。仅看到 commit hash 说明本地有提交对象，不一定能证明“未推送”；还应只读查看 remote/upstream 或仓库网页确认，未连接远端时说明“本次练习未配置/使用 remote”。

</details>

**验收标准：** 正确区分三层状态；staged diff 只含目标文件；unstaged `notes.md` 留在差异之外；提交说明可读；未推送。提交次数或代码看似正确不是质量验证；SAP 代码未运行时不能写语法/业务测试通过。

## 10. 知识延伸及跨领域应用

- [AM-04-01](AM-04-01-project-files-markdown-navigation.md) 的项目导航应与文件历史一起更新；[AM-04-03](AM-04-03-agents-instructions-priority.md) 需要版本化仓库指令；[AM-08-04](../08-ai-system-integration/AM-08-04-github-course-integration.md) 会将提交、审阅和 GitHub 导航合并为可控发布流程。
- 对教学 ABAP 可比较两版合成代码，读 diff 找到条件边界变化；纯逻辑测试需另写输入/期望向量并实际执行。Git diff 本身不运行代码。
- Git 也是知识资产的更新轨迹：课程来源、模型版本和索引参数若变化，应提交可审阅的 metadata 差异；向量索引需同步重建时，在提交日志说明。
- GitHub PR 的审查、状态检查与 merge 权限属于仓库治理层；本地 commit 的存在不代表 PR 已被批准或合并。

## 11. 官方参考资料、版本及核实日期

| 资料 | 版本与平台 | 日期/边界 |
|---|---|---|
| [Git User Manual](https://git-scm.com/docs/user-manual) | 网页当前列出 user-manual 2.56.0，最新 patch 列 2.56.1；2026-12-07 | Git 对象模型、索引、提交和分支基本原理；安装版本以本机 `git --version` 为准。 |
| [git-status](https://git-scm.com/docs/git-status) | Git 当前手册；具体页面 revision `not-stated` | 2026-12-07；检查工作树和暂存状态。 |
| [git-diff](https://git-scm.com/docs/git-diff) | Git 当前手册；具体页面 revision `not-stated` | 2026-12-07；比较工作树、index 和提交差异。 |
| [About pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests) | GitHub Docs 页面 `not-stated` | 2026-12-07；远端 pull request 的审阅/合并流程。 |

**待核实项：** Git CLI/GUI 功能和 GitHub 仓库策略会变。练习前查看本机版本、仓库默认分支和权限；本文不代表个人仓库或公司流程实测。

### 实验与证据记录

- **检查项：** Git 状态、暂存差异、本地提交历史和临时文件恢复演练
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 未来个人 Windows；Git for Windows 版本待练习时记录
- **操作或命令：** 未执行
- **预期结果：** 能区分工作树/暂存/提交，并只恢复专用练习文件
- **实际结果：** 未运行
- **证据位置与限制：** 待个人练习日志；本文命令说明不是运行证据。
