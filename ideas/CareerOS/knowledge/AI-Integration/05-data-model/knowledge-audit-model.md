# AI-Integration-08｜AI 知识与审计数据模型

> 本文提出应用层逻辑模型，不是 SAP 标准表结构，也不是 SAP AI Core 数据库 schema。具体存储、保留和区域应按企业平台及产品文档设计，禁止直接依赖供应商内部表。

## 1. 学习目标与前置

读完后能够设计 RAG 文档、版本、权限、索引、AI 请求、工具调用、人工审批与 SAP 业务结果之间的关系，解释数据粒度、生命周期和审计链，并避免重复或不可追溯的日志。前置：ABAP-09、S4HANA-09、AI-Integration-02/04/05/07。

## 2. 为什么要建显式数据模型

AI 答案不是单一文本字段。要能追溯回答来自哪个知识版本、何时检索、对哪位用户开放、调用了哪些 SAP API、是否经人工批准以及最终产生何种业务结果。若只存聊天全文，无法可靠治理文档更新/撤权，且可能积累敏感数据。应用层应以引用 ID 与摘要元数据建立证据链。

## 3. 建议的逻辑实体

| 实体 | 建议粒度 | 关键属性示例 |
|---|---|---|
| KnowledgeSource | 一个逻辑资料源 | SourceID、Owner、Class、SystemOfRecord |
| Document | 一个受控文件/页面 | DocumentID、SourceID、Title、Classification |
| DocumentVersion | 一个不可变内容版本 | DocumentID、VersionID、EffectiveFrom/To、ApprovalStatus、ContentHash |
| AccessPolicy | 一个文档/范围策略 | PolicyID、Principal/Group、AllowedAction、OrgScope、ValidUntil |
| Chunk | 文档版本中的一个可引用片段 | ChunkID、VersionID、Ordinal、Heading、Page/Anchor、TextHash |
| IndexBuild | 一次索引构建版本 | IndexID、EmbeddingModelID、BuildTime、Status、CorpusSnapshot |
| RetrievalEvent | 一次候选检索事件 | RequestID、User/Service Identity、QueryClass、IndexID、CandidateIDs、ACLDecision |
| AIRequest | 一次助手请求 | RequestID、Timestamp、AppVersion、ModelID、PromptTemplateVersion、Outcome |
| ToolCall | 一次受控工具提议/调用 | ToolCallID、RequestID、ToolName、ValidatedParamsHash、AuthDecision、ResultStatus |
| HumanReview | 一次人工审核 | ReviewID、RequestID/ToolCallID、Reviewer、Decision、Reason、Time |
| BusinessOutcome | 一次 SAP 业务结果关联 | OutcomeID、RequestID、SAP Object Type/Key、Operation Status、CorrelationID |

键策略需区分内部主键与 SAP 业务键；使用加密或令牌化的用户标识，避免把不必要个人字段写入分析库。敏感参数可保存哈希/受控引用而非明文。

## 4. 关系与基数

`KnowledgeSource 1 → N Document 1 → N DocumentVersion 1 → N Chunk`

`IndexBuild N ↔ N Chunk（经索引映射）`

`AIRequest 1 → N RetrievalEvent / ToolCall / HumanReview / BusinessOutcome`

一次回答可能检索多个片段、调用多个工具、经历多次复核；一个文档版本可被多个索引版本引用。需用明确的版本键避免更新文档后旧引用指向新内容。业务结果用独立记录关联，不能把模型建议直接视为已过账。

## 5. 生命周期与一致性规则

- 文档批准后生成不可变版本与 hash；修订生成新版本，保留有效期。
- 撤销权限时更新 ACL 并使检索缓存/索引访问立即失效；删除/保留请求沿索引、日志、备份和死信传播。
- IndexBuild 记录语料快照、模型和完成状态；只有成功构建并通过测试的索引才可切换为 active。
- AIRequest 与所有阶段事件使用 CorrelationID；重试保留 RequestID 或具备父子请求关系。
- ToolCall 状态区分 Proposed、Rejected、Authorized、Submitted、Succeeded、Failed、Unknown；Unknown 不可直接重放。
- HumanReview 记录审核依据、决策和修改，不仅记录批准布尔值。
- BusinessOutcome 保存 SAP 对象键/操作状态与最终响应，不复制不必要业务明细。
- 保留和删除依据数据分类与企业规则，对统计指标做聚合/去标识化。

## 6. ABAP 与 SAP 数据关联

SAP 侧仍由 SAP 业务对象/API作为记录系统。AI 请求表只存业务对象类型、键的受控引用和 CorrelationID；需要重新读取时，以当前用户或获批的服务身份调用 API，再次执行授权。不要把业务数据复制到 AI 审计表作为另一套权威账本。

若要关联凭证、订单或物料凭证，使用目标版本受支持 API/对象并记录键的语义，例如公司代码、年度和凭证号，不用模糊编号做连接。数据模型须处理授权撤销、对象归档/删除及 SAP 环境刷新。

## 7. 排查与数据质量

| 问题 | 核查 |
|---|---|
| 引用打不开 | DocumentVersion、访问 ACL、有效期和源系统链接 |
| 回答无法复现 | AIRequest、模型/提示版本、IndexBuild、检索片段 ID |
| 权限撤销后仍被引用 | ACL 事件、缓存、索引失效和复制延迟 |
| 同一工具重复执行 | 幂等键、ToolCall 状态、BusinessOutcome |
| 审计记录过量 | 字段最小化、保留规则、日志采样与访问审计 |
| SAP 单据键指向错误 | 对象类型、完整复合键和系统/客户端标识 |

## 8. 制造业案例

合成工厂的质量助手回答检验规范问题，并可读取检验批状态。KnowledgeSource 指向受控 QMS 页面，DocumentVersion 保留审批版本和工厂范围；Chunk 有章节锚点，IndexBuild 标记语料快照。用户问某批次时建立 AIRequest，RetrievalEvent 记录候选及 ACL 决策，ToolCall 记录只读检验批查询和 CorrelationID。若用户请求更改决策，记录 Proposed 后拒绝自动执行并转人工流程。审计关联到检验批业务键，但不复制检验结果全文。

## 9. 练习与答案

**练习一：** 为什么 Chunk 不直接覆盖同一个 DocumentID 的旧文本？  
**参考：** 不可变版本可复现旧答案、审计引用和回滚；覆盖会让旧日志无法证明模型当时看到的内容。

**练习二：** AIRequest 表是否应保存完整 SAP 凭证数据？  
**参考：** 默认不应。保存最小化引用键/结果状态，通过受控 API 重新读取，并确保当前授权与保留规则。

**练习三：** ToolCall 返回超时且 SAP 结果不明，状态如何设计？  
**参考：** 设为 Unknown，等待以幂等键/CorrelationID核实 SAP 业务对象；未确认前不重复创建或过账。

## 10. 面试问题

**问：如何让 AI 回答可以复现？**  
答：关联固定文档版本/片段、索引构建、模型与提示配置、检索决策、工具结果、用户授权上下文和时间；仍要注明外部模型服务可能不保证逐字确定复现。

**问：为什么区分 Proposed 与 Submitted？**  
答：模型发出工具请求不代表系统执行。分离状态有助于权限审批、审计和处理未知结果，避免将意图误认为业务事实。

## 11. 参考资料与作者自检

- SAP Help Portal：SAP AI Core/AI Launchpad Grounding 与 Orchestration，https://help.sap.com/docs/sap-ai-core/
- SAP Help Portal：SAP BTP 数据保护、安全与日志服务，https://help.sap.com/docs/btp
- 本文为应用层设计建议，需由企业数据架构、安全和业务所有者审批。

已检查实体粒度、版本与权限关系、事件链、数据最小化、案例与答案。表结构为概念模型，不冒充 SAP 标准对象。本文仅完成作者自检，未进行独立角色审查，也未获 Owner Accepted。