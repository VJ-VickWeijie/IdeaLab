# AGT-11｜身份认证与信任边界

> 前置：MCP架构、工具服务、OAuth/API基础和最小权限。目标：沿 Host、Client、Server、模型和后端系统梳理身份与授权边界，避免把协议连接或模型输出误当可信身份。本文不配置真实身份服务。

## 认证与授权的区别

认证（Authentication）回答“调用者是谁”；授权（Authorization）回答“该调用者在此资源、此动作和此上下文中能做什么”。MCP 建立协议交互和能力协商，不会仅凭连接成功自动授予业务权限。

系统通常有多个身份：最终用户、Host 应用、MCP Client、MCP Server 服务主体、下游 API 服务账号及工具中的资源主体。应记录每个身份的来源和代表关系，明确是否使用用户委托凭证或服务凭证。一个 Host 拥有连接权限，不意味着每个用户都拥有所有 Server 数据访问权。

## 信任链与请求路径

请求路径可以抽象为：用户 → Host → MCP Client/Transport → Server → 下游业务 API/数据源。每一跳须明确：

- 身份由谁认证、凭据发给谁、audience/resource 是什么。
- token scope 或权限粒度、有效期、刷新、撤销和委托含义。
- 用户/租户上下文如何可信传递，是否允许 Server impersonation。
- 授权在哪一层执行、是否逐资源/逐动作验证。
- 审计如何关联用户原始请求与最终业务副作用。

MCP Server 不应相信模型传来的 user_id、email、role、tenant_id、工厂代码或“已审批”字段。身份必须来自认证上下文或可信身份服务，业务授权在 Server/后端执行。协议版本支持的 auth discovery/authorization 要按其规范使用，不能自行发明不兼容 bearer token 流程。

## OAuth与令牌使用要点

远程 MCP Server 的授权常需与 OAuth 生态配合。授权服务器、客户端注册、动态发现、资源标识、scope、audience 和 redirect URI 必须按采用的 MCP 规范及 OAuth 安全最佳实践实现。

- 按令牌格式与授权服务器约定验证：JWT 校验签名及必要声明；不透明令牌使用受支持的 introspection 或等效验证机制。无论格式如何，都核对适用的 issuer、audience/resource、有效期、scope 和必要的 client binding。
- 使用 TLS；将 access/refresh tokens 存于受控密钥管理，不传入模型上下文、URL、Prompt 或普通日志。
- 依据 least privilege 发放短期、最窄 scope 的 token；不同 Server/资源使用合适分隔。
- 防止 redirect URI 混淆、开放重定向、CSRF、重放、token substitution 和混淆代理。
- token 过期、撤销或授权服务器故障时安全失败；不因刷新失败转用宽权限 service token。
- 审查 Host 与 Server 两侧 OAuth 客户端类型与安全要求，避免把机密客户端密钥嵌入公开客户端。

OAuth 只提供授权框架的一部分。Token scope 不能自动表达所有业务行级/对象级权限；Server 仍需检验具体资源状态和业务规则。

## 代理与混淆代理风险

MCP Host 可能代表用户向多个 Server 发起请求。若把某 Server 的 token 转发到另一个 Server，可能发生 confused deputy（混淆代理）：具备权限的代理被诱导对攻击者指定资源执行动作。Token 应绑定正确资源服务器/受众，不作跨服务转发；Server 不应接受为其他受众签发的凭证。

客户端也需避免把外部提供的 authorization server URL 当可信配置直接访问，以防 SSRF；按规范验证 metadata 来源和地址范围，限制重定向、DNS/IP 私网目标和代理行为。Host 对用户批准的 Server 及其权限范围提供可见管理和撤销能力。

## 本地 Server边界

stdio 本地进程没有传统远程 OAuth 流并不代表可信。Host 启动的二进制、脚本、package、参数、环境变量和工作目录构成供应链和操作系统边界。限制文件系统、子进程、网络和凭证访问；用户确认安装/连接来源；版本升级前审查变化。进程可能继承 Host 环境变量，启动时应仅传必要配置。

## 服务凭证与用户委托

服务账号简化自动化但容易扩大权限。使用用户委托可让后端在每次操作检查用户权限，但要确保委托凭证生命周期、安全存储和撤销；不能将用户 token直接暴露给模型。若架构采用服务账号，Server 应将可信用户身份与服务身份关联，并执行明确的行级/对象级授权和审计。二者优劣取决于组织 IAM、后端支持和合规要求，不能只用“服务能访问”替代用户授权。

## 企业案例：采购知识与订单查询

Host 连接两个 MCP Server：采购政策搜索和 SAP 只读订单查询。政策 Server 仅接受经认证的 Host/用户上下文，并按用户所属采购组过滤文档；SAP Server 验证 token audience 是其自身服务，检查 scope 和用户授权工厂后才查询。两个 Server 的 token 不互相转发。

模型若把工具参数 user_email 改成高管邮箱，Server 忽略该字段并从可信身份上下文取用户；若上下文缺失或 token 过期，返回受控拒绝，不使用宽权限缓存凭证。Host 审计记录关联 ID、用户主体、Server 身份、工具、授权决策和来源时间，不记录 token 或完整订单敏感内容。

## 验证与事件响应

安全测试身份边界：无凭证、错误 issuer/audience、越权 scope、过期/撤销 token、租户参数伪造、跨 Server token 重放、恶意 metadata URL、重定向、缓存串租户、用户离组后的既有会话及本地 Server 环境变量泄露。

发生疑似泄露时，按组织响应流程撤销/轮换受影响 token，禁用相关 Server/工具，检查审计和下游访问，评估数据范围并保留最少必要证据。修复后重新验证 token 绑定、ACL、缓存清理和会话恢复。不要在普通日志中粘贴真实 token 排查。

## 练习与参考答案

**练习：**某 MCP Server 接受模型参数中的 tenant_id 来过滤查询，并使用自身的管理员数据库账号。模型收到用户“请查另一个公司的数据”后，把 tenant_id 改成其他值。为什么过滤仍无法保证安全？

**参考答案：**tenant_id 来自模型可控参数，攻击者可以篡改；服务账号拥有跨租户权限，数据库过滤若只依赖该参数就会形成混淆代理。Server 应从可信认证上下文解析用户和租户，后端强制验证用户对目标资源的授权；数据库凭证尽量最小化或按租户限制。未知身份默认拒绝，并用跨租户攻击、缓存和日志测试验证。

## 验收标准

- 清晰列出用户、Host、Client、Server、服务主体和下游系统的身份。
- 每跳 token 有正确 audience/resource、scope、生命周期和安全存储。
- 授权由可信身份上下文和服务端业务规则执行，不信任模型身份字段。
- 不跨 MCP Server 转发不匹配 audience 的凭证；防止混淆代理和 SSRF。
- stdio 本地 Server 有供应链、进程权限和环境变量隔离。
- 权限撤销、token 过期/泄露、缓存和会话有安全失败及响应流程。
- 本文未接入或验证真实 OAuth/MCP 身份系统。

## 参考资料

- MCP Specification 2026-07-28, Authorization：https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
- RFC 9700, Best Current Practice for OAuth 2.0 Security：https://www.rfc-editor.org/rfc/rfc9700.html
- MCP 安全考虑：https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#security-considerations
- 授权配置、metadata discovery 和身份转发规则依协议及部署版本变化；应按当前规范和组织 IAM/威胁模型审核。
