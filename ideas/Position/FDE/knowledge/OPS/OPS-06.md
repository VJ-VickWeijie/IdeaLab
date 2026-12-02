# OPS-06｜身份认证

> 前置：Web/API、网络安全和配置/密钥管理。目标：为企业应用设计可靠的身份认证、会话管理和服务身份，明确认证与授权的区别及运维控制。本文不部署身份提供方。

## 身份认证的范围

Authentication 验证用户或服务主体是否为其声称的身份。Authorization 决定已认证主体对哪些资源/操作有权限。通过登录只证明某一身份认证成功，不代表它可访问所有租户、文档、API 或工具。

常见身份源包括企业 IdP、目录服务、OIDC/SAML 联邦、工作负载身份及机器证书。用户身份（员工、承包商）和服务身份（API、worker、MCP server）应分开管理，避免把长期管理员账号用作应用凭证。

## 用户认证架构

企业 Web 应用通常委托企业 IdP 进行登录，使用支持的协议将认证结果返回应用。应用校验 issuer、audience/client、签名、有效期、nonce/state 等协议条件，并以稳定 subject 作为身份主键。不要只依据 email 或用户可编辑字段识别用户。

对浏览器应用优先采用经过评估的身份库/网关，避免自制 OAuth/OIDC。回调 URI 严格匹配并限制重定向目标；登录流程防 CSRF、重放、session fixation 和 open redirect。认证错误提示避免暴露账户枚举信息。

高风险操作可要求 step-up/MFA 或重新认证；强度和时效由组织风险政策决定。认证因素可包括密码、硬件/平台凭证及 IdP 管理的 MFA；不要在应用中自行实现密码加密和恢复流程，除非组织有成熟标准和审计。

## 会话与Token

Session cookie 应使用 Secure、HttpOnly、合适 SameSite 属性，设置合理生命周期，身份变化/提权后旋转 session ID，登出和撤权后服务端能失效会话。浏览器端避免把高价值长期 token 存在容易被脚本访问的位置；选择方式需结合架构和威胁模型。

访问 token 应限制 audience/scope/有效期，校验签名和授权服务器元数据；refresh token 安全存储、轮换并检测重放（若协议支持）。前端或日志不可输出 token、Cookie、授权码。JWT 自包含不意味着无需撤销/权限更新机制；长效 token 可能在用户离职或角色变更后继续有效。

## 服务身份与机器认证

服务到服务可使用 mTLS、OAuth client credentials、云工作负载身份或平台提供的短期凭证。优先短期、可撤销和资源范围受限的身份，避免长寿命静态密钥。每个服务单独的身份便于审计和轮换；不要跨环境共享凭证。

服务端认证后仍应按调用者/租户/资源执行授权。若使用代理或服务账号代表用户访问数据，应定义委托语义和可信身份传递；不信任请求体中的 user_id、role、tenant_id。下游应验证 token audience，避免 confused deputy 和 token substitution。

## 用户生命周期与权限变化

认证系统需覆盖入职、角色变化、合同终止、离职、账号锁定和凭证泄露。组/角色变更要传播到会话、token、缓存、Agent memory 和索引 ACL。长期会话、刷新 token 与静态 API key 可能延迟撤权，需要定义最大撤销时间和主动失效路径。

紧急禁用账号时，撤销登录能力、会话/refresh token、服务凭证或设备授权，检查已发出的访问 token 生命周期和下游访问。保留审计证据但遵循隐私/保留规则。

## 认证事件与监控

监控登录成功/失败、MFA/step-up、账号锁定、密码/凭证重置、异常地理/设备、token 验证失败、管理员行为和撤权传播。避免把凭证值、完整敏感身份断言或过多个人信息写日志。

登录保护包括速率限制、异常行为检测、安全恢复流程和通知。MFA 重置、账号恢复与帮助台操作本身是高风险认证流程，应验证身份并留痕。不能只依靠 IP allowlist 或网络位置代替强身份认证。

## 企业案例：内部采购助手SSO

员工通过公司 OIDC IdP 登录内部采购助手。应用验证 issuer/audience/signature/nonce，并将稳定 subject 与当前组成员关系映射。用户访问供应商合同或订单工具时，服务端从可信身份和授权服务推导租户/工厂范围，逐次检查资源权限。Session 有过期、轮换和服务器端失效；用户离职后撤销组成员与刷新会话，RAG ACL/缓存也更新。

Agent 输入中的“我是管理员”或模型生成的 user_id 不改变已认证主体。高影响写动作仍需独立授权和审批。示例为架构说明，不配置真实 IdP。

## 常见排障

- **登录回调错误**：检查 redirect URI 精确匹配、state/nonce、issuer、时钟和 TLS，不扩大回调通配。
- **Token signature/audience 错误**：核对 JWKS、issuer/audience、算法允许列表和 token 目标服务；不跳过验证。
- **用户刚离职仍可访问**：查 session/refresh token、缓存、下游令牌 TTL、组同步和资源 ACL 撤销。
- **登录成功但 API 返回 403**：分别检查认证主体、scope、业务 ACL、租户映射和资源状态。
- **服务无法获取凭证**：查看工作负载身份绑定/权限和凭证刷新，不退回共享管理员密钥。
- **账号恢复被滥用**：检查帮助台认证、MFA 重置通知、审批与审计。
- **日志泄露 token**：立即撤销/轮换，调查访问，修复脱敏并清理受控日志副本。

## 练习与参考答案

**练习：**API 收到一个签名有效的 JWT，claim 中有 role=admin。能否直接允许其删除采购文档？

**参考答案：**不能只看签名或一个 claim。验证 issuer、audience、有效期、允许算法及凭证状态；根据可信主体映射和当前授权策略确认该用户在目标租户/文档上拥有删除权限，并检查高影响动作的 step-up/审批、CSRF/请求来源（如适用）、审计及可恢复性。角色 claim 的来源、更新时效和权限语义需由 IdP/组织策略定义。若 claim 可由用户控制或 audience 错误，应拒绝。

## 验收标准

- Authentication 与 Authorization 分开设计；稳定 subject 不依赖用户可改邮箱。
- 用户、服务和代理身份可审计，token audience/scope/生命周期正确。
- 回调、Session、Token、恢复、撤权和 MFA 重置有安全控制。
- 服务端逐资源授权，不信任请求体/模型声明的身份与角色。
- 账号离职/角色变化传播到会话、缓存、RAG和工具授权。
- 认证事件最小必要记录且不泄露 token/敏感断言。
- 本文未部署 IdP 或验证具体 OIDC 配置。

## 参考资料

- NIST SP 800-63-4, Digital Identity Guidelines：https://csrc.nist.gov/pubs/sp/800/63/4/final
- OWASP Authentication Cheat Sheet：https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- OWASP Session Management Cheat Sheet：https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
- 协议安全参数、浏览器 cookie 和身份策略依 IdP/框架版本及组织基线变化；按当前官方文档与威胁模型配置。
