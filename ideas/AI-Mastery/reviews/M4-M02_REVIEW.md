# M4 模块 02 独立质量审查报告

审查对象：AI 工具与操作技术（AM-02-01 至 AM-02-08）、模块入口 README，以及综合实践项目 AM-P02 全部文件。  
审查日期：2026-12-07。  
审查身份：独立质量审查员；审查者在独立子代理上下文中接手，未参与本批课程或项目写作。与协调者就发现项的沟通只用于修复后复验，不构成作者自审或角色模拟。

## 结论

**审查通过，建议模块 02 进入后续阶段；当前没有未关闭的 S1/S2 阻断项。** 八篇教材均有完整的 11 节正文，目录目标、先修、能力标签和练习证据对齐，内容不是目录占位或提示词集合。AM-P02 提供了任务规格允许的本地 HTTP mock 方案；MCP 工具契约是独立的静态示例，没有冒充已实现的 MCP server。安全边界、来源元数据、证据状态和相对链接均已复核。

审查时八课 `content_status` 均为 `draft`、`evidence_status` 均为 `not-run`。本报告不改变课程 front matter；没有接受记录，`accepted` 数为 0。课程和项目中的命令、答案、预期 HTTP 状态和 MCP 交互均是教材设计，不是运行结果。项目日志中 MCP schema 检查仍为 `needs-platform-validation`，其余执行证据维持原记录。

| 严重度 | 未关闭 | 已关闭 | 说明 |
|---|---:|---:|---|
| S1 | 0 | 0 | 未发现重大安全或正确性阻断 |
| S2 | 0 | 1 | AM-02-08 代码缩进错误已修复并复验 |
| S3 | 0 | 3 | MCP handler 类型校验、uv Python 下限、包源网络边界问题均已修复并复验 |
| S4 | 0 | 0 | 未发现需另行记录的轻微缺陷 |

## 范围与方法

- 逐篇核对 `curriculum/02-tools-operations/` 的八篇教材和 `README.md`，对照 M2 `LESSON_STANDARD.md`、`COURSE_CATALOG.md`、`projects/PROJECTS_AND_EVIDENCE.md`、M3 批次计划/验收及其工作包要求。
- 检查每课目标与先修、能力标签、练习产物，11 个必需章节、公司阅读与回家实践分离、原理/技术比较/实操步骤/错误处理/练习答案/知识迁移、官方来源标题/版本/核实日期、状态声明及安全边界。
- 检查 AM-P02 的 README、合成 fixture、Python mock、Skill、MCP tool-contract、权限矩阵和 run-log；核对功能范围、样例输入与代码路径、错误响应、server-side 只读约束、证据状态和 M3 项目验收条款。
- 解析模块及项目 Markdown 相对链接；逐项对照课程 ID 和目录信息。
- 浏览官方 OpenAI、Microsoft PowerShell、IETF RFC、JSON Schema、MCP、MCP Python SDK、PyPI 和 Astral uv 文档，核对与结论相关的事实。文档没有公开修订号时保留 `not-stated`，不把核实日当作来源版本。
- 对 MCP 重点核对协议版本 `2026-07-28`、`tools/list`/`tools/call` 和 annotations 的安全边界。annotations 是提示元数据，不能代替服务端权限校验；项目用独立 HTTP mock 的 allowlist/方法拒绝实现只读，符合 P02“本地模拟端点或 MCP 工具”的二选一交付要求。
- 只进行静态内容、代码阅读和来源核实；没有运行 Python mock、MCP Inspector、CLI、API、Skill 或服务，没有安装/解析依赖，也没有调用任何账户或企业系统。

## 缺陷与复验记录

### S2 — 已关闭：AM-02-08 代码样例缩进错误

- **位置：** `curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md`，第 5 节 `lookup_demo_case` 示例。
- **初审证据：** handler 内类型判断、`raise` 和标准化语句缩进层级不一致；按原样复制会造成 Python `IndentationError`，使核心实操示例无法启动。
- **修复：** 协调者统一了函数体内缩进，并增加 `isinstance(case_id, str)` 检查。
- **复验：** 当前文本缩进层级正确；handler 对非字符串、空值、超长值和未知 ID 有明确分支。只做静态复核，没有解析或运行代码，故不代表执行成功。

### S3 — 已关闭：MCP handler 未显式校验参数类型

- **位置：** `curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md`，`lookup_demo_case`。
- **初审证据：** 初稿直接对 `case_id` 调用 `.strip()`；若调用值不是字符串，会触发未显式处理的 `AttributeError`，与课程要求的有界参数错误不一致。
- **修复与复验：** 协调者在 `.strip()` 前加入 `isinstance(case_id, str)` 并抛出有界 `ValueError`。官方 SDK Tools 文档说明 schema/type 标注会在 handler 前验证，但显式 handler 检查仍提供防御边界；该修复关闭缺陷。未运行 SDK，未验证特定 host 的错误呈现。

### S3 — 已关闭：uv bare 初始化的 Python 默认下限与课程基线不一致

- **位置：** AM-02-08 第 7 节环境和步骤、第 11 节来源。
- **初审证据：** 该日 uv 官方“Creating a minimal project”页面显示 `uv init --bare` 示例默认生成 `requires-python = ">=3.12"`；仅写 Python 3.11+ 基线会让 3.11 实践者遇到项目约束不一致。
- **修复与复验：** 改为 `uv init --bare --python 3.11`，要求检查 `pyproject.toml` 的 `requires-python >=3.11`，并增加 uv 官方初始化文档来源。来源页说明 bare 模式和默认值；命令参数由官方 CLI 文档支持。没有执行该命令，故不宣称实际生成结果已运行验证。

### S3 — 已关闭：MCP 实操所需包源网络访问未纳入安全边界

- **位置：** AM-02-08 第 7 节环境权限与依赖安装/Inspector 步骤。
- **初审证据：** `uv add` 需要解析/同步 PyPI 依赖，SDK 的 `mcp dev` 需要 PATH 中的 `npx` 并启动 Node.js MCP Inspector；原权限文字对“无公网访问”的表述与包源下载步骤有歧义。
- **修复与复验：** 课程明确仅在个人环境允许时为依赖准备访问 PyPI、Inspector 访问 npm registry；公司网络禁止包源时停止并记录 `blocked`，不得绕过策略；服务运行本身不发起出站请求。SDK 官方 Running your server 页面明示 `mcp dev` 需要 npx。现有边界与步骤一致，缺陷关闭。

曾提出“项目必须交付真实 MCP server”的候选问题，后按 M3 原始规格复核并撤回：P02 的交付明确是“本地模拟端点或 MCP 工具”，当前完整本地 HTTP mock 满足端点选项；MCP 契约同时明确只是独立样例，不宣称服务已实现或已连接。

## 逐课审查结果

| 课程 | 结果 | 核查摘要 |
|---|---|---|
| AM-02-01 AI 工具调用与函数接口 | 通过 | 11 节完整，先修 AM-01-02、AM-03-04、AM-07-01 与目录一致。说明模型提出调用与应用执行的边界、参数/结果回传和副作用；练习以只读合成流程识别执行主体，并给参考答案和验收条件。官方 Function calling 与 tools 来源主题匹配。 |
| AM-02-02 Windows CLI 与终端操作 | 通过 | 11 节完整，先修 AM-07-01 一致。解释 shell、工作目录、参数、标准输入输出和退出码；采用 PowerShell 安全盘点与临时目录操作，说明路径、删除/写入边界、失败处理与证据要求。引用 Microsoft Learn 的 cmdlet/automatic variables 页面，版本标注清楚。 |
| AM-02-03 HTTP、REST 与 API 生命周期 | 通过 | 11 节完整，先修 AM-02-02、AM-07-01 一致。分解请求、响应、状态码、超时/重试和速率限制；练习限定本地模拟，不要求访问企业端点。RFC 9110 与 OpenAI API 官方限流/overview 文档分别支持协议概念和平台事实。 |
| AM-02-04 JSON、Schema 与认证 | 通过 | 11 节完整，先修 AM-02-03、AM-07-03 一致。区分 JSON 语法、Schema 验证、结构化模型输出和 Bearer 凭据；样例使用假令牌/模拟接口，涵盖输入错误和密钥脱敏。RFC 8259、JSON Schema 2020-12、OpenAI structured outputs/API keys 与 RFC 6750 来源支持对应主题。 |
| AM-02-05 Skills 规范、发现与执行边界 | 通过 | 11 节完整，先修 AM-02-02、AM-07-01、AM-07-04 一致。清楚区分指令文件、平台发现和执行权限；不从 ChatGPT Plus 推定账户资格，提供当前产品不可用时的人工模板回退。官方帮助/开发者页面与动态资格限制配套记录。 |
| AM-02-06 构建可复用 Skill | 通过 | 11 节完整，先修 AM-02-05、AM-03-03 一致。以可执行的 Skill 文件结构、输入/输出、失败响应、停止条件和风险边界指导构建；提供审查练习和验收产物。Agent Skills 规范、OpenAI Skills 与 Codex 官方页面被用于分别说明格式和产品实现边界。 |
| AM-02-07 MCP 主机、客户端与服务器 | 通过 | 11 节完整，先修 AM-02-01、AM-02-03、AM-02-04、AM-07-01 一致。把 host/client/server、发现、调用、transport 和授权区分清楚；明确产品支持需按版本验证。基于 MCP `2026-07-28` 一手协议页面解释角色与版本，正确说明 annotations 不授予服务端权限。 |
| AM-02-08 最小 MCP 工具实验 | 通过；已关闭 S2/S3 | 11 节完整，先修 AM-02-07、AM-07-02、AM-07-03 一致。含完整 Python SDK 示例、隔离环境、Inspector 发现、正常/异常调用、关闭和清理路径；区分设计、静态审查和真实连接证据。修复后 handler 有显式类型/长度/白名单检查；安全段标出包源网络边界。任何 MCP Host 兼容性仍标为待平台验证，服务未运行。 |

## 项目、导航与安全检查

- 模块 README 列出八篇课程及 AM-P02；所有审查范围内课程、项目 Markdown 相对链接均可解析，未发现断链。
- AM-P02 README 给出目标、关联课程、数据合成声明、工具职责图、Windows/Python 环境、权限网络边界、操作设计、验收、清理和证据说明，满足项目统一交付格式。
- fixture 仅含 `SYN-ITEM-001/002` 两条虚构记录。HTTP mock 的代码静态限定 `127.0.0.1:8765`，从固定 fixture 加载，不接收任意路径；仅 GET 查 allowlist ID，假令牌用常量时间比较，POST/PUT/PATCH/DELETE 映射为 405，未知 ID 为 404，格式错误路径为 400。日志没有输出 Authorization header/token。所有这些是代码阅读结论，尚无运行证据。
- `skill/SKILL.md` 明确 Skill 本身不授予权限、不替代工具，也拒绝 shell、网络、外部 URL、企业数据及写操作。`permission-matrix.md` 覆盖学习者、AI/Skill、CLI、HTTP mock、MCP client/server 和企业系统边界。
- `mcp/tool-contract.json` 是一个 `tools/list` 中单独 tool object 示例，包含必需字符串 ID schema 和 annotation；项目说明它不是完整 JSON-RPC 帧、不是运行服务。annotations 只作行为提示，不能替代服务器端 allowlist 和权限强制；项目的 HTTP mock 已实现服务端拒绝，但 MCP 示例本身只满足静态契约学习用途。
- M3 规格将本地模拟端点与 MCP 工具列为二选一交付。HTTP mock 方案覆盖本地读、越权方法拒绝和异常状态，不存在因未提供 MCP server 而不满足范围的缺项。
- run-log 中 HTTP、Skill 和 host 连接证据保持 `not-run`；MCP schema 与协议版本 `2026-07-28` 对照仍注明未经真实 host/schema validator 验证，状态为 `needs-platform-validation`。没有把设计预期、静态代码审阅或协议示例伪装成实验通过。

## 未运行事项与状态建议

1. 八课全部个人实操未运行。没有运行 CLI/API/MCP/Skill、HTTP mock、Python 示例或 MCP Inspector；没有安装依赖或访问任何 Host。课程 `evidence_status: not-run` 保持准确。
2. P02 项目没有启动 HTTP 服务或 MCP server，也未调用工具；未核验 401/400/404/405/200 的实际状态码。项目日志中的证据状态保持原样；MCP host/schema 验证还需实际环境证据。
3. 官方资料于 2026-12-07 核实。动态产品资格、Windows 环境、Python/SDK/uv/Node/Inspector 具体版本和 Host 兼容性需在 2027 实践前再查；版本未声明的产品文档保留 `not-stated`。
4. 当前独立内容审查可支持建议课程后续改为 `reviewed`，但不授予 `accepted`，也不改变任何实验状态。由项目协调者按项目授权规范更新内容状态；本报告没有改动课程 front matter 或项目文件。
