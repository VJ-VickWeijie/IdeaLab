---
id: AM-08-05
title: 工具服务化与 MCP 集成
module: "08"
lesson: "05"
prerequisites: [AM-02-08, AM-05-02, AM-08-03]
capability_tags: [SYS, TOOLS, EXT, SAFE]
reading_minutes: 35
practice_minutes: 50
practice_environment: paper-design; future personal-Windows/trusted-LAN validation
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: "MCP specification 2026-07-28"
    url: https://blog.modelcontextprotocol.io/posts/2026-07-28/
    source_version: "官方规范公告"
    checked_on: 2026-12-08
    source_type: official
  - title: "MCP Python SDK"
    url: https://py.sdk.modelcontextprotocol.io/
    source_version: "动态SDK v2文档"
    checked_on: 2026-12-08
    source_type: official
---

# AM-08-05｜工具服务化与 MCP 集成

> 理论阅读约35分钟；个人实践约50分钟。能力：SYS, TOOLS, EXT, SAFE。前置：[AM-02-08](../02-tools-operations/AM-02-08-minimal-mcp-tool.md), [AM-05-02](../05-automation-workflows/AM-05-02-local-scripts-controlled-tools.md), [AM-08-03](AM-08-03-network-identity-auth.md)。

## 1. 学习目标与前置知识
设计本地只读合成工具接口、schema、授权、错误与关闭步骤；不启动服务。

## 2. 基本概念与专业术语
MCP定义host/client/server协议交互；Resources供读取上下文，Tools代表动作。host授权不能替代server对身份、参数、资源和副作用的校验。
缩写：NAS=网络附加存储；ACL=访问控制列表；LAN=局域网；MCP=Model Context Protocol；RPO/RTO=恢复点/恢复时间目标。

## 3. 底层运作原理
本课按 2026-07-28 MCP 规范设计：host 中的 client 通过所选 transport 向 server 发送自描述的无状态 request/response；每个请求携带协议版本与 client 元数据，不使用旧版 initialize/initialized 握手或 Mcp-Session-Id。若需跨调用状态，显式传递受控句柄，而非依赖隐藏协议会话。stdio 进程生命周期仍由 host 管理；HTTP 每个请求独立传输。Resources 读取与有副作用的 Tools 风险不同，server 仍须校验身份、schema、资源范围和授权；模型提出参数不构成授权，超时也不表示操作状态。

## 4. 主流工具及技术方案比较
stdio适于本机宿主启动且网络暴露少；HTTP便于远程但需额外认证/网络设计。当前不装SDK、不监听端口。
没有设备版本、账户配置和实测证据时不排名或推断运行能力。

## 5. 贴合学习者需求的应用案例
只读取SYN-01合成fixture；不允许任意文件路径、SAP访问或写入。
只使用公开仓库课程资料及人工虚构资料，不代表实际运行。

## 6. 公司阅读｜理论部分
先画数据流，再逐点核对操作者、身份、读写对象、网络去向、日志保留、审批和恢复。来源：[MCP specification 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/)；[MCP Python SDK](https://py.sdk.modelcontextprotocol.io/)。产品文档不是本机配置证明。

## 7. 回家实践｜实操步骤

### 环境和安全边界
只使用合成样例与仓库纸面材料；本次不登录 NAS、路由器或云服务，不改网络/权限，不启动服务，不连接 SAP 或生产系统，不购买服务，不部署。设备级验证需另行批准并现场核对完整 SKU、系统版本和回退条件。本次实操状态保持 `not-run`。

### 操作步骤
1. 对照 AM-P08 `service-contract.md` 为唯一工具 `get_synthetic_vector(id)` 写输入/输出 schema、白名单范围和责任人；唯一允许 ID 为合成 fixture `SYN-01`。若合同或流程出现别的工具名/ID，先统一文档，不设计实现。
2. 推演 `id=SYN-01` 只返回共享 `vectors.jsonl` 中该行六个字段的读取、未知 ID `not_found` 和额外路径字段 `invalid_argument`，记录 host 展示、server 拒绝与审计结果。若只依赖 host 或模型自律，补 server 校验；不启动服务。
3. 为超时、重复请求、权限撤销画状态流程；unknown 状态先查审计/幂等键，不盲目重试。无可核状态则人工接管。
4. 列未来运行前提为隔离环境、合成数据、只读权限和另行批准。若需付费 API、生产 token 或公网，移除依赖并暂停。

### 清理与回退
本次没有设备或文件系统变更。若后续经单独批准实施，先留存原配置与回退步骤；遇到敏感数据、生产端点、公网暴露、未知权限或费用立即停止。

## 8. 常见错误及解决方案

- **仅在 host 隐藏危险工具：** 请求仍可能直达 server；在 server 校验身份、schema、资源范围与授权。
- **超时后立即重试：** 首请求可能已执行；先核审计/幂等键，无法判定则停止。
- **把 Resources 与 Tools 都视为只读：** tool 可能有副作用；逐项标记权限、影响和人工批准门。

## 9. 课后练习、参考答案与验收标准
交付只读schema和四个错误场景。
<details><summary>展开参考答案</summary>
未知ID=not_found、无权=forbidden、格式错=invalid_argument；服务not-run。
</details>
最低验收：来源、权限、停止点、未知项清楚，仅用合成/公开资料，未执行项无通过声明。

## 10. 知识延伸及跨领域应用
结合[AM-07-01](../07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)权限矩阵及[AM-07-03](../07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)凭据管理；协议/SDK到2027实践前重查。
M6统一复核全库跨模块导航。

## 11. 官方参考资料、版本及核实日期
- [MCP specification 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — 官方规范公告；核实日2026-12-08。
- [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/) — 动态SDK v2文档；核实日2026-12-08。
动态资料在2027正式学习前重查；来源核查不是平台验证。

### 实验与证据记录
- 检查项：AM-08-05纸面练习
- 状态：not-run
- 日期：未运行；来源核实日2026-12-08
- 环境/版本：未执行；NAS完整型号/UGOS待现场核实
- 操作/命令：未执行
- 预期结果：见第9节
- 实际结果：未运行
- 证据位置与限制：仅课程设计，无PC/NAS/MCP/GitHub扫描/恢复/SAP实操证据
