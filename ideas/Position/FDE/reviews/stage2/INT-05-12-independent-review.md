# INT-05～12｜独立审查首轮记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 仓库：VJ-VickWeijie/IdeaLab
- 工作分支：fde-kb-v1-stage2-review-20261203
- 审查基线：83f934e64919e2f6e7d86ba502885f3fabb71fe1
- 审查范围：Knowledge-Index 顺序中的 INT-05～12，共 8 篇。
- 方法：学习者/编辑、资深 FDE/交付、AI/软件/安全三位审查者分别从 GitHub 读取原文并提交独立结论；首轮意见完成前未共享。审查者未修改文件、未运行示例/代码/系统。
- 标准：按项目规范及已有 Blocker/Major/Minor/Suggestion 分类。文章仍为 Draft，不代表 Owner Accepted。
- 汇总：INT-08 有 1 项版本范围/学习目标 Minor（学习者、交付）；技术审查者认为当前内容适用其引用的旧版、列 Suggestion，分歧保留；INT-12 有 1 项 Minor（技术审查者）；INT-05～07、INT-09～11 通过。另学习者提出全组过程状态 Suggestion：八篇文末均有“独立审查未开始”类句子，容易过时；另两角色未报告，主审采纳为一致性清理。

## 发现

### INT-08｜MCP面试｜Minor：版本提示不足以界定生命周期学习目标

- 文件：ideas/Position/FDE/knowledge/INT/INT-08.md
- 原文 blob：51def38e5ad2b4f9147e2cb24308c99351ef05bb
- 位置：「学习目标与前置知识」承诺描述“初始化/能力协商和请求生命周期”；内容仅较笼统地提到能力发现、断连、版本兼容；参考资料固定为 MCP 2025-06-18。
- 独立意见：学习者/编辑与 FDE/交付均评为 Minor：目标未在正文、练习、验收形成版本化闭环，面向当前面试容易把旧握手泛化。技术/安全审查者认为明确所引版本后，旧握手内容仍可作为旧版知识，评为 Suggestion：应补现代与旧版差异。保留分歧；主审按面试学习目标未界定协议年代、且引用明确旧版却不提醒其适用范围，采纳 Minor。
- 来源核验：MCP 2025-06-18 生命周期规范含 initialize/operation/shutdown 握手；2026-07-28 及之后为现代无状态请求，每个请求带版本/能力元数据，Server 支持 server/discover；旧版 initialize 属兼容行为。来源：[MCP 2025-06-18 Lifecycle](https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle)、[MCP 2026-07-28 Versioning and Compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)、[MCP 2026-07-28 Changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。
- 影响：候选人可能回答过时的连接级初始化为当前协议通用生命周期，或无法解释现代请求元数据/能力发现流程。
- 修复建议：明确旧版 initialize 握手与现代逐请求版本/能力元数据和 server/discover 的差异；将该差异加入学习目标、练习答案、自检和参考资料。保留 2025-06-18 来源并标注为旧版适用范围。
- 决定：修订并复验。

### INT-12｜SAP集成面试｜Minor：读调用安全重试过度概括

- 文件：ideas/Position/FDE/knowledge/INT/INT-12.md
- 原文 blob：b0b33acf2cda0d96c88c0040c3ba89c857726b6f
- 位置：「4. 可靠性和数据一致性」：“读操作可安全重试但需有限退避”。
- 独立意见：AI/软件/安全审查者评为 Minor；其他两位通过，无同项发现。
- 依据：重试安全取决于接口语义与副作用，而不是“读操作”这个名称。HTTP Safe/Idempotent 语义只适用于按方法定义及实际服务契约符合语义的请求；SAP RFC/BAPI/API 也需看目标接口契约。文章其他位置已要求目标版本和发布契约核验。来源：[RFC 9110 §9.2.1、§9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.1)、[SAP Help Portal RFC Interface](https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_752/753088fc00704d0a80e7fbd6803c8adb/4889653184b84e6fe10000000a421937.html)。
- 影响：针对名字上像“读取”的副作用调用无条件重试，可能重复动作或放大下游负载。
- 修复建议：仅对接口契约确认无副作用且允许重复的读操作进行有限次数、退避和总时限重试；未知执行结果按目标接口契约查状态/对账，不能仅依据读写命名。
- 决定：修订并复验。

### INT-05～12｜Suggestion：过时的审查过程状态句

- 八篇在「自检与验收标准」均含“独立审查尚未开始/未开始”类过程句。
- 学习者/编辑提出跨篇 Suggestion；FDE/交付与技术/安全审查者未报告此点。基于其在审查继续后不再准确且不属于稳定学习内容，主审采纳为 Suggestion；不改变验收状态。
- 决定：修订移除过程句，保留真正有助于透明的“未运行/未部署/未评测”等验证边界。实时审查情况由 Knowledge-Index 和审查报告记录。

## 逐篇独立结论

### INT-05｜LLM 原理面试

- 原文 blob：cdbafa58092ad3d94651b22770a52fbf072cf311
- 学习者/编辑：Pass。训练/推理、采样、Transformer 与未公开产品实现边界说法谨慎。
- FDE/交付：Pass。候选答案不夸大机制或声称未验证产品内部细节。
- 技术/安全：Pass。训练、推理、token、上下文和采样解释有适当限定。
- 发现：无。无需修订。

### INT-06｜RAG 系统设计面试

- 原文 blob：703c6a4b928614d5a897736669c6c70ed527fc24
- 学习者/编辑：Pass。由需求到流水线、评估与运维的答题结构清楚，练习/验收覆盖一致。
- FDE/交付：Pass。权限、引用、撤回和无答案测试适合交付场景。
- 技术/安全：Pass。ACL、注入、拒答、追踪与回滚界限合理。
- 发现：无。无需修订。

### INT-07｜Agent 系统设计面试

- 原文 blob：c79f98c06fb56aaf791c46a12e01c2c7428869da
- 学习者/编辑：Pass。工作流与 Agent 选择、预算和审批题目/答案闭环。
- FDE/交付：Pass。优先有限工作流、最小权限和可观察的业务边界。
- 技术/安全：Pass。服务端授权、停止条件、幂等和人工审批清楚。
- 发现：无。无需修订。

### INT-08｜MCP 面试

- 原文 blob：51def38e5ad2b4f9147e2cb24308c99351ef05bb
- 学习者/编辑：Minor，见上文。
- FDE/交付：Minor，见上文。
- 技术/安全：Suggestion，认为旧版流程在所引版本范围内成立，但建议明确现代/旧版差异。
- 决定：修订。未解决风险：待复验。

### INT-09｜AI 安全面试

- 原文 blob：c32331bb22017f30fdfa32d69e46ca0d41b99d37
- 学习者/编辑：Pass。信任边界、提示注入和练习答案完整。
- FDE/交付：Pass。使用合成案例，强调后端权限和事件响应。
- 技术/安全：Pass。包含输出校验、最小权限和纵深控制。
- 发现：无。无需修订。

### INT-10｜AI 评测面试

- 原文 blob：274067fa5abeab0ab59f4adac72f896365b4e52c
- 学习者/编辑：Pass。指标、切分、judge 偏差、安全门槛结构连贯。
- FDE/交付：Pass。合成 100 例被明确说明不是充分统计评估。
- 技术/安全：Pass。样本口径清晰，不用 LLM judge 作为唯一安全门槛。
- 发现：无。无需修订。

### INT-11｜企业 AI 部署面试

- 原文 blob：29f1d51c53a4e68ec6f5523a4096404a43c50345
- 学习者/编辑：Pass。平台选型由责任/预算/数据驻留和场景推导。
- FDE/交付：Pass。故障降级、容量、秘密和恢复方案可追问。
- 技术/安全：Pass。未发现不准确的部署或安全断言。
- 发现：无。无需修订。

### INT-12｜SAP 集成面试

- 原文 blob：b0b33acf2cda0d96c88c0040c3ba89c857726b6f
- 学习者/编辑：Pass。产品版本与发布契约核验要求清楚。
- FDE/交付：Pass。接口比较、超时未知、幂等、权限和对账真实可执行。
- 技术/安全：Minor，见上文。其他 SAP 集成内容通过。
- 决定：修订。未解决风险：待复验。

## 首轮统计

| 严重度 | 数量 |
|---|---:|
| Blocker | 0 |
| Major | 0 |
| Minor | 2 |
| Suggestion | 1 |

首轮审查完成 8/8。INT-08、INT-12 待修订复验；八篇过程状态句待清理。Owner Accepted 原值保持 0。


## 修订与复验记录（首轮之后追加）

### INT-08｜MCP生命周期版本化

- 修订提交：`b783a2b07d52fe7a4940b0853a8201f6d268d8da`
- 最终 blob SHA：`ef844e9ffb69ae011690f926d29c8ea5a81c1fbd`
- 变更：学习目标按目标协议版本表述；面试设计流程和练习明确区分 2025-06-18 等旧版 initialize/initialized 握手与 2026-07-28 及之后的现代无状态流程（逐请求版本/能力元数据、server/discover）；验收标准要求能辨析两者；更新相应规范链接。
- 主代理提交后回读；学习者/编辑、技术/安全及交付角色均从最终 blob 复验。2026-12-03 复验通过；与两版 MCP 官方规范相符。无剩余问题。

### INT-12｜SAP重试边界与引用

- 首次修订提交：`68e8a08834c1ce98461c99ee55014f0a131d2dd6`
- 引用精化提交：`63ba22a76da2572d097e69f52613933509ba2acb`
- 最终 blob SHA：`ede0e8800fa32992d76cc695d789454ac247d8ee`
- 变更：将重试限定在接口契约确认无副作用且允许重复的读调用，要求有限次数/退避/总时限；未知结果按契约查询状态或对账。练习第 2 题重复该条件。将 RFC 9110 §9.2.1 与 §9.2.2 分别链接，并标注其仅规定 HTTP 方法语义，不直接决定 SAP RFC/BAPI 是否可重试。
- 主代理逐次提交后回读；学习者/编辑、技术/安全及交付角色复验正文/练习。引用精化由技术与交付角色按最新 blob 再次复验，2026-12-03 通过。首轮 Minor 及练习闭环问题已关闭；无剩余风险。

### INT-05～12｜移除过时审查状态句

| 文件 | 修订提交 | 当前 blob SHA | 复验结果 |
|---|---|---|---|
| INT-05 | `300939872acc53454f243bd638796d8c2400092d` | `e8eff294c53b795a5efe153b573d79695f8dd251` | 状态句已删；保留未调用模型/未跑基准说明 |
| INT-06 | `8089db54bbf22a35a995a2c0024198960159fb1c` | `cbed558896b094fb2f7792776ecbf4abab1ca767` | 状态句已删；保留未部署/未运行 RAG 说明 |
| INT-07 | `6351c316291d160a713de354665ef7e607028670` | `9952dfeba3a1be8ba36aef4b52b516797d149c98` | 状态句已删；保留未部署 Agent 说明 |
| INT-08 | 与版本化修订同上 | `ef844e9ffb69ae011690f926d29c8ea5a81c1fbd` | 状态句已删；保留未运行 MCP Server 说明 |
| INT-09 | `358a65af343b06eb487483a81d0548294dcc6dcb` | `d62f3b5ecc629bbcee0fc58d3affcfa5cf0100ab` | 状态句已删；保留未做真实渗透测试说明 |
| INT-10 | `da3bcb31e2b1cb30a1741a7f4560ac96b1ca722e` | `e1425512dc4e1c1fdf99694589dd8ae55d129410` | 状态句已删；保留未运行模型评测说明 |
| INT-11 | `3543a93b81bc3b4a4510db8a33049f36557996e0` | `ff8ac66c8efd199ca9abca2cb968c59f481318e6` | 状态句已删；保留未部署服务说明 |
| INT-12 | 与重试修订同上 | `ede0e8800fa32992d76cc695d789454ac247d8ee` | 状态句已删；保留未连接 SAP 说明 |

学习者/编辑、技术/安全与交付审查者对上述最终稿确认状态句移除正确，真实性和未运行/未部署边界均保留；没有改变文章验收状态。

### 最终处置

本组 8 篇均首轮独立审查完成；INT-08 与 INT-12 已修订并复验，INT-05～12 的过时过程状态 Suggestion 已清理。所有文章无未解决审查发现。内容仍为 Draft，Owner Accepted 保持 0；未运行模型、MCP、SAP 或实际系统。


## 修订与复验记录（首轮之后追加）

### INT-08｜MCP版本化生命周期

- 修订提交：`b783a2b07d52fe7a4940b0853a8201f6d268d8da`
- 最终 blob SHA：`ef844e9ffb69ae011690f926d29c8ea5a81c1fbd`
- 学习目标改为按目标协议版本解释生命周期；面试流程、练习/答案和验收标准区分 2025-06-18 等旧版 initialize/initialized 握手，以及 2026-07-28 及之后逐请求版本/能力元数据、server/discover 的无状态流程。
- 学习者/编辑、技术/安全和 FDE/交付审查角色从最终 blob 复验通过。核对来源：[MCP 2025-06-18 Lifecycle](https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle)、[MCP 2026-07-28 Versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)。无未解决问题。

### INT-12｜SAP接口重试边界与来源

- 主要修订提交：`68e8a08834c1ce98461c99ee55014f0a131d2dd6`
- 来源精化提交：`63ba22a76da2572d097e69f52613933509ba2acb`
- 最终 blob SHA：`ede0e8800fa32992d76cc695d789454ac247d8ee`
- 正文/练习限定：仅对经接口契约确认无副作用且允许重复的读调用有限退避重试；未知结果依接口契约查询或对账，不凭“读操作”名称推断可重试。RFC 9110 §9.2.1 与 §9.2.2 已分开链接，并说明其定义 HTTP 方法语义，不直接定义 SAP RFC/BAPI 行为。
- 学习者/编辑、技术/安全和 FDE/交付角色复验重试正文与练习通过；技术及交付角色后续复核章节链接与来源范围，均通过。依据：[RFC 9110 §9.2.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.1)、[§9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)。无未解决问题。

### INT-05～12｜过程状态清理

已逐篇单独提交并回读，删去文末“独立审查未开始/尚未开始”过程状态，保留真实的未运行模型、未部署服务、未连接 SAP、未开展渗透或评测等范围声明。最终 blob 与提交记录见上方状态表。三位审查角色对最终稿抽查/复验确认：状态语句清理不损失教学与验证边界，所有稿件通过。

### 最终处置汇总

| 文章 | 首轮发现 | 修订 | 最终复验 | 未解决问题 |
|---|---|---:|---|---|
| INT-05 | Pass，状态句 Suggestion | 是（删除过程状态） | 通过 | 无 |
| INT-06 | Pass，状态句 Suggestion | 是（删除过程状态） | 通过 | 无 |
| INT-07 | Pass，状态句 Suggestion | 是（删除过程状态） | 通过 | 无 |
| INT-08 | Minor；状态句 Suggestion | 是 | 通过，三角色复验 | 无 |
| INT-09 | Pass，状态句 Suggestion | 是（删除过程状态） | 通过 | 无 |
| INT-10 | Pass，状态句 Suggestion | 是（删除过程状态） | 通过 | 无 |
| INT-11 | Pass，状态句 Suggestion | 是（删除过程状态） | 通过 | 无 |
| INT-12 | Minor；状态句 Suggestion | 是 | 通过，三角色复验及链接复核 | 无 |

本组独立审查 8/8 完成；修订发现均关闭；正文仍为 Draft，Owner Accepted 未改变；未运行模型、SAP 或其他实际系统。
