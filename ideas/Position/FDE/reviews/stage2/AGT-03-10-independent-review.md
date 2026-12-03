# AGT-03～10｜独立审查首轮记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 仓库：VJ-VickWeijie/IdeaLab
- 工作分支：fde-kb-v1-stage2-review-20261203
- 审查基线：d775f13e81b67b00f128d3de009cf3033f516afc
- 审查范围：Knowledge-Index 顺序中的 AGT-03～10，共 8 篇。
- 方法：学习者/编辑、资深 FDE/交付、AI/软件/安全三位审查者分别从 GitHub 读取原文，独立提交意见；首轮完成前未相互查看结论。审查者未修改文章、报告或索引，未运行代码或服务。
- 标准：遵循仓库项目规范和已有 Blocker、Major、Minor、Suggestion 严重度。文章保持 Draft，不代表 Owner Accepted。
- 汇总：首轮发现 1 项 Major（AGT-08）和 1 项 Suggestion（AGT-10）；AGT-03～07、AGT-09 通过。AGT-08 的版本错误由三位角色分别报告。AGT-10 的字段表述问题仅由技术审查者指出；其余两位审查者 Pass，意见差异保留，主审采纳为 Suggestion，并会作精确澄清。

## 需要处理的问题

### AGT-08｜MCP架构｜Major：生命周期与引用版本不兼容

- 文件：ideas/Position/FDE/knowledge/AGT/AGT-08.md
- 原文 blob：cc7110c1765d0dcc49c646a69df7587040840c8c
- 位置：「生命周期与消息类型」第 1–2 步将 Client 连接后发送初始化信息、Server 返回版本/能力、双方协商进入可请求状态写为通用典型流程；「错误、并发和生命周期」写重连后重新建立/验证会话；「排障」有“初始化失败”。
- 独立意见：三位审查角色均指出此问题，评为 Major。
- 来源核验：MCP 2026-07-28 规范将协议定义为无状态，每个请求携带协议版本和客户端能力元数据；Server 必须实现 server/discover，Client 可预先调用以发现版本/能力。该版本移除了 initialize/notifications/initialized 握手。旧版 2025-11-25 及以前采用初始化握手；双时代实现需按规范兼容行为检测。官方依据：[Architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture)、[Versioning and Compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)、[Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)、[Key Changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。
- 影响：按文章明确引用的当前版本实现时，开发者可能错误地设计为旧版握手/会话模型，导致消息不兼容或错误维护连接状态。
- 修复建议：将现代无状态请求流程与旧版兼容握手分开；明确逐请求协议版本/能力元数据、server/discover 与版本不匹配处理。把重新认证/授权留作应用层，不把旧会话建立即当前协议要求。排障也需按所用协议版本解释“初始化失败”。
- 决定：修订，提交后回读并由非作者审查者复验。

### AGT-10｜MCP资源与提示｜Suggestion：ETag 是否属于 MCP 原生字段

- 文件：ideas/Position/FDE/knowledge/AGT/AGT-10.md
- 原文 blob：1acce5fb830d3e16005c8a92a86c10b166f219a1
- 位置：「Resources生命周期」建议资源记录 version/etag；企业案例描述 Server 更新 ETag，Host 据此失效缓存。
- 独立意见：技术/安全审查者报告 Suggestion；学习者与交付审查者未报告此项，认为整体通过。主审查看当前 MCP 规范后采纳为术语精确性澄清，不升级为实质性协议错误。
- 来源核验：MCP 2026-07-28 Resource 标准数据结构没有通用 ETag 字段；结果提供 ttlMs、cacheScope 以及资源列表变更/资源订阅通知能力。来源：[MCP Server Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources)、[MCP 2026-07-28 Changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。
- 影响：读者可能误将应用层/扩展层的 ETag 误认为协议标准字段。
- 建议与决定：增加“版本/ETag 若使用属于应用或扩展约定，并非 MCP 标准 Resource 字段”的说明；区分协议 TTL/缓存范围提示和通知机制。提交后回读并复验。

## 逐篇首轮结论

### AGT-03｜工具契约

- 原文 blob：343eac4989c653126705a867e80e938cb248a4f2
- 学习者/编辑：Pass。契约要素、业务字段语义、null/省略、单位/时区和验收一致。
- FDE/交付：Pass。读写副作用、审批、错误与运行约束清楚。
- 技术/安全：Pass。schema 与后端业务/权限验证分层。
- 发现：无。无需修订。JSON Schema/validator 对格式与严格模式的行为按具体实现核验。

### AGT-04｜状态机

- 原文 blob：0fd968874d239fc6e636d3ffdec70930fee1857d
- 学习者/编辑：Pass。状态、事件、转换、授权和不可逆操作顺序易于跟随。
- FDE/交付：Pass。并发、持久化、审批来源及未知副作用有可执行边界。
- 技术/安全：Pass。版本控制、状态不变量、竞态、恢复与失败分类清楚。
- 发现：无。无需修订。具体引擎恢复语义按部署产品官方文档核验。

### AGT-05｜循环与停止

- 原文 blob：d551e4a27b4e7d04ae92369074f3588a7d589240
- 学习者/编辑：Pass。轮次、工具次数、预算、deadline、停止原因与练习/验收一致。
- FDE/交付：Pass。超限、取消、部分结果和未知状态处理完整。
- 技术/安全：Pass。硬边界由运行时代码强制，不依赖提示词。
- 发现：无。无需修订。SDK 的 turn 语义和默认值需按版本核实。

### AGT-06｜人工审批

- 原文 blob：ad03ef60aace9a0d08a115c106efad8643dfa5ea
- 学习者/编辑：Pass。审批摘要绑定关键参数，参数变化要求重新审批，练习/答案/验收吻合。
- FDE/交付：Pass。审批身份与执行授权分离，过期、恢复和审计路径完整。
- 技术/安全：Pass。批准后再次验证身份、对象状态和参数。
- 发现：无。无需修订。实际审批权限和金额阈值按组织政策设定。

### AGT-07｜幂等与重试

- 原文 blob：8bf169a7bcf7d3b23987757eb580a81d92ef97a1
- 学习者/编辑：Pass。失败分类、去重键、重试策略和练习闭环清楚。
- FDE/交付：Pass。超时后未知结果、重复副作用、并发写入和补偿有边界。
- 技术/安全：Pass。服务端原子去重，不承诺跨系统 exactly-once；提醒协调多层重试预算。
- 发现：无。无需修订。HTTP 与业务幂等行为由具体 API 契约决定。

### AGT-08｜MCP架构

- 原文 blob：cc7110c1765d0dcc49c646a69df7587040840c8c
- 学习者/编辑：Major，见上文；其他 Host/Client/Server、安全边界和案例 Pass。
- FDE/交付：Major，见上文；建议分列当前无状态流程与旧版握手兼容处理。
- 技术/安全：Major，见上文；引用当前版本的消息流程错误。
- 决定：修订。未解决风险：待复验。

### AGT-09｜MCP工具服务

- 原文 blob：15615fb6a39801a3558a18199fa6d145f3a9389d
- 学习者/编辑：Pass。服务职责、身份可信来源、逐对象授权、练习与验收一致。
- FDE/交付：Pass。能力发现、传输、部署权限、故障测试和回滚安排完整。
- 技术/安全：Pass。覆盖 JSON Schema 与业务校验、SSRF/命令注入、工具输出不可信和逐次后端授权。
- 发现：无。无需修订。按明确引用的 MCP 版本核对 transport、认证及结果语义。

### AGT-10｜MCP资源与提示

- 原文 blob：1acce5fb830d3e16005c8a92a86c10b166f219a1
- 学习者/编辑：Pass。区分 Tools/Resources/Prompts，并覆盖权限、模板来源、缓存和练习。
- FDE/交付：Pass。撤权传播、会话派生数据与运维路径充分。
- 技术/安全：Pass，同时提出上文 Suggestion：ETag 需标明为应用/扩展层自定义。
- 发现：Suggestion，决定澄清后复验。

## 首轮统计

| 严重度 | 数量 |
|---|---:|
| Blocker | 0 |
| Major | 1 |
| Minor | 0 |
| Suggestion | 1 |

首轮审查完成 8/8。AGT-08 待修订并复验；AGT-10 将按 Suggestion 澄清并复验。所有文章验收状态保持 Draft，Owner Accepted 不变。

## 修订与复验记录（首轮之后追加）

### AGT-08｜MCP架构

- 修订提交：`f541087887dc0528abd4d22acea912ca515dda41`（区分现代无状态流程和旧版握手；更新生命周期、重连、排障与验收）
- 最后措辞精化提交：`3d0dce88da5a7d3ae91a02cd677ea5adfd431e99`（将 clientInfo 表述准确限定为规范建议提供，而非每请求必需）
- 最终 blob SHA：`2fed24836e6a63b4df740acaf9182dda41f35040`
- 主代理每次提交后从工作分支回读。最终内容已由 AI/软件/安全与 FDE/交付角色分别复验。
- 证据与结果：现代版本逐请求携带协议版本和客户端能力，server/discover 可预先发现版本/能力；现代版本无连接级 MCP initialize 会话。2025-11-25 及之前的旧版握手被单独标注；双时代兼容按版本和 transport 行为处理。应用身份/授权仍逐请求校验。排障不再把 initialize 当作当前版本通用要求。
- 最终复验结论：首轮 Major 已解决；两位审查者重新读取最终 blob 均通过，未发现新问题或残余风险。核对来源：[MCP Versioning and Compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)、[MCP Key Changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。

### AGT-10｜MCP资源与提示

- 修订提交：`ace57bdacfa2a689de05a677fb4c96bf2c404953`
- 最终 blob SHA：`b9b968f245483cefb3cc46a466f89e0015b7b6dc`
- 主代理提交后回读确认。AI/软件/安全与 FDE/交付角色按最终 blob 复验。
- 证据与结果：Resources 生命周期将 version/ETag 明确为应用或扩展约定，不是 MCP 标准 Resource 字段；企业案例也将自定义 ETag 与 MCP 标准 ttlMs/cacheScope、服务器声明的更新通知能力及 Host 自有权限缓存策略区分。
- 最终复验结论：首轮 Suggestion 已解决；两位审查者均通过，未发现新问题或残余风险。依据：[MCP Server Resources](https://modelcontextprotocol.io/specification/2026-07-28/server/resources)、[MCP Key Changes](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。

### 最终处置汇总

| 文章 | 首轮结论 | 是否修订 | 最终复验 | 未解决问题 |
|---|---|---:|---|---|
| AGT-03 | Pass | 否 | 不适用（无需修订） | 无 |
| AGT-04 | Pass | 否 | 不适用（无需修订） | 无 |
| AGT-05 | Pass | 否 | 不适用（无需修订） | 无 |
| AGT-06 | Pass | 否 | 不适用（无需修订） | 无 |
| AGT-07 | Pass | 否 | 不适用（无需修订） | 无 |
| AGT-08 | Major | 是 | 通过，技术与交付角色复验 | 无 |
| AGT-09 | Pass | 否 | 不适用（无需修订） | 无 |
| AGT-10 | Suggestion | 是 | 通过，技术与交付角色复验 | 无 |

本组 8 篇独立审查完成。正文验收状态继续为 Draft；Owner Accepted 原值保持 0。未运行 MCP 服务、客户端或工具调用示例。
