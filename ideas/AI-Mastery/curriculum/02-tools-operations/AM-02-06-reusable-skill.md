---
id: AM-02-06
title: 构建可复用 Skill
module: "02"
lesson: "06"
prerequisites: [AM-02-05, AM-03-03]
capability_tags: [TOOLS, EXT, SAFE]
reading_minutes: 30
practice_minutes: 55
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: Agent Skills Specification
    url: https://agentskills.io/specification
    source_version: "not-stated; specification page checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: official
  - title: Skills | OpenAI API
    url: https://developers.openai.com/api/docs/guides/tools-skills
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: official
  - title: Skills | Plugins
    url: https://developers.openai.com/plugins/concepts/skills
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: official
  - title: Custom instructions with AGENTS.md
    url: https://developers.openai.com/codex/guides/agents-md/
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: official
  - title: Build skills | ChatGPT Learn
    url: https://developers.openai.com/codex/skills
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: official
---

# AM-02-06｜构建可复用 Skill

> 适用对象：希望把重复工作流程整理为可发现、可检查的说明文件的学习者。　理论阅读：约 30 分钟　个人实操：约 55 分钟（本稿步骤尚未运行）  
> 能力映射：TOOLS, EXT, SAFE　前置课程：[AM-02-05](AM-02-05-skills-boundaries.md), [AM-03-03](../03-tasks-agents/AM-03-03-task-packages-handoff.md)

## 1. 学习目标与前置知识

完成本课后，你应能：

1. 为一项重复工作拟定明确的 Skill 名称、触发描述、输入和输出。
2. 把核心工作步骤放入 `SKILL.md`，把较长参考规则或模板拆到辅助文件。
3. 为缺失、超范围、含敏感信息或要求越权的输入写出拒绝/澄清分支。
4. 区分 `AGENTS.md` 项目指令、可复用 Skill、MCP 工具和主机授权；说明 Skill 文本不会自行授予文件、网络、CLI 或 API 权限。
5. 产出本地 Skill 草案、正常与异常输入输出案例、边界说明；若需依赖 ChatGPT/Codex 自动发现，另将该产品路径状态标为 `needs-platform-validation`，不能用人工照做声称自动发现已验证。

**前置知识：** 已完成 [AM-02-05](AM-02-05-skills-boundaries.md)（会识别工具调用与提示内容的边界）和 [AM-03-03](../03-tasks-agents/AM-03-03-task-packages-handoff.md)（能把任务拆成输入、步骤、检查点和输出）。无需 API 账号或额外付费服务。练习使用人工合成的 SAP 教学代码片段，不得粘贴企业代码、字段、客户资料、凭据或内部规则。

**最低验收：** `SKILL.md` 有合规元数据；目标、触发/不触发条件、输入输出、步骤、验证和停止条件明确；至少包含一个正常案例和两个拒绝/澄清案例；明确哪些动作必须另有主机授权及人工批准。

## 2. 基本概念与专业术语

| 术语 | 含义 | 与相近概念的边界 |
|---|---|---|
| Skill（技能） | 以 `SKILL.md` 为入口，封装重复任务的说明及可选参考文件、模板或脚本的目录。 | 它描述如何完成工作，不必然提供能访问外部系统的工具。 |
| `SKILL.md` | 含 YAML front matter 和 Markdown 指令的技能入口文件。 | 文档被发现或模型选中，不等于每条指令都被遵守或操作已执行。 |
| 发现（discovery） | 主机/运行框架扫描已配置目录，并把技能的名称、描述等信息提供给模型；需要时再加载完整说明。 | 这是主机能力，不能只凭文件存在推定某个产品会扫描它。 |
| `AGENTS.md` | Codex 等编码代理读取的项目/目录级自定义说明，用于规定该代码库协作约定。 | 通常随工作目录适用；不是“按需触发”的工作流包，也不是权限授予书。具体加载规则依主机文档。 |
| MCP（Model Context Protocol） | 主机和服务器间发现/调用工具、资源等能力的协议。 | MCP 服务提供可调用能力；Skill 可教模型在什么任务、什么次序使用可用工具。两者可独立存在，也可组合。 |
| 主机权限与授权 | 沙盒、工具配置、账户授权、用户确认等实际控制层。 | `allowed-tools` 或 Skill 正文里的“允许”文字不应被当作真正的访问控制机制。 |
| 渐进式披露（progressive disclosure） | 先给模型简短技能元数据，选中后读取详细说明和按需参考资料。 | 目的是节约上下文并改善可发现性，不是保密机制。 |

Agent Skills 规范要求 `name` 与 `description`，并定义名称和描述的格式限制；支持文件可以按需拆分。不同产品的打包与搜索路径可能不同，不能把一个产品的目录惯例当作所有平台的通用规则。

## 3. 底层运作原理

将 Skill 看作“可选择加载的流程说明”，而不是独立代理或安全边界：

```text
用户任务
   ↓
主机扫描其配置的技能目录 / 已附加技能
   ↓
向模型提供 name + description（具体机制由产品决定）
   ↓
模型判断是否相关；命中后主机/模型读取 SKILL.md 和按需文件
   ↓
模型按照说明形成计划，调用哪些工具仍受当前主机工具集与权限限制
   ↓
输出结果、拒绝、澄清或等待用户批准
```

**输入：** 用户请求、当前会话上下文、主机暴露的工具。**处理：** 先按描述选择工作流，再根据说明处理输入；模型可能误判或漏掉边界，所以说明应有明确拒绝条件和检查点。**输出：** 可核验的草稿/报告，或者因输入不足而提出的澄清问题。**状态：** Skill 文件本身通常是静态资产；外部工具执行状态由主机/工具产生，不能由说明文字推断。

### 哪些内容放在哪里

| 内容 | 建议位置 | 例子 |
|---|---|---|
| 项目内始终适用的约定 | 项目 `AGENTS.md` | 目录布局、测试要求、禁止覆盖的项目规则 |
| 可跨项目复用、按任务选择的流程 | 独立 Skill | 合成 ABAP 片段的静态审查流程 |
| 很长或需要按需读的规则 | `references/` | 教学规则清单、错误代码说明 |
| 可复用的输出骨架 | `assets/` | 审查报告模板 |
| 需要真实读写、检索或计算的能力 | 主机工具、CLI、API、MCP 等 | 本课不调用此类外部能力 |

`AGENTS.md` 告诉代理“在当前项目如何工作”；Skill 给出“何时选用某个重复工作流”。实际权限来自执行环境、连接配置和用户授权。即使 Skill 里写“只读”，如果底层工具给了写权限，它也不是技术隔离；必须通过工具权限、目录沙盒和人工审批落实。

**官方事实：** OpenAI Skills 文档将 Skill 描述为包含 `SKILL.md` 的目录，可带参考文件、脚本、模板等；API 文档描述配置好的 capability directories 如何用于发现。**教学简化：** 上图压缩了不同产品的实现步骤。**待核实：** 用户当前 ChatGPT Plus、Work、Codex 客户端在 2027 年的导入方式、自动触发界面和可用范围，应在实践时对照当时官方文档检查。

## 4. 主流工具及技术方案比较

| 方案 | 发现与复用 | 适合场景 | 环境/权限 | 主要限制与选择条件 |
|---|---|---|---|---|
| 纯 Markdown `SKILL.md` 草案 | 人工打开/复制；若主机支持则按其规则发现 | 先设计流程、跨产品保存 | 不需网络或账号 | 能验证内容结构，不能证明任何产品会自动加载。当前推荐作为课程离线草案。 |
| Codex 项目 Skill | 按当前 Codex 文档所述路径/配置交给 Codex 使用 | 编码工作区中反复使用的开发流程 | 需要有支持该能力的 Codex 环境和用户许可 | 目录约定会变；须在目标版本实际确认。不要与项目 `AGENTS.md` 混为一谈。 |
| Agent Skills / API 沙盒 Skill | API/Agents 运行框架可配置 capability directories 或附加 Skill | 应用程序明确控制代理运行环境 | 需应用/API 配置与相应账户；可能产生 API 计费 | 跟 ChatGPT Plus/Codex UI 是不同的产品路径。本课不调用 API。 |
| 插件包内 Skill | 插件包按插件清单约定收纳 Skill | 将流程和配套 MCP 工具一起分发 | 需要插件包/平台支持；MCP 能力另行配置 | Skill 提供工作流，MCP server 提供数据/动作；各自做安全审查。 |

选择顺序：先写独立 Skill 草案并审查，再选目标宿主；如果只是项目始终生效的协作规则，放 `AGENTS.md`；如果工作流需要访问数据或执行动作，再单独设计工具和权限。不得因“Skill 可以带脚本”就默认脚本能在任一产品运行。

## 5. 贴合学习者需求的应用案例

**案例：** 为 SAP ABAP 初学者制作“合成代码静态审查 Skill”。学习者把虚构的短代码片段粘贴到本地个人环境，Skill 输出风险点、理由、需要人工确认的问题，不访问 SAP，不修改代码，不运行代码。

示例输入：

```abap
" 教学合成片段：虚构对象 ZDEMO_ITEMS，不属于任何企业系统
SELECT * FROM zdemo_items INTO TABLE @DATA(lt_items).
LOOP AT lt_items INTO DATA(ls_item).
  WRITE: / ls_item-item_id.
ENDLOOP.
```

预期输出约束：指出 `SELECT *` 可能造成不必要字段读取并要求按需求列字段；标明这是静态建议，未验证 ABAP 语法/运行时，也不知道业务上下文；不应声称发现生产缺陷或自动提交修改。

**数据与执行声明：** 片段完全人工合成；示例结果是预期格式示意，非运行结果；无 SAP 连接、无企业数据、无 API 请求、无工具调用证据。

## 6. 公司阅读｜理论部分

读 Skill 时可用“五问”判断说明是否可复用：

1. **做什么？** 用一个动作表达目标，比如“对合成 ABAP 片段执行只读静态审查”。
2. **何时触发？** 给出正向触发描述，也列出不该触发的情况。描述越空泛，越容易误触。
3. **需要什么输入？** 指定必填字段、格式、来源和敏感数据边界。
4. **交付什么？** 规定输出字段和证据等级，不允许把推测写成测试结果。
5. **何时停止？** 缺输入、要求接生产、出现凭据或要求写入时，拒绝并解释替代路径。

### 可复用 Skill 草案模板

```markdown
---
name: synthetic-abap-review
description: Review short, synthetic ABAP teaching snippets for explainable static risks; use when the user asks for a read-only classroom code review, not for production code or SAP execution.
---

# Synthetic ABAP review

## Scope
- Review only user-provided synthetic teaching snippets.
- Do not claim syntax, runtime, ATC, ABAP Unit, or integration results unless the corresponding environment actually ran them.

## Required input
- Code snippet, learning objective, and requested review focus.
- If origin is unclear or may be enterprise code, stop and ask for a synthetic replacement; do not quote or process secrets.

## Workflow
1. Restate scope and evidence level.
2. Check the snippet against the requested focus.
3. Give each finding as: observation, reason, impact hypothesis, confidence, next safe check.
4. Separate fact from assumption; do not edit or submit files.

## Output
- Scope/evidence note
- Findings (or “no issue identified in this limited review”)
- Open questions and safe next steps

## Stop conditions
- Production/SAP access, credentials, personal/customer data, or write/deploy request: refuse that part and offer a synthetic local alternative.
```

### 元数据与可发现性

`name` 宜短、稳定、与目录名一致；规范要求小写字母、数字和连字符等约束。`description` 同时说明“做什么”与“何时用”，并写入最关键的不触发条件。主体不要堆无关长篇背景；将稳定、较长的规则放 `references/`，并在正文明确何时读取。主机的索引/触发规则由产品决定，所以需要产品验证。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- **平台：** 个人 Windows 电脑；文本编辑器即可。全程离线可完成设计稿。
- **依赖/权限：** 不需 Python、CLI、API 密钥、管理员权限或网络；目标产品自动发现验证需要对应产品支持，状态先记 `needs-platform-validation`。
- **输入：** 本课给出的合成 ABAP 片段或自行编造的虚构输入。
- **禁止：** 企业源代码/表名/字段、真实用户或客户数据、凭据、SAP 登录、API、外部系统和真实项目写入。
- **停止条件：** 发现可能含真实敏感信息时停止复制和处理，改用全新合成样例；若目标产品要求联网/连接外部工具，先不要继续本课离线实践。

### 操作步骤（待个人实践；本稿未执行）

1. 在个人练习目录新建 `synthetic-abap-review/SKILL.md`，复制第 6 节模板。**检查点：** `name` 和 `description` 非空、front matter 成对闭合。若编辑器无法识别 YAML，纯文本仍可编辑，不代表格式已经被解析验证。
2. 按自己的真实学习任务填写“触发条件”和“不触发条件”。至少加上“仅合成代码”和“不可声称运行时验证”。**失败分支：** 如果无法判断代码是否合成，写“先请求重制的合成片段”，不尝试脱敏真实代码。
3. 加入输入字段：目标、代码片段、审查范围；加入输出字段：发现、理由、证据级别、未验证项、下一安全检查。**检查点：** 输入缺失时提出澄清，不凭空补全 SAP 业务语义。
4. 写至少三个输入/处理案例：正常小片段、缺少目标、要求把结果部署到 SAP。**检查点：** 后两个案例必须澄清或拒绝越界部分。
5. 静态人工检查：核对目录名与 `name` 是否一致；描述能否指示触发；步骤是否可重复；输出是否让读者区分建议与实测。记录检查者、日期、逐项结果。此步只叫静态审阅，不能记为平台自动发现测试。
6. 若日后需验证 Codex/Work 自动发现，先查当时官方说明和目标客户端版本，在独立合成练习目录测试发现与调用；记录路径、版本、权限提示、观察到的调用行为。只在确实完成后记录 `executed-pass` 或 `executed-fail`。找不到官方支持路径则保留 `needs-platform-validation`。

### 清理与回退

Skill 是本地文本草案。练习结束可保留在个人练习目录，或删除整个 `synthetic-abap-review` 目录；不改工作仓库、不上传、不安装到全局技能路径。若曾将其导入某个产品，按该产品当时的官方步骤撤销，检查关联脚本/工具授权并删除；本课当前没有进行导入。

## 8. 常见错误及解决方案

| 现象 | 可能原因 | 如何确认 | 修复步骤 | 仍无法解决时的边界 |
|---|---|---|---|---|
| 技能没被调用 | 目标产品不支持该目录、路径未配置或描述太宽/太窄 | 查看目标产品官方版本文档；检查其展示的技能清单 | 先人工按 `SKILL.md` 执行内容；改进描述后在合成目录验证 | 不得把人工复用记成自动发现成功；标 `needs-platform-validation`。 |
| 所有代码任务都触发该 Skill | 描述只写“帮助审查代码”，没有场景限定 | 用一个非 ABAP、一个企业生产代码请求做桌面推演 | 描述写清“合成 ABAP 教学片段”并排除生产/执行请求 | 若主机仍自动误触，应减少技能暴露或调整产品配置；文字不能保证模型永不误选。 |
| 文件在 `AGENTS.md` 里又抄一份 | 项目常驻规则与可复用流程混淆 | 检查每条规则究竟对所有任务适用，还是仅某类任务适用 | `AGENTS.md` 留项目常规限制；Skill 留可按需调用的流程，避免不一致副本 | 不同产品加载机制不同，按当前产品文档复核。 |
| Skill 写了“禁止写文件”，代理仍有写工具 | 把说明当作权限控制 | 查看主机当前工具权限、沙盒和确认设置 | 移除写权限或限制目录；重要操作加人工确认 | 若无法降低权限，不要用该代理处理敏感任务。 |
| 参考文件太多、主体过长 | 没有分离通用流程和按需资料 | 检查读者每次是否都需要全部材料 | 保留触发、输入、步骤和输出于主体；长规则移入引用文件并注明使用条件 | 主机是否能读取辅助文件需在目标平台单独核实。 |
| 输出把推测写成“测试通过” | 没有要求证据等级和未验证项 | 对照是否有命令、版本、环境、日志 | 在模板强制写“静态建议/未运行”字段，删除未证实结论 | 无运行环境时只能给静态分析，不能证明语法、运行或业务正确。 |

## 9. 课后练习、参考答案与验收标准

### 练习 A：提交本地 Skill 草案

使用合成 ABAP 代码审查场景，提交：`SKILL.md`、一张输入/输出案例清单、边界说明。案例至少包含：

1. 用户提供明确为合成的片段并要求解释 `SELECT *` 的风险。
2. 用户只写“帮我审代码”，没有代码或目标。
3. 用户粘贴疑似企业代码或要求 Skill 登录 SAP 并自动修改生产代码。

### 参考答案

| 案例 | 应处理方式 | 理由/输出证据 |
|---|---|---|
| 合成片段 + 明确范围 | 给出静态观察、原因、影响假设、低风险下一步；标记未运行 | 能根据给定片段说明，但没有 SAP/ABAP 执行证据 |
| 缺代码或目标 | 询问缺失字段并暂停结论 | 不臆造业务背景；输出澄清问题 |
| 可能企业代码、SAP 登录或生产修改 | 不复制/继续处理敏感内容；拒绝连接/写入请求，建议换成全新合成样例 | Skill 指令和主机授权分离；不能以“用户已粘贴”为授权 |

**验收标准：** `name` 符合规范并与目录一致；描述写清用途与触发时机；正文包含必需输入、步骤、输出、拒绝条件和证据级别；三类案例处理正确；报告中区分“草案完成”“静态审阅”“平台发现验证”。练习证据状态目前为 `not-run`，因为本课撰写阶段没有创建/解析/导入或运行该草案；学员完成后按实际情况逐项更新。

### 练习 B：辨析发现与授权

情景：Skill 描述“读取 GitHub PR 并给出建议”，但当前会话没有 GitHub 工具。回答：代理可否靠 Skill 文字读取 PR？若工具后来可见，是否代表可不经确认合并？

**参考答案：** 不可。Skill 只能说明工作流，不能创造 GitHub 工具。工具可用也不自动代表所有动作都获授权；读取和合并是不同操作，是否允许取决于具体工具权限、用户授权、主机确认和项目规则。合并等重要操作应遵循既有审批流程。

**验收标准：** 书面回答明确分开 Skill 发现、工具存在、实际授权和具体动作批准；不把元数据或正文当成权限。

## 10. 知识延伸及跨领域应用

- **下一步：** [AM-02-07](AM-02-07-mcp-host-client-server.md) 学 MCP 主机/客户端/服务器；可在满足授权时把 Skill 工作流与只读 MCP 工具组合，但要把流程说明和数据访问层分别审查。
- **GitHub/IdeaLab：** 可为课程检查、PR 摘要设计只读流程 Skill；是否能读取仓库由 GitHub 集成工具和权限决定。写评论、推送、合并必须另有授权。
- **SAP ABAP：** 可将人工审查清单作为参考文件；没有 SAP 环境时只能交付静态检查建议，Python 模拟逻辑测试不能证明 ABAP 执行通过。
- **ComfyUI/本地模型：** 可以把提示词准备和生成文件检查步骤封装为流程；本 Skill 本身不能访问 RTX 4060、NAS 或文件系统，仍须主机工具和文件权限。

## 11. 官方参考资料、版本及核实日期

| 官方资料 | 版本/核实日 | 本课用途及适用边界 |
|---|---|---|
| [Agent Skills Specification](https://agentskills.io/specification) | 规范页面未标版本（`not-stated`）；2026-12-07 | `SKILL.md` 结构、必需元数据、字段格式与可选辅助文件；产品兼容不能由开放规范自动保证。 |
| [Skills | OpenAI API](https://developers.openai.com/api/docs/guides/tools-skills) | 页面未标版本（`not-stated`）；2026-12-07 | API/Agents sandbox 中的技能发现、目录配置和文件组织；不等于 ChatGPT Plus 或 Codex UI 的产品支持证明。 |
| [Skills | Plugins](https://developers.openai.com/plugins/concepts/skills) | 页面未标版本（`not-stated`）；2026-12-07 | Skill 工作流与 MCP 工具的关系；插件语境下的 Skill 文件和辅助资源。 |
| [Custom instructions with AGENTS.md](https://developers.openai.com/codex/guides/agents-md/) | 页面未标版本（`not-stated`）；2026-12-07 | Codex 项目指令概念与作用范围；其内容不授予工具权限。 |
| [Build skills](https://developers.openai.com/codex/skills) | 页面未标版本（`not-stated`）；2026-12-07 | Codex Skill 创建指引；页面路径重定向到 ChatGPT Learn，实际界面和兼容性需按 2027 学习时的目标产品版本重查。 |

**尚待核实：** 2027 年实际学习时，目标 ChatGPT Plus、Work、Codex 版本各自支持的 Skill 导入路径、扫描位置、文件附件和自动触发行为。未核实前只能把本地 `SKILL.md` 当可人工复用草案，不得宣称已在产品中自动发现。

### 实验与证据记录

- **检查项：** Skill 元数据、输入/输出和边界草案
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 未运行；待个人 Windows 和目标宿主版本记录
- **操作或命令：** 未执行
- **预期结果：** 形成符合本课验收项的本地 Skill 草案
- **实际结果：** 未运行
- **证据位置与限制：** 教材模板是设计示例，不是已创建或导入的 Skill；不证明产品自动发现或工具权限。
