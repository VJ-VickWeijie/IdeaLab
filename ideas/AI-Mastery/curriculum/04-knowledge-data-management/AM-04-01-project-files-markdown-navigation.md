---
id: AM-04-01
title: 项目文件组织与 Markdown 导航
module: "04"
lesson: "01"
prerequisites: [AM-03-03]
capability_tags: [KNOW, CTX]
reading_minutes: 30
practice_minutes: 45
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: About the repository README file | GitHub Docs
    url: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes
    source_version: "not-stated"
    checked_on: 2026-12-07
    source_type: official
  - title: Basic writing and formatting syntax | GitHub Docs
    url: https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
    source_version: "not-stated"
    checked_on: 2026-12-07
    source_type: official
---

# AM-04-01｜项目文件组织与 Markdown 导航

> 适用对象：需要让自己和 AI 在 GitHub 项目中快速定位材料、区分事实和状态的学习者　理论阅读：约 30 分钟　个人实操：约 45 分钟  
> 能力映射：KNOW、CTX　前置课程：[AM-03-03](../03-tasks-agents/AM-03-03-task-packages-handoff.md)

## 1. 学习目标与前置知识

学完后，你能够：

1. 为小型 GitHub 教学项目设计稳定、可扩展的目录层次，并解释每类文件的归属理由。
2. 使用 `README.md` 作为导航而非复制正文的入口，写出课程索引、项目入口、状态说明和相对链接。
3. 检查 Markdown 标题、列表、表格、链接和图片在 GitHub 手机与桌面阅读中的基本可读性。
4. 识别重复副本、过时入口、断链和将“计划/审查/实测”混写的维护风险。

**先修知识：** [AM-03-03](../03-tasks-agents/AM-03-03-task-packages-handoff.md) 的任务包、输入/输出与交接概念。无需登录 GitHub、安装编辑器或使用 AI 账户即可阅读。实操只在个人临时目录中编辑合成课程信息，不要整理或复制公司项目。

**最低验收：** 为一个 4 课合成项目交付目录树、根 README、模块 README 和至少 4 个可解析的相对链接；读者仅凭入口能找到课程、练习、来源和进度，且能分辨教材审查状态与实验状态。

## 2. 基本概念与专业术语

| 术语 | 解释 | 使用边界 |
|---|---|---|
| Repository / repo（仓库） | Git 版本控制的文件集合。 | GitHub 页面展示的分支内容会随当前分支变化；URL 不一定指向默认分支。 |
| `README.md` | 通常是读者进入仓库或子目录时首先看到的项目说明和入口。 | 不宜复制所有教材正文；主文档变更后，摘要和链接需保持同步。 |
| Markdown | 以纯文本标记标题、列表、代码、链接等结构的轻量格式。 | 渲染结果可能因平台和 GFM 支持而不同；不要只看本地源文本。 |
| GitHub Flavored Markdown (GFM) | GitHub 在 Markdown 基础上支持的表格、任务清单、引用等扩展。 | 复杂 HTML 或平台特定语法会降低跨环境可读性。 |
| 相对链接 | 相对于当前 Markdown 文件位置解析的链接，例如 `../projects/P01/README.md`。 | 在 GitHub 上会随当前分支解析；引用未合并文件会在默认分支形成断链。 |
| 锚点（anchor） | 标题或显式 ID 对应的页内目标。 | 自动锚点生成规则可能随标题改动；重命名标题后需复核链接。 |
| 单一事实来源（single source of truth） | 对同一状态/正文指定一个权威文件，其余位置通过链接引用。 | 不表示只能有一个导航入口；导航可有多处，但状态不得出现互相冲突的副本。 |
| 信息架构（information architecture） | 通过分类、命名和入口安排让读者理解内容关系的设计。 | 文件夹层级不是越深越好；过浅会混杂，过深会增加定位成本。 |
| 可访问性（accessibility） | 让不同设备和辅助技术都能理解页面内容。 | 图片需有说明，表格避免过宽；信息不可只靠颜色传达。 |

## 3. 底层运作原理

可把课程仓库理解为两张叠加的图：**文件树**提供归档位置，**链接图**提供读者的浏览路线。根 README 是入口节点，模块 README 是次级索引，课程文件承载正文，项目 README 连接实践说明、素材和证据日志。

```text
仓库根 README（项目目标、阶段状态、主要入口）
 ├─ curriculum/COURSE_CATALOG.md（完整稳定课程目录）
 ├─ curriculum/04-knowledge-data-management/README.md（模块入口）
 │   ├─ AM-04-01.md（单课正文）
 │   └─ ...
 ├─ projects/AM-P04-.../README.md（项目任务与验收）
 └─ progress.md / evidence/（状态和证据来源）
```

GitHub 根据当前 Markdown 文件所在位置解析相对路径，并在页面中将其转为当前分支对应的链接。根目录、`.github`、`docs` 中的 README 有特殊展示规则；子目录 README 也可作为该目录的入口。GitHub 还会从标题生成目录和锚点。以上是 GitHub 文档描述的当前行为；其他渲染器可能略有差别。

当内容重复保存时，维护者需要判断哪一份为准。比如课程完成数量如果同时写在根 README、周报和多个模块页，更新漏一处就会造成矛盾。设计上应将细粒度状态放入一个进度文件，由 README 链接过去；历史快照可以保留，但须标日期和“非当前状态”。

**教学简化：** 图中没有画 Git 分支、默认分支、PR 分支及 GitHub Pages。完整查阅路径是“仓库 → 分支/commit → 当前文件 → 链接目标”；在 PR 分支存在的相对链接，不代表默认分支已经有目标文件。

## 4. 主流工具及技术方案比较

| 方案 | 优点 | 代价或限制 | 适用场景 |
|---|---|---|---|
| 按模块分目录 + 每层 README | 定位清楚，可从手机逐级阅读；可并行维护。 | 需要维护模块导航和根入口；要防止同一内容多处复制。 | 课程、手册、长期项目资料；本课程推荐。 |
| 单个超长 Markdown | 搜索时只需打开一个文件，初期搭建快。 | 手机上滚动负担大；多人编辑容易冲突；内容主题边界不清。 | 仅适合短期、很小的笔记。 |
| GitHub Wiki | 适合独立知识页和页面式导航。 | 与代码分支/PR 的版本审阅可能分离；仓库工作流需另行维护。 | 需要独立维护者或知识库生命周期时。 |
| 静态站点生成器 | 可做搜索、主题和跨页导航。 | 引入依赖、构建/部署和版本维护；GitHub 原生浏览之外多一层失败点。 | 内容稳定且需要站点功能时；本项目当前不必为教材引入。 |
| 自动生成课程目录 | 避免手工清单和源文件不一致。 | 需要维护脚本和检查器；脚本输出本身需审阅。 | 文件规模稳定增长且有自动化能力时。 |

不以“层级深浅”做绝对排名。先采用清晰的文件夹和手写短导航；当重复维护成本高于自动化成本，再评估生成器。GitHub 的自动标题目录可补充页面内导航，但不能代替跨文件项目入口。

## 5. 贴合学习者需求的应用案例

**合成案例：** 为一个名为 `AI-Practice-Lab` 的个人课程仓库安排 4 课：`AM-X-01` 目录设计、`AM-X-02` Git 变更、`AM-X-03` 仓库指令、`AM-X-04` 检索基础。所有课程标题与文字都是人工构造，不引用 IdeaLab 的企业环境、SAP 项目或真实资料。

建议结构：

```text
AI-Practice-Lab/
├── README.md
├── curriculum/
│   ├── COURSE_CATALOG.md
│   └── module-04/
│       ├── README.md
│       ├── AM-X-01.md
│       ├── AM-X-02.md
│       ├── AM-X-03.md
│       └── AM-X-04.md
├── projects/
│   └── P04-synthetic-search/README.md
└── progress.md
```

根 README 只写项目一句话、当前状态、模块入口、目录和进度链接。模块 README 列 4 课和 P04 项目。课程文件包含正文和来源。`progress.md` 保存逐课状态，README 不复制一份计数。以后 Codex 需要读课程时，从入口链接定位，而不是假设它自动知道项目中有哪些文件。

## 6. 公司阅读｜理论部分

不需要打开 GitHub 或个人电脑。阅读任意项目资料时，可以先问：

1. **我在什么位置？** 页面标题/路径告诉我仓库、目录和文件。
2. **下一步去哪？** README 导航是否指向课程、任务和进度？
3. **这个状态从哪来？** 课程审查、所有者接受和实验日志是否分开？
4. **链接目标在哪个分支？** 链接能打开不必然说明默认分支也有目标；PR 预览可能显示新增文件。
5. **手机读得顺吗？** 标题短而描述性，表格窄，代码块可换行/横向查看，图片说明独立可读。

适用在 SAP 合成教学仓库的一个例子是：`projects/sap-abap-synthetic/README.md` 链接到规则说明和合成用例，而非把所有 JSONL、ABAP 片段塞进主页。目录可改善定位，但不构成任何代码已通过 lint 或 SAP 验证的证据。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows 10/11 个人电脑、文本编辑器和现代浏览器即可；无需 Git、GitHub 账户、网络、GPU、NAS 或 SAP。
- 在 `Documents\AI-Practice-Navigation` 新建练习目录；只使用第 5 节合成课程名，不复制公司或 IdeaLab 的私有材料。
- 若意外放入敏感文件，不要上传；删除临时副本并确认回收站/同步目录策略。停止条件：练习路径位于公司同步盘、共享 NAS 或不确定的 OneDrive 目录时，先换到个人本地目录。

### 操作步骤

1. **画目录。** 在 `navigation-plan.md` 写出根入口、课程目录、模块入口、4 课和项目入口。检查每个文件只放一个地方，导航项不存第二份正文。若职责不清，将信息归到范围最窄的 owner 文件。
2. **创建文件。** 在练习目录按第 5 节结构新建空 Markdown 文件；在每个文件首行写能描述内容的 `#` 标题。预期：文件树和图一致；若误建嵌套重复目录，先移动到预定位置再写链接。
3. **编写根 README。** 写一句项目用途、`## 当前状态`、`## 课程入口`、`## 综合项目`、`## 进度` 四个短区段。各区段使用 Markdown 相对链接。预期：每个链接目标相对 README 的路径都存在；不要用不存在的 `main`/PR 文件路径。
4. **编写模块 README。** 列 `AM-X-01` 到 `AM-X-04`、简短课程名、教材链接和 P04 项目入口。预期：读者可从根 README 点击到模块，再到课程；若链接地址含本地绝对路径，改成以当前 Markdown 文件为起点的相对路径。
5. **浏览器核对。** 可选：将练习仓库放进你自己的 GitHub 私有测试仓库前，逐页在 GitHub 网页检查标题目录、链接和代码块。此课程本身不要求上传；如果上传，确认所有内容纯合成、仓库隐私设置正确。预期：模块页链接在目标分支打开；出现 404 时检查大小写、相对路径层级、文件名扩展名和分支是否含目标文件。
6. **移动端检查。** 在窄窗口查看页面。长表拆为短段落/列表，宽代码块注明横向滚动，不以颜色单独表达状态。预期：不横向滚动页面即可理解课程顺序和验收条件。
7. **状态来源复核。** 只在 `progress.md` 中记录示例状态，注明 `planned` 与 `not-run`。如果页面写“reviewed”，应链接独立审查来源；本练习没有实际课程审查，不要写 `reviewed` 或 `accepted`。

### 清理与回退

练习内容在独立个人目录；完成后可保留作业，或删除整个 `AI-Practice-Lab` 临时目录。若上传了 GitHub 私人仓库，按其仓库删除流程移除测试副本；这不会自动撤销已公开复制的内容，因此上传前仍须检查数据边界。

## 8. 常见错误及解决方案

| 现象 | 可能原因 | 如何确认 | 修复步骤 | 仍无法解决时 |
|---|---|---|---|---|
| GitHub 显示 404 | 大小写错误、链接层级算错、分支缺少目标文件 | 从当前文件路径逐段解析链接；在同一分支搜索目标文件。 | 修正路径，或先将目标文件纳入同一变更，再检查 PR 预览。 | 目标不在当前分支时将链接标待建，不冒充有效导航。 |
| 根 README 已更新，模块页仍指旧课程名 | 多处复制目录造成失同步 | 搜索稳定课程 ID，比较每份条目的 owner。 | 以课程目录为准，README 留短标题和链接。 | 若课程 ID/标题由规范固定，先修正文档 owner，不临时改 ID。 |
| 锚点链接标题更改后失效 | GitHub 自动锚点依赖标题文本 | 在渲染页面点击标题锚点，再对照 URL fragment。 | 更新链接目标，检查大小写/标点和重复标题生成序号。 | 特殊符号或重复标题按 GitHub 页面实际锚点核实。 |
| 表格在手机上难读 | 列过多/长文字塞进单格 | 窄窗口实际查看。 | 改为每课一项短列表，减少列数。 | 保留表格仅作比较，不放长段落。 |
| GitHub README 截断 | 文件异常庞大 | 检查文件大小和页面截断提示。 | README 仅作导航，长内容移入专门章节页。 | 不依赖读者下载原始文件才能看核心内容。 |
| 旧状态与进度文件冲突 | 快照没有日期/owner 分散 | 检查状态更新时间和负责维护文件。 | 指向当前进度文件；旧记录注明日期和历史属性。 | 状态证据不明时用“待核实”，不猜最新值。 |

## 9. 课后练习、参考答案与验收标准

**输入材料：** 按第 5 节创建的 4 课和 P04 合成目录。**任务：** 新建根 README 与模块 README，为课程、项目、完整目录、进度分别提供导航；加入一条指向未来 `AM-X-05.md` 的链接，显式标作“待创建”。

### 参考答案

```markdown
# AI-Practice-Lab

用于学习 GitHub 课程文件组织的合成练习仓库。

## 课程
- [课程总目录](../COURSE_CATALOG.md)
- [模块 04｜知识与数据](README.md)

## 项目与进度
- [P04 综合练习](../../projects/AM-P04-knowledge-lifecycle/README.md)
- [学习进度](../../learning-progress.md)
```

模块 README 用 `AM-X-01` 到 `AM-X-04` 分行链接。`AM-X-05` 写成“待创建，目标文件尚不存在”，不使用可点击坏链；完成目标文件后再加链接。

**验收标准：** 目录至少 4 层或同等清晰的逻辑范围；根/模块入口都存在；全部现存目标可相对解析；不复制完整课程正文；未建目标注明待建；进度状态有唯一来源；移动端读者能在 3 次点击内从根入口到指定课程。至少保留目录草图、入口 Markdown 和链接逐项核对表。只写目录草图而未检查链接不能通过导航验收。

## 10. 知识延伸及跨领域应用

- [AM-04-02](AM-04-02-git-commit-diff.md) 衔接 Git 的版本记录；[AM-04-04](AM-04-04-knowledge-metadata-source-version.md) 衔接稳定 ID、来源和版本元数据；[AM-08-04](../08-ai-system-integration/AM-08-04-github-course-integration.md) 再做 GitHub 仓库内容集成。
- 对个人 NAS 资料，可使用相同“入口→主题→单份正文→索引”的结构；文件链接和访问权限由 NAS 的真实共享配置决定，Markdown 导航不会设置权限。
- 在 RAG 语料中保留标题层级、来源文件和相对位置，可让检索片段回溯到原文；目录不能替代来源引用和数据权限检查。
- GitHub 的相对链接自动跟随当前分支方便 PR 审阅，但默认分支、PR 分支和历史 commit 的文件集合可能不同；发布入口时应核对具体分支。

## 11. 官方参考资料、版本及核实日期

| 资料 | 版本与平台 | 核实日及用途 |
|---|---|---|
| [About the repository README file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) | GitHub Docs 页面未标版本；GitHub.com；`not-stated` | 2026-12-07。README 的常见用途、展示位置、标题目录和相对链接行为。 |
| [Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) | GitHub Flavored Markdown 文档；具体修订 `not-stated` | 2026-12-07。标题、列表、链接、表格等语法。 |

**待核实项：** GitHub UI/自动锚点细节可能调整；课程发布前在目标仓库当前分支重新核对链接和窄屏显示。

### 实验与证据记录

- **检查项：** 合成课程目录设计、README 导航和相对链接检查
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 个人 Windows；GitHub 渲染行为待练习时确认
- **操作或命令：** 未执行
- **预期结果：** 从根入口可找到模块、课程、项目和进度；现存相对链接有效
- **实际结果：** 未运行
- **证据位置与限制：** 待学员练习时保存；本教材本身不是实际 GitHub 导航验收记录。
