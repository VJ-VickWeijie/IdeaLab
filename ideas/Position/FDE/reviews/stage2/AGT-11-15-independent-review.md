# AGT-11～15 独立审查、修订与复验记录

- 审查日期：2026-12-03
- 工作分支：`fde-kb-v1-stage2-review-20261203`
- 首轮原文基线：各篇原文 blob SHA 见逐篇记录
- 审查角色：学习者/编辑、资深 FDE/交付、AI/软件/安全；首轮意见在未互相查看结论时分别形成。
- 记录约定：严重度沿用 Blocker、Major、Minor、Suggestion。只有独立首轮意见全部记录后才开始作者修订。
- 未执行：未运行文章内命令/代码，未构建或接入任何真实 MCP、LangGraph、Agent、ERP 或身份服务。

## 总结与处理决定

| ID | 文章 | 首轮总体结论 | 处理决定 |
|---|---|---|---|
| AGT-11 | 身份认证与信任边界 | 技术/安全审查发现1项 Minor；学习者与交付通过 | 修订令牌验证表述，区分 JWT 与不透明令牌 |
| AGT-12 | LangGraph | 技术审查发现1项 Suggestion；学习者与交付通过 | 明确 checkpointer 保存状态 checkpoint 与节点级 pending writes，不称为事件日志 |
| AGT-13 | 多Agent协作 | 三角色均通过 | 无需修订 |
| AGT-14 | Agent评测 | 交付审查发现1项 Suggestion；学习者与技术通过 | 明确区分诊断 trace 采集与原始 payload 留存，避免超范围保留 |
| AGT-15 | 企业Agent综合项目 | 交付审查发现1项 Suggestion；学习者与技术通过 | 列出缺料计算必须由业务负责人确认的规则，未确认前不输出可执行结论 |

评审意见没有通过投票取舍。三篇无分歧的发现由其他角色判通过，主审结合影响和来源决定接受 AGT-14、AGT-15 的低成本澄清建议；AGT-11、AGT-12 按技术证据修订。

## 动态来源核验

- MCP 授权边界与资源服务器校验依据指定的 MCP 2026-07-28 规范；OAuth 最佳实践使用 RFC 9700。AGT-11 令牌格式差异补充 RFC 7662 introspection。  
  - [MCP Authorization 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
  - [RFC 9700 — OAuth 2.0 Security BCP](https://www.rfc-editor.org/rfc/rfc9700.html)
  - [RFC 7662 — OAuth 2.0 Token Introspection](https://www.rfc-editor.org/rfc/rfc7662.html)
- LangGraph persistence/checkpointer 语义按审查日官方文档核对；具体 API 随版本变化，文章继续要求固定依赖并按目标版本验证。
  - [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
  - [LangGraph checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers)
- OpenAI Evals 的停用日期按官方迁移与 deprecations 文档核实；文中 2026-11-30 日期在审查日已生效。
  - [OpenAI Evals guide](https://developers.openai.com/api/docs/guides/evals)
  - [OpenAI API deprecations](https://developers.openai.com/api/docs/deprecations)
- 多 Agent orchestration 和 agent workflow eval 引用按 OpenAI 官方指南核对。
  - [Orchestration and handoffs](https://developers.openai.com/api/docs/guides/agents/orchestration)
  - [Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals)

## 逐篇独立首轮审查

### AGT-11｜身份认证与信任边界

- 路径：`ideas/Position/FDE/knowledge/AGT/AGT-11.md`
- 首轮原文 blob SHA：`ee759d1a00079b9d682e3b2ea9baf5beac44bcca`
- 学习者/编辑：通过。身份链、认证/授权区分和练习验收闭环清楚；未接入真实身份系统的声明准确。核源：是，已核 MCP 2026-07-28 和 RFC 9700。
- 资深 FDE/交付：通过。逐层身份与服务端授权、跨 Server 凭证边界、SSRF、本地进程及审计路径可落地，未发现重大交付缺口；核对 MCP 授权规范、安全最佳实践和 RFC 9700。
- AI/软件/安全：1项 Minor。位置：“OAuth与令牌使用要点”中“验证 issuer、audience/resource、签名……”；OAuth access token 可为不透明令牌，直接要求所有令牌本地验签会误导实现。建议按令牌格式及授权服务器约定验证，JWT 校验签名/声明，不透明令牌使用 introspection 或等效验证，并核 audience/resource、有效期、scope。已核 MCP 授权规范及 RFC 7662。
- 分歧与决定：两角色整体通过、技术角色指出具体 Minor。该主张由 OAuth 规范证据支持，按 Minor 修订。首轮无其他发现。

### AGT-12｜LangGraph

- 路径：`ideas/Position/FDE/knowledge/AGT/AGT-12.md`
- 首轮原文 blob SHA：`4d2fb0bf1c817e55180abedebba6b62f165697b3`
- 学习者/编辑：通过。概念递进及恢复/重跑练习与验收一致，未运行代码/API 的声明准确。
- 资深 FDE/交付：通过。副作用边界、幂等、checkpoint 敏感数据、人工审批恢复及身份重验覆盖完整。
- AI/软件/安全：1项 Suggestion。位置：“核心概念”Checkpointer 定义为“保存执行状态快照或事件”；易使读者把它误认为通用事件溯源。建议说清状态 checkpoint 和节点级 pending writes，不以事件日志描述。技术审查核对官方 persistence/checkpointer 文档。
- 分歧与决定：其他角色未报告该措辞风险；技术角色给出版本文档依据。按 Suggestion 做术语澄清，文章本身也已提示具体行为随版本变化。

### AGT-13｜多Agent协作

- 路径：`ideas/Position/FDE/knowledge/AGT/AGT-13.md`
- 首轮原文 blob SHA：`dab8c5562d62c3a54b4b06f51959d4417ecdec1e`
- 学习者/编辑：通过。先判断单 Agent/Workflow 是否够用，概念、案例、练习、答案与验收连贯；未启动系统声明准确。
- 资深 FDE/交付：通过。工具范围、失败传播、成本控制和业务权限边界有企业可执行性；未发现重大交付缺口。
- AI/软件/安全：通过。身份必须由可信上下文提供并由工具端逐次授权；取消、deadline、预算和部分失败处理充分。
- 分歧与决定：无发现；无需修订。

### AGT-14｜Agent评测

- 路径：`ideas/Position/FDE/knowledge/AGT/AGT-14.md`
- 首轮原文 blob SHA：`901983b41a134833d4c163e0b4001bc0d34d502a`
- 学习者/编辑：通过。任务/轨迹、安全门槛、grader、统计和数据治理连贯；50例练习答案正确指出越权不能被平均成功率抵消。Evals 停用日期已核官方资料。
- 资深 FDE/交付：1项 Suggestion。位置：“为什么 Agent 需要轨迹评测”对 trace 记录的列举容易被误读为需长期留存完整原始输入/输出；后文已有最小化和脱敏，建议明确诊断采集与 payload 留存分开，保存必要字段或脱敏摘要。
- AI/软件/安全：通过。评测门槛、trace 隐私和 OpenAI Evals 停用事实准确，未发现技术错误。
- 分歧与决定：技术/学习者通过不否认交付措辞建议；采纳 Suggestion，统一 trace 诊断、存储、访问和留存语义。

### AGT-15｜企业Agent综合项目

- 路径：`ideas/Position/FDE/knowledge/AGT/AGT-15.md`
- 首轮原文 blob SHA：`8ff581bd241598277eadc25cc8c687bbd9525695`
- 学习者/编辑：通过。项目范围、架构、状态、数据安全、失败、评测及交付清单完整；unknown 不等于 zero 的练习与验收匹配，未部署声明准确。
- 资深 FDE/交付：1项 Suggestion。位置：“项目目标与边界”“架构与调用控制”；潜在缺料的业务口径未列出必须由业务负责人确认的规则（如预留库存、安全库存、计划到货、时间桶/单位换算），不同工厂可能据此得出不同结果。文章已要求业务负责人定义指标和业务规则，建议将规则确认设为结论输出前置条件。
- AI/软件/安全：通过。只读边界、服务端授权、unknown 处理、故障终态和发布门槛一致。
- 分歧与决定：技术/学习者通过，未发现事实错误；接受交付 Suggestion，补上确定性规则确认闸门，避免示例被误当成统一 SAP 缺料口径。

## 修订、复验与残余风险

本节在独立首轮报告提交后填写。每篇文章须先单独提交并回读修订；由未参与写作的审查者复验，记录新 blob SHA、修订提交 SHA、对应发现的验证证据和结果。未复验前不得将本组计入完成数。
