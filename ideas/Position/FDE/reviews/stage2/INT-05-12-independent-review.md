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
