# CTX-07～08、RAG-01～06｜第八组集中独立审查记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 审查范围：Knowledge-Index 顺序50–57：CTX-07、CTX-08、RAG-01～RAG-06。
- 审查基线：分支 `fde-kb-v1-stage2-review-20261203` commit `9e0df955b012a5191c6332f2744257bdbb3c256c`。三名独立 Codex 子代理直接读取原文；blob SHA 见逐篇记录。未先看他人结论，未修改仓库或运行代码。
- 动态来源核验：OpenAI Evals API/dashboard 停用日为 2026-11-30，官方迁移指南已确认；ITU-T F.748.52（2025-03）当前状态 In force，ITU 官方目录已核；向量库 ANN 过滤语义、pgvector 特性、混合检索 API 会随具体版本变更，按实施平台官方文档核验。
- 来源：[OpenAI Evals migration](https://developers.openai.com/api/docs/guides/evals)、[ITU-T F.748.52](https://www.itu.int/rec/T-REC-F.748.52-202503-I/en)、[pgvector](https://github.com/pgvector/pgvector)、[Azure AI Search hybrid queries](https://learn.microsoft.com/en-us/azure/search/hybrid-search-how-to-query)、[RRF ranking](https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking)、[OWASP Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)。

## 逐篇独立审查结果

### CTX-07｜提示注入防御

- 路径：`ideas/Position/FDE/knowledge/CTX/CTX-07.md`
- 原文 blob SHA：`baf50802fe2d704b4a7fcba31438f28115df52a0`
- 三角色均未发现需分级问题。「优先控制」将服务端授权、最小权限、人工审批和输出校验置于提示过滤之前；Agent/RAG 风险覆盖工具输出、缓存租户隔离、SSRF/路径遍历/记忆污染；工具每次调用须后端重新授权；事件响应包含停用工具、撤销凭据、调查和回归。与 OWASP 纵深防御方向一致。未对客户系统开展红队演练。

### CTX-08｜Prompt 版本与实验

- 路径：`ideas/Position/FDE/knowledge/CTX/CTX-08.md`
- 原文 blob SHA：`d770a0462a73eb7864e8a14e070b45eb72d7cd5c`
- 三角色均未发现需分级问题。版本化、独立保留集、受控对照、分层评分、护栏优先、灰度与回滚顺序合理；YAML 为示意且标未运行，练习未把小样本或同时改多个组件当作可发布证据。
- 动态事实：旧 OpenAI Evals API/dashboard 已于 2026-11-30 停用，官方页面包含迁移路径；审查日核验日期准确。评测平台工具生命周期仍需实时核对。

### RAG-01｜RAG 架构

- 路径：`ideas/Position/FDE/knowledge/RAG/RAG-01.md`
- 原文 blob SHA：`01952194fe6cf854877bbe9de2386d1cb8d58983`
- 三角色均未发现需分级问题。离线索引和在线问答清楚区分；权限在检索前/检索中强制过滤，输出端验证来源 ID/可见权限/证据支持；LLM 不承担认证、授权或业务写入；指标覆盖新鲜度、删除传播和权限违规。ITU-T F.748.52（03/2025）官方目录审查时仍为 In force。

### RAG-02｜文档解析

- 路径：`ideas/Position/FDE/knowledge/RAG/RAG-02.md`
- 原文 blob SHA：`2ba6e58cb70a85a270c8a702d39af57063d62b50`
- 三角色均未发现需分级问题。解析、OCR、表格结构、低置信隔离、文件/网络/资源限制和重处理流程完整；权限/删除要传播到派生文本、OCR和索引；OCR置信度未误写为事实正确性。练习答案将错料号/单位送回原图人工核验。

### RAG-03｜Chunking

- 路径：`ideas/Position/FDE/knowledge/RAG/RAG-03.md`
- 原文 blob SHA：`01c206254d11cd277eff998639b428ae7453ea91`
- 三角色均未发现需分级问题。切块方式、父子关系、单位/例外/来源/ACL/版本元数据和分块评估清楚；要求固定其他组件后比较端到端指标，不把块长或 overlap 说成通用最优值。

### RAG-04｜Embedding

- 路径：`ideas/Position/FDE/knowledge/RAG/RAG-04.md`
- 原文 blob SHA：`6f05d22b98cfaf4d57783e7e62bcaa73116ed9e4`
- 三角色均未发现需分级问题。相似度不是概率、事实或授权判断；精确标识符走精确检索；更换模型需全量重嵌入/独立索引评估/可回滚切换，不混用向量空间。维度、许可、价格和数据策略留给具体产品核验。

### RAG-05｜向量检索

- 路径：`ideas/Position/FDE/knowledge/RAG/RAG-05.md`
- 原文 blob SHA：`90ac003468657bac5a58e89f0cfbda0ea9218b28`
- 三角色均未发现需分级问题。ENN/ANN 召回与资源取舍有说明；检索路径要求服务端 ACL；后置过滤泄露/召回损失风险有提示，要求按引擎语义验证；评测包含高选择性权限过滤；伪 SQL 明确为概念示例、未运行。pgvector ANN 与过滤后的召回不足等边界提示符合官方文档。

### RAG-06｜关键词与混合检索

- 路径：`ideas/Position/FDE/knowledge/RAG/RAG-06.md`
- 原文 blob SHA：`a9641294a90e489bf95613a50cae7b6499e2a3a3`
- 三角色均未发现需分级问题。语义与精确实体/日期/状态/权限检索职责清晰；RRF、标定分数加权与 reranker 有区分，reranker 无法补回未召回内容；评测覆盖否定、数字、单位和越权子集。融合和过滤参数需按具体搜索引擎核验。

## 汇总与复验状态

- Blocker：0；Major：0；Minor：0；Suggestion：0。八篇均无需修订或复验，三位独立审查结论一致。
- 未连接企业语料、向量库、搜索引擎、解析器、ACL/租户系统或模型；未运行伪 SQL、评测/性能试验，也未开展客户系统红队。模型/RAG质量实测不在本报告结论中。
- 八篇文章仍为 Draft，Owner Accepted 未改变。
