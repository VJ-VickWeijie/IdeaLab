# RAG-07～12、AGT-01～02｜独立审查首轮记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 仓库：`VJ-VickWeijie/IdeaLab`
- 工作分支：`fde-kb-v1-stage2-review-20261203`
- 审查基线提交：`d7f320edae08a8a57b91135ccf7146c555313d56`
- 范围：Knowledge-Index 顺序中的 RAG-07～12、AGT-01～02，共 8 篇。
- 方法：学习者/编辑、资深 FDE/交付、AI/软件/安全三位审查者各自读取原文后独立提交意见；首轮未共享结论。审查者未修改文章、索引或报告，未执行代码、SQL、模型或平台测试。
- 标准：沿用仓库现有项目规范及审查严重度 Blocker、Major、Minor、Suggestion。文章仍为 Draft；本审查不代表 Owner Accepted。
- 汇总：审查者共提出 1 项 Major（RAG-10），另两位审查者对同一位置无发现；经 RFC 核验，主审采纳 Major。修订决定：RAG-10 必须修订；其余 7 篇无需修订。修订和独立复验将在本报告后续追加。

## 审查意见分歧及证据

### RAG-10｜增量更新：迟到事件版本比较

- 文章原始 blob：`fbf1d9cb12a123ffba9f6fb32f44dc6e0333686b`
- 位置：「幂等、顺序与并发」——“通过比较源系统单调版本、ETag 或受信任时间识别并拒绝迟到旧事件”。
- 技术/安全审查意见：**Major**。普通 HTTP ETag 是不透明的表示验证器，不能按字典序或数值大小推断新旧。若实现者将其当作可排序版本，迟到的旧内容可能覆盖新状态；若旧权限状态一并恢复，可能使已撤权资料重新暴露。
- 其他独立意见：学习者/编辑与交付审查者均未报告此项，认为文章整体通过。该分歧保留记录；主审不以票数决定，按规范证据采纳技术审查结论。
- 事实核验：IETF RFC 9110（2022-06，Standards Track）§8.8.3 将 ETag 定义为 opaque validator，并规定比较语义；它不是一般意义上的有序版本号。来源：[RFC 9110 §8.8.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.8.3)。
- 影响：错误排序可能破坏事件顺序保证、使过时内容复活，并在源事件包含 ACL 时扩大为权限泄露。
- 修复建议：只依据源系统明确保证单调的序号/版本号排序；ETag 仅用于相等性/表示变更校验。若无有序版本，应重新读取权威最新状态或按对象串行更新；撤权 tombstone 必须优先并且不可被迟到事件解除。
- 决定：修订 RAG-10；提交后按新 blob SHA 回读，并由未参与写作的技术/交付审查者复验。

## 逐篇首轮结论

### RAG-07｜Reranking

- 文件：`ideas/Position/FDE/knowledge/RAG/RAG-07.md`
- 原文 blob：`85a5b4507230ae78c207a491d0598be5e628d499`
- 学习者/编辑：Pass。结构从重排作用、流程到评测，练习与验收相互对应；解释了 reranker 不能找回首轮漏召回证据，也未将分数称为概率。
- FDE/交付：Pass。企业流程先执行身份、租户、ACL 和有效期过滤，明确不因 top-k 需求放宽权限。
- 技术/安全：Pass。评测覆盖召回、端到端、延迟/成本及注入；未发现需要修订的问题。
- 发现：无。无需修订。模型分数语义、语言和 token 限制按具体模型及版本实施前核实。

### RAG-08｜元数据与权限

- 文件：`ideas/Position/FDE/knowledge/RAG/RAG-08.md`
- 原文 blob：`90b9a3bf5e4e4759f8717f86f339faf21f9580f4`
- 学习者/编辑：Pass。数据层级、ACL 继承、字段可信来源、生命周期和练习/验收一致。
- FDE/交付：Pass。权限失败默认拒绝，撤权先阻断再清理索引、缓存和派生数据。
- 技术/安全：Pass。强调授权在模型上下文之前实施，并覆盖多租户、缓存、日志和审计。
- 发现：无。无需修订。Azure 等平台的过滤阶段、预览/API 版本和删除语义依服务及版本变化，文章要求部署前核对官方资料并实测。

### RAG-09｜引用与拒答

- 文件：`ideas/Position/FDE/knowledge/RAG/RAG-09.md`
- 原文 blob：`c01310a2fb811a8a3c4a7acd759c644c77895e6b`
- 学习者/编辑：Pass。按证据链逐项校验引用与主张，练习和验收涵盖实时信息不足。
- FDE/交付：Pass。区分无证据、歧义、冲突、过期、无权限和实时数据缺失，并给出安全的下一步。
- 技术/安全：Pass。引用映射由应用层负责；权限拒绝不得泄露未授权文档存在性或片段。
- 发现：无。无需修订。具体模型/API 的 citation schema 按选定版本核实。

### RAG-10｜增量更新

- 文件：`ideas/Position/FDE/knowledge/RAG/RAG-10.md`
- 原文 blob：`fbf1d9cb12a123ffba9f6fb32f44dc6e0333686b`
- 学习者/编辑：整体 Pass；未指出 ETag 顺序语义问题。
- FDE/交付：Pass。覆盖幂等与乱序、staging/切换、删除旧 chunk、撤权先阻断、对账和回滚；未承诺通用 SLA。
- 技术/安全：Major，见上文。其余架构内容 Pass。
- 修订决定：是。版本比较建议把不透明 ETag 当作可排序事件版本，需按 RFC 9110 §8.8.3 修正。
- 未解决风险：修订和复验待完成。

### RAG-11｜RAG评测

- 文件：`ideas/Position/FDE/knowledge/RAG/RAG-11.md`
- 原文 blob：`2d425e0930e297afebeb9e6fdea309509dc45dff`
- 学习者/编辑：Pass。数据集设计、指标、评估流程和练习构成可跟随的学习路径。
- FDE/交付：Pass。覆盖身份/ACL、语料快照、安全门槛和运营指标。
- 技术/安全：Pass。指出 LLM judge 需人工校准，安全问题不能被平均分抵消。
- 发现：无。无需修订。本文只定义评估计划，本次未运行评测。

### RAG-12｜知识库综合项目

- 文件：`ideas/Position/FDE/knowledge/RAG/RAG-12.md`
- 原文 blob：`3966f52b70ea9dbc3ba02f4452ca7716edefc79e`
- 学习者/编辑：Pass。目标、项目步骤、交付物、练习及验收形成闭环。
- FDE/交付：Pass。范围限定为合成/获批脱敏只读 PoC；写入、生产权限和未批准资料明确排除，并有故障与回滚安排。
- 技术/安全：Pass。权限与安全测试作为门槛；未发现管线顺序或权限边界缺陷。
- 发现：无。无需修订。IAM、法规和供应商合同须按实际组织重新审查；本文不等于生产批准。

### AGT-01｜Agent与Workflow

- 文件：`ideas/Position/FDE/knowledge/AGT/AGT-01.md`
- 原文 blob：`43a3862e01280af3e977fc1e3d1d36e2e126982d`
- 学习者/编辑：Pass。区分 Workflow、Agent 和中间形态，按任务特征引导选型。
- FDE/交付：Pass。案例维持只读工具和确定性业务计算，高影响动作需独立审批。
- 技术/安全：Pass。身份、参数、预算、停止条件和失败处理由程序强制；工具结果按不可信内容处理。
- 发现：无。无需修订。具体 SDK/API 运行循环语义按当前官方文档核对。

### AGT-02｜Tool Calling

- 文件：`ideas/Position/FDE/knowledge/AGT/AGT-02.md`
- 原文 blob：`ce1be08318b5f329343f2d604cfc201d51e0848c`
- 学习者/编辑：Pass。调用生命周期、schema、错误处理、安全与练习顺序清楚。
- FDE/交付：Pass。服务端逐次授权；写入有幂等、审批、审计和超时后查单策略。
- 技术/安全：Pass。明确模型提出调用不等于已执行或已授权，schema 不替代业务校验；支持部分成功和循环限制。
- 发现：无。无需修订。工具并行、严格 schema 和协议行为依模型/API/SDK 版本；实施时核对官方文档。
- 来源核验：OpenAI 官方 Function Calling 文档（持续更新）说明工具调用可能为零、一或多个，并将严格模式及并行支持限定于相关 API/模型：[OpenAI Function Calling](https://developers.openai.com/api/docs/guides/function-calling)。

## 首轮统计及处理状态

| 严重程度 | 数量 | 处理 |
|---|---:|---|
| Blocker | 0 | — |
| Major | 1 | RAG-10 待修订与复验 |
| Minor | 0 | — |
| Suggestion | 0 | — |

本组 8 篇均完成独立首轮审查；7 篇无需修订，RAG-10 修订后需独立复验。无文章改变验收状态；Owner Accepted 原值保持 0。
