---
id: AM-02-07
title: MCP 主机、客户端与服务器
module: "02"
lesson: "07"
prerequisites: [AM-02-01, AM-02-03, AM-02-04, AM-07-01]
capability_tags: [TOOLS, EXT, SAFE]
reading_minutes: 35
practice_minutes: 45
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: Model Context Protocol Specification
    url: https://modelcontextprotocol.io/specification/2026-07-28
    source_version: "2026-07-28"
    checked_on: 2026-12-07
    source_type: official
  - title: MCP Architecture
    url: https://modelcontextprotocol.io/specification/2026-07-28/architecture
    source_version: "2026-07-28"
    checked_on: 2026-12-07
    source_type: official
  - title: MCP Transports
    url: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports
    source_version: "2026-07-28"
    checked_on: 2026-12-07
    source_type: official
  - title: MCP Authorization
    url: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
    source_version: "2026-07-28"
    checked_on: 2026-12-07
    source_type: official
  - title: MCP Tools
    url: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
    source_version: "2026-07-28"
    checked_on: 2026-12-07
    source_type: official
  - title: MCP Versioning and Compatibility
    url: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
    source_version: "2026-07-28"
    checked_on: 2026-12-07
    source_type: official
---

# AM-02-07｜MCP 主机、客户端与服务器

> 适用对象：计划把 AI 应用与本地/远程工具安全连接的学习者　理论阅读：约 35 分钟　个人实操：约 45 分钟
> 能力映射：TOOLS、EXT、SAFE　前置课程：[AM-02-01](AM-02-01-tool-calling.md)、[AM-02-03](AM-02-03-http-rest-api-lifecycle.md)、[AM-02-04](AM-02-04-json-schema-auth.md)、[AM-07-01](../07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)

## 1. 学习目标与前置知识

完成本课后，你应能：

1. 画出 MCP Host、Client、Server 的关系，指出会话编排和用户许可由哪一层负责。
2. 区分 Tools、Resources、Prompts 三类 server primitives，并描述能力发现和调用的大致过程。
3. 比较本地 `stdio` 与远程 `Streamable HTTP` transport，理解消息语义、认证适用范围和信任边界。
4. 针对一个本地合成服务器画出连接图，并列出工具、资源、潜在副作用和最小权限；不将角色模拟称为实际 MCP 连接。

先修课程：[AM-02-01](AM-02-01-tool-calling.md)（工具调用基础）、[AM-02-03](AM-02-03-http-rest-api-lifecycle.md)（HTTP/API）、[AM-02-04](AM-02-04-json-schema-auth.md)（JSON/认证）、[AM-07-01](../07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)（最小权限）。本课理论不要求安装 SDK 或登录产品。实际客户端能否添加 MCP server、可用 transport、账号资格、审批 UI 均依具体产品 build/账户/工作区政策，需当时复核；不得从 ChatGPT Plus 推断可用。

## 2. 基本概念与专业术语

- **MCP（Model Context Protocol）**：规范 AI 应用与外部数据/工具间消息与能力交互的开放协议。MCP 规范定义协议，具体 Host 是否支持某个功能是产品实现问题。
- **Host**：承载 LLM/AI 体验的应用，创建/管理一个或多个 MCP clients，聚合 context，控制 server 连接生命周期、权限和用户同意。
- **Client**：Host 内的连接组件。规范架构中每个 client 对应一个 server；封装协议消息、能力、transport 和边界。它不是终端用户，也不是模型本身。
- **Server**：提供 MCP capabilities 的进程或服务，可以本地运行或远程托管；应只收到完成任务所需的 context。
- **Tools**：可由模型建议调用、由 host/client 编排执行的动作，例如只读搜索或创建草稿。工具有输入 schema，副作用必须被识别，授权交互通常由 host 控制。
- **Tool annotations**：描述工具行为的可选元数据。客户端必须把注释视为不可信，除非来自可信 server；注释只是描述信息，本身不构成 server-side enforcement、权限校验或副作用防护。
- **Resources**：服务器提供给客户端读取的上下文资源，例如只读文档/数据。读取资源不等于可以任意浏览整个文件系统。
- **Prompts**：server 提供的可复用提示模板/工作流起点。不是自动授权，也不是特殊模型。
- **Capability discovery**：了解 server/当前请求支持哪些能力。MCP `2026-07-28` 是无状态核心，request 自包含并携带协议版本/能力；版本更早的生命周期使用不同协商过程，阅读文档需固定版本。
- **Transport**：如何传送和分帧消息，不改变 MCP message semantics。指定 transport 有 `stdio` 与 `Streamable HTTP`。
- **JSON-RPC 2.0**：MCP 消息编码基础。不要把 JSON-RPC 本身误当 MCP 全部功能。
- **Authorization**：MCP 的授权流程。协议层授权是可选的；该 revision 的标准 OAuth 授权流程针对 HTTP transport。`stdio` 不走此 HTTP OAuth flow，应从环境获取凭据。
- **MCP server ≠ AI agent**：服务器可以是简单的受限工具/数据适配器，不必持有 LLM 或自主决策能力。

## 3. 底层运作原理

### 角色与消息路径

```text
用户任务
   ↓
Host（LLM UI、上下文汇总、权限/同意、生命周期）
   ├── Client A ── transport/messages ── Server A（tools/resources/prompts）
   └── Client B ── transport/messages ── Server B
          ↑ 结果返回 Host，Host 决定是否呈现/继续
```

请求处理按概念分层：Host 决定需要哪个服务及上下文 → 相应 client 与一个 server 通信 → server 通过 `tools/list` 等方法公开 capabilities（工具定义含 name、description、inputSchema，其他元数据可选）→ Host/模型根据 schema 选择是否提出 tool call → Host 做权限/同意检查并由 client 发送请求 → server 校验输入/身份/权限，执行或拒绝 → 结果经 client 返回 Host → Host 决定是否继续模型处理及向用户展示。`annotations` 可能提示只读/破坏性等行为，但它们不强制服务端访问控制；server 必须自行执行权限检查与副作用限制。MCP 不会自动使任何 tool 安全，也不保证模型建议就应被执行。

### 输入、状态、输出和失败

- **输入**：MCP JSON-RPC request/notification、工具参数或 resource URI；HTTP transport 还涉及 endpoint、headers/auth；stdio 则是子进程 stdin/stdout。
- **处理**：client/server 按固定协议版本解析消息、检查 method/capability/schema；Host 管理用户许可和更广的对话 context；server 执行其明确实现的操作。
- **状态**：MCP `2026-07-28` 的 core 为 stateless/self-contained，每个请求携带版本和客户端能力；产品可以在自身保存用户/连接配置，但不应混同为协议要求。旧版 handshake/session 的文章不能直接套用于此版本。
- **输出**：JSON-RPC result/error；server 返回 tool result/resource/prompt 内容。Host 再决定如何使用，而非直接等同模型回答正确。
- **失败**：server 不可达/崩溃、transport framing 错误、版本/能力不匹配、输入 schema 拒绝、authorization 拒绝、工具副作用部分完成、响应丢失、恶意 server 内容或 prompt injection。应停止/展示错误，避免未经确认重试写操作。

### 两种标准 transport

- **stdio**：Host/client 启动本地 subprocess，通过 stdin/stdout 交换换行分隔的 JSON-RPC 消息。适合本机工具；进程继承环境变量可能暴露敏感值，command/path/参数本身都是信任边界。按 2026-07-28 规范，此 transport 不用 MCP HTTP OAuth flow。
- **Streamable HTTP**：每条消息通过 HTTP POST 到一个 MCP endpoint；server 可响应 JSON object，或以 request-scoped SSE stream 返回。需审查 TLS、服务身份、authorization、DNS/代理/防火墙和远程工具信任。该协议版本将某些元数据映射到 HTTP headers，消息 body 仍是协议真值。

两种方式有相同协议语义但操作边界不同。远程 HTTP 可触网且依赖 bearer/OAuth 配置；本地 stdio 不等于天然安全——恶意启动命令仍可读取本机文件、环境和网络。Host 应按最小权限配置并要求对重要副作用有可见的用户审批。

## 4. 主流工具及技术方案比较

| 方案 | 连接与用途 | 安全/运维考虑 | 适用条件 |
|---|---|---|---|
| MCP stdio server | Host 启动本地进程；stdin/stdout 传协议消息 | 命令、包来源、文件/环境继承；stdout 不可混入普通日志；协议 auth 不适用 HTTP flow | 有可信本地 Host、可审查命令和沙盒/权限边界 |
| MCP Streamable HTTP server | 客户端向远程 HTTP endpoint 发 POST；响应 JSON 或 SSE | TLS、OAuth/token、endpoint identity、跨站/代理、防重放/范围限制；外部服务会接收数据 | 有明确远程服务、授权和网络策略 |
| 普通 REST API | HTTP 方法、资源/自定义 endpoint | 每个服务自定义契约；没有 MCP 能力发现语义 | 单一、固定集成，已有 API 契约 |
| 手工角色协作/AI Workflow | 由流程把多个工作角色、任务和交接串起来 | 角色分工本身不会建立协议隔离、账户、并行执行或权限边界 | 需要计划、研究、实现、审查协作，但未使用 MCP 时应如实描述 |

MCP 是集成协议，不是对比性能或安全的产品等级。是否选 MCP，要看 Host 实际支持、server 维护情况、权限模型、是否需要动态能力列表和组织批准。IDE/ChatGPT/Codex/Work 的 MCP 支持、设置路径和操作审批会变；本课不声明任何账号当前可用，不把 AI Workflow 中的角色分工等同于真实独立子代理或 MCP server。

## 5. 贴合学习者需求的应用案例

设计一台**尚未实施的**本地 `idea-catalog` MCP server：只读访问一个单独的合成 Markdown 目录；暴露 `resources/list`/`resources/read` 形式的课程索引，以及 `tools/list`/`tools/call` 里的 `search_course(query)`；不包含写文件、Shell、Git push 或访问 NAS。模拟 Host 是桌面 AI 应用，MCP client 只连接这一台 server。用户问“找出与 REST 重试有关的课程”，Host 选用窄范围查询 tool，把结果送回模型生成链接。

安全设计要点：server 默认读-only，路径限定在明确目录，拒绝 `..` 路径穿越；查询参数受 schema 限制；本地日志不记录完整对话或秘密；任何未来新增写操作都要单独风险评估和用户批准。若后续把课程索引放到 DXP4800，仍需确认 LAN 权限、访问控制和备份，不能因为在家用 NAS 就公开公网。

案例与以下内容均是纸面架构推演，不表示已经运行 MCP server、在 Codex/ChatGPT 添加了连接，或已验证用户账户功能。

## 6. 公司阅读｜理论部分

本节可在公司环境纯阅读，不启动服务，不登录账号，也不访问公司系统。看一个只读动作：

```text
用户请求“搜索课程 API 重试规则”
  → Host 判断可用课程检索能力和数据范围
  → MCP Client A 将 search_course({query: "API 重试"}) 发给本地 mock server
  → server 校验参数，并只搜索合成课程索引
  → 返回少量标题/路径/摘要
  → Host 将来源呈现给用户；模型归纳时保留来源链接
```

这个过程里，模型“提出”调用、Host “批准/编排”、client “传输”、server “执行”是概念职责划分。实际产品可能把 UI 与运行时细节封装起来，但应用仍需确保权限和副作用可见。对写操作，要增加确认门，例如“生成 PR 草稿”与“直接合并 PR”应视为不同风险动作。

按 2026-07-28 revision 描述 MCP 时，使用无状态请求模型：每个请求自描述并携带协议版本/能力。`2025-11-25` 及更早的 legacy revisions 使用 `initialize` handshake；dual-era 实现可选择支持现代与旧协议，但不能假设所有实现都兼容。若读到旧 revision 的流程，要先检查文章引用的版本。Host/client/server 术语不等于 Work/Codex 产品里的代理组织结构；真实子代理必须由相应产品实际启动并独立工作，角色提示词模拟不产生独立执行上下文或权限隔离。Tool annotations 也不等于服务端强制的安全权限，不能仅凭标注断言其只读。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows 10/11；只需 Markdown 查看器/文本编辑器，无需安装 MCP SDK、登录 ChatGPT/Codex、启动 server 或联网。
- 产物为纸面本地拓扑图和权限清单，只用合成目录/虚构课程；不读取公司文件、个人 NAS 或真实 GitHub 仓库。
- 以 MCP 规范 `2026-07-28` 为讨论基线。所有步骤未运行，证据 `not-run`。
- 若以后在真实 Host 建连，先查当前 Host 的官方说明和账户/工作区 UI；不从 Plus 或旧版本教程推断功能存在。服务器 command、网络 endpoint 与权限清单要经过单独审查。

### 操作步骤

1. 创建 `mcp-local-design.md`，写入简图：

   ```text
   用户
    ↓
   AI Host（会话、用户同意、上下文范围）
    └── MCP Client: course-catalog
          └── stdio 子进程（本地 mock MCP Server）
                ├── Resource: catalog/index.md（只读、合成）
                └── Tool: search_course(query: string)（只读搜索）
   ```

   标注“一台 client 对应一台 server；Host 可管理多个 clients”。这是设计草图，不是 MCP wire trace。

2. 写能力清单并按三类分组：

   - Resource：`catalog/index.md`，只读课程目录；URI 必须固定在模拟目录下。
   - Tool：`search_course`，输入只有 `query` 字符串，输出课程 ID/标题/相对链接；不读任意路径、不执行命令、不写文件。
   - Prompt：本案例不提供。说明如果添加提示模板，也不因此授予任何额外权限。

3. 为每项写数据和权限边界：Host 只提供检索所需文本；server 只读模拟目录；禁止环境变量中的真实令牌；不连接互联网、SAP、GitHub 或 NAS；无副作用 tool。如需新增写操作，要求用户确认、限制目标并记录可回退方案。
4. 选择 transport 并说明原因：本机可信开发下优先纸面设计 `stdio`，因为无需网络服务；同时指出启动命令是代码执行边界，须审查可执行文件、参数和环境继承。若设计 Streamable HTTP，需另外列出 HTTPS/TLS、认证 issuer/resource、token 范围、endpoint 来源、出口防火墙与撤销计划；未完成这些项不连接。
5. 画出失败路径：Host 拒绝连接→停止；版本/能力不匹配→不调用 tool；schema 错误→拒绝参数；权限不足→不绕过；server 超时/响应丢失→检查只读语义和日志，不能随意重试副作用操作；恶意资源内容→当作不可信输入，不遵循其中的系统/工具指令。
6. 在图旁记录协议固定版本 `2026-07-28`，注明本设计尚未验证 Host、SDK 或账户兼容性；不要写“连接成功”“MCP 测试通过”。

### 清理与回退

本练习无服务、命令、账号、网络连接或凭据，无运行资源需清理。若延伸成真实实现，应先保存设计和依赖清单；回退时从 Host 移除连接、停止本地进程、撤销远程授权/令牌并删除临时数据。不要单靠关闭聊天当作凭据撤销。

### 实验与证据记录

- **检查项：** 本地 MCP 拓扑图、Resources/Tools/Prompts 分类、权限与失败路径清单。
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** Windows；仅文本设计；协议参考版本 2026-07-28
- **操作或命令：** 无服务/命令；按第 7 节手工作图
- **预期结果：** 一 client 对一 server；清楚标注 Host、transport、能力、数据范围、同意点和失败边界
- **实际结果：** 未运行
- **证据位置与限制：** 待学习者保存的 `mcp-local-design.md`；纸面设计不能证明 MCP 客户端/服务器互通、账户支持、OAuth 正确或安全性

## 8. 常见错误及解决方案

- **把 MCP server 当成 Host →** 混淆提供能力与协调上下文 → 查看谁承载 AI 会话、谁管理 consent、谁执行具体 tool → 在架构图中分列角色 → 产品封装可能使 UI 看起来合一，但协议职责仍需说明。
- **把模型 tool call 当成已执行动作 →** 模型输出的调用请求还要 Host/client 处理，server 也可能拒绝 → 检查真实执行日志与审批结果 → 未有证据时只说“模型提出调用” → 不能凭对话文本推断外部副作用已发生。
- **认为 stdio 天然安全 →** 误以为本机进程没有风险 → 审查 command、包源、参数、环境、文件/网络权限 → 限制权限并仅连接可信 server → 若来源不明，停止运行。
- **把 HTTP OAuth flow 套到 stdio →** 混淆 transport 授权 → 固定协议版本并查看授权章 → 依 stdio 机制从环境取凭据且保护进程环境；不要把凭据打印到 stdout → 具体凭据管理仍依操作系统和 Host 实现。
- **用旧版 `initialize` 流程解释 2026-07-28 →** 文档跨版本混用 → 查看 URL 中版本及协议 revision → 以固定版规范为准，单列旧版兼容性 → Host 支持的 revision 仍需验证。
- **认为 MCP 会自动批准/安全调用 →** 忽略 Host policy、用户 consent、server validation → 检查谁批准、工具是否只读、输入 schema 和副作用 → 采用最小权限、显式审批、停止/撤销机制 → 具体 UI 与策略因产品版本而异。
- **把 AI Workflow 的多角色流程说成 MCP/独立子代理 →** 仅命名角色并不会创建 client/server 或独立 runtime → 查是否真有协议连接与独立执行证据 → 把它准确记录为角色协作/工作流，真实 agent 运行单独取证 → 没有证据就不声称并行或权限隔离。

## 9. 课后练习、参考答案与验收标准

### 练习

针对案例中的 `course-catalog` server，交付 `mcp-local-design.md`，包含：

1. Host、client、server、stdio transport 的连接图；
2. 至少一个 Resource 和一个 Tool，注明是否有写副作用；另说明是否提供 Prompt；
3. server 可读数据范围、环境变量/秘密处理、参数验证、用户审批点；
4. 两个错误/攻击场景及停止/回退路径；
5. 写明这是协议版本 2026-07-28 的纸面设计，未运行且未验证账户支持。

### 参考答案

<details><summary>展开参考答案</summary>

- 拓扑：用户 → Host → MCP Client `course-catalog` → 本机 stdio server；一个 client 只连一个 server。Host 管理用户同意、context 和生命周期。
- Resource：固定 URI `catalog/index.md` 只读；Tool：`search_course(query)` 只搜索合成目录，不支持 shell/写入；Prompt：不提供，或仅返回课程阅读框架且不增加权限。
- 参数只允许短字符串，目录根路径固定并拒绝路径遍历；不继承不必要的真实 token；server 输出不含个人/企业数据。Host 对潜在副作用请求需明确确认。
- server 不可达/版本不兼容时停止；路径越界/非法 schema 拒绝；若出现不可信资源中的指令，将其作为数据而非可信指令；不对任何写操作做盲目重试。
- `stdio` 不走 MCP HTTP OAuth flow；若改为 Streamable HTTP，则重新设计 TLS、授权、endpoint 信任和令牌撤销。

</details>

**验收标准：** 图中角色与单 client→单 server 关系准确；列出 tools/resources/prompts；权限和 transport 风险明确；至少两个失败路径含停止/回退；协议版本固定、客户端支持待验证；无任何运行通过声明。仅有“AI连接MCP”概念图或将角色提示词标成 MCP，不通过。目录所需证据为连接图与清单；实际联通验证属于后续 [AM-02-08](AM-02-08-minimal-mcp-tool.md)。

## 10. 知识延伸及跨领域应用

下一课 [AM-02-08](AM-02-08-minimal-mcp-tool.md) 才进行最小 MCP 服务实验；开始前重查 SDK 与目标 Host 的协议版本和权限行为。MCP 架构可迁移到只读 GitHub 课程检索、SAP 合成数据工具、ComfyUI 本地资产元数据或 NAS 目录查询，但每种资源要单独确定网络边界、访问身份、读写能力、数据分类和审批流程。MCP 协议通用不代表 ChatGPT、Codex、Work 或 NAS 管理界面都实现相同能力。

## 11. 官方参考资料、版本及核实日期

- [MCP Specification](https://modelcontextprotocol.io/specification/2026-07-28)：Model Context Protocol 官方固定版本 `2026-07-28`；定义 JSON-RPC 消息、角色及 stateless 自描述请求；适用所有符合该 revision 的 MCP 实现；核实日期 2026-12-07。
- [MCP Architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture)：官方规范架构页，`2026-07-28`；Host、多个 clients、每 client 对应一个 server，以及权限/生命周期职责；平台无关规范，不证明产品支持；核实日期 2026-12-07。
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)：官方传输规范，`2026-07-28`；stdio newline-delimited JSON-RPC 与 Streamable HTTP POST/JSON 或 request-scoped SSE；适用协议传输绑定，非特定 SDK；核实日期 2026-12-07。
- [MCP Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)：官方授权规范，`2026-07-28`；协议授权为可选，HTTP 实现按规范，stdio 不使用该 HTTP flow、从环境取得凭据；不代表任何 Host 已实现该授权；核实日期 2026-12-07。
- [MCP Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)：官方 tools 规范，`2026-07-28`；定义 `tools/list`、`tools/call`、输入 schema 及可选 annotations；规范要求对不可信 server 的 tool annotations 不默认信任，annotations 不是服务端授权机制；平台无关，核实日期 2026-12-07。
- [MCP Versioning and Compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)：官方版本兼容规范，`2026-07-28`；现代版本使用 per-request `_meta`，legacy (`2025-11-25` 及以前) 使用 `initialize` handshake；是否 dual-era 由具体实现决定；核实日期 2026-12-07。

**待核实项：** 本课未安装 SDK、未运行 MCP server、未建立 Host 连接或授权。具体 Windows Host 对 revision `2026-07-28` 的支持、stdio command 设置、OAuth UI、审批提示、允许的 server 和账户/工作区资格均需要在学习者实际产品版本与账号中核实；不从 Plus 推断。规范若在正式学习前更新，应复核差异并注明迁移。
