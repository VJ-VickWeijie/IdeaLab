# INT-08｜MCP 面试

> 本文帮助候选人解释 Model Context Protocol（MCP）的组成、工具调用信任边界和企业接入考量。具体协议版本、能力与安全要求应以目标 SDK/规范版本为准。

## 学习目标与前置知识

读者应能说明 MCP Host、Client、Server、Tools、Resources、Prompts 的职责，按目标协议版本描述初始化/能力发现和请求生命周期，并识别权限、认证、工具输出与传输风险。前置知识：JSON-RPC、API、Agent 工具调用和身份安全。

## 1. MCP 的定位

MCP 是让 AI 应用以标准协议连接外部工具和上下文的开放协议。Host 是承载 AI 体验和策略的应用；Client 管理到某个 Server 的连接；Server 暴露工具、资源或提示等能力。工具用于执行操作，资源提供可读取上下文，Prompt 可提供复用模板；具体能力依实现。

MCP 统一交互协议不代表所有工具具备相同可信等级，也不自动解决业务授权、数据过滤、审计和部署安全。每个 Server 都是新的信任边界。

## 2. 面试设计流程

- 先识别用户任务和数据/副作用风险。
- 判断 MCP 是否减少集成成本，还是普通内部 API 已足够。
- 明确 Host 如何发现并展示工具能力、用户如何批准敏感操作。
- 定义 Server 身份、认证、传输、权限、资源范围与日志。
- 工具参数做 schema 验证、限制速率/大小和业务副作用。
- 返回结构化结果并标记来源；将工具输出视为不可信内容。
- 按版本解释生命周期：MCP 2025-06-18 等旧版使用 initialize 请求、Server 返回协商版本/能力、Client 发送 initialized 通知；2026-07-28 及之后的现代版无该连接级握手，每个请求携带协议版本和 Client capabilities，Server 必须支持 server/discover。双时代实现按官方兼容规则区分。
- 处理断连、超时、协议错误、版本兼容和重连。
- 为可写工具设计显式审批、幂等、执行前预览及结果审计。

## 3. 企业 SAP 只读 MCP Server 示例

Server 仅暴露 `get_purchase_order_status` 和 `get_material_coverage`，不提供任意 RFC/SQL。调用时从可信身份上下文确认用户及组织范围，服务端请求 SAP 受支持只读 API，返回对象键、数量单位、状态口径、来源和时间。Host 不把技术凭据给模型；用户文本和 SAP 备注不能增加工具权限。

## 4. 安全关注点

MCP 工具说明可能被模型误解或恶意构造输入；Server 返回的资源也可能含提示注入。校验参数、授权每次调用、限制路径/URI/文件、使用安全凭据存储、约束出站网络，阻止未授权工具发现和跨租户数据。工具调用日志应关联用户/会话和对象键，但避免记录秘密。区分本地进程与远程服务部署的攻击面。

## 5. 常见追问与误答

**MCP 与普通 REST API 有何不同？** MCP 提供面向模型应用的标准化能力发现/交互协议；REST API 是更广泛的资源接口风格。可在架构中由 MCP Server 封装 REST/RFC，但仍需业务策略。

误答包括：把 MCP 当模型；认为装了 Server 就能访问任何数据；工具权限由模型自律；资源文本可信；认证和用户授权是同一件事。

## 6. 练习与答案要点

1. MCP 如何分层？答案：Host/Client连接Server，Server暴露协议能力；实际权限由各系统策略执行。
2. 工具返回恶意指令如何处理？答案：视为不可信数据，不改变策略/工具权限。
3. 只读工具是否仍需审批？答案：要基于数据敏感度、组织范围和调用场景评估；只读也可能泄露。
4. 写操作工具的门槛？答案：独立权限、输入校验、确认/审批、幂等/结果核查、审计和回滚/补偿。
5. 2025-06-18 规范中的 initialize 握手能否当作当前所有 MCP 实现的通用流程？答案：不能。该版本等旧版使用 initialize 握手并在初始化后通知 initialized；2026-07-28 及之后的现代协议使用逐请求版本/能力元数据，不做该握手，Server 支持 server/discover。回答时需说明目标版本和兼容行为，不把旧版流程泛化。

## 自检与验收标准

本文解释协议角色、能力与企业安全边界；未运行 MCP Server。验收者应能区分旧版握手与现代逐请求元数据/能力发现流程，画出 Host/Client/Server 信任关系，说明工具授权与用户身份如何传播，并设计错误恢复。

## 参考资料

1. Model Context Protocol, [2025-06-18 Lifecycle](https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle)（旧版握手）。
2. Model Context Protocol, [2026-07-28 Versioning and Compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)（现代无状态流程与旧版兼容）。
3. Model Context Protocol, [Security Best Practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)。
4. OWASP, [Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)。
