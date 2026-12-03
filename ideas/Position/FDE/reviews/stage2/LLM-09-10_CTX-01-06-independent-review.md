# LLM-09～10、CTX-01～06｜第七组集中独立审查记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 审查范围：Knowledge-Index 顺序42–49：LLM-09、LLM-10、CTX-01～CTX-06。
- 审查基线：分支 `fde-kb-v1-stage2-review-20261203` commit `7d11a83e4e7839ccd9e2e276400019c2dee77592`。三名独立 Codex 子代理直接读取原文，未先看其他角色结论；只读，不改仓库、不运行代码。
- 动态来源核验：供应商 API 重试行为、Retry-After、SDK 默认重试、数据保留与 schema 支持会变，已对照 OpenAI 官方错误码、rate limit、prompt engineering、structured output、data controls 等入口；正文要求按目标 API/SDK 版本和合同核验，没有硬编码模型价格/能力。
- 来源：[API errors](https://developers.openai.com/api/docs/guides/error-codes)、[rate limits](https://developers.openai.com/api/docs/guides/rate-limits)、[prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering)、[Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)、[Your data](https://platform.openai.com/docs/guides/your-data)。

## 逐篇独立审查结果

### LLM-09｜模型成本与延迟

- 路径：`ideas/Position/FDE/knowledge/LLM/LLM-09.md`
- 原文 blob SHA：`783d8ad295edea56324faa5c7c923faa7181091b`
- 三角色均未发现需分级问题。全链路成本按成功任务核算，延迟含 P50/P95/P99，优化需要相同评测集与负载且设质量门槛和回滚；费用/usage 页面须当期核验。

### LLM-10｜模型 API 集成

- 路径：`ideas/Position/FDE/knowledge/LLM/LLM-10.md`
- 原文 blob SHA：`785378c756faa29bd48a7fd94403c8493733ee2d`
- 学习者/编辑、资深 FDE/交付：未发现需分级问题；超时、有限指数退避、幂等键、流式部分输出和 SAP 副作用边界总体清楚。
- AI/软件/安全发现：
  - **Minor｜应用重试与 SDK 自动重试预算未连接**。「超时、重试和幂等」要求有限指数退避和遵守 `Retry-After`，但没有说明 SDK 可能自身重试部分 429/503；应用再包一层可能放大请求量、等待时间和重复费用。官方重试策略还建议无 Retry-After 时加入随机抖动。建议要求核对锁定 SDK 版本的重试配置、限制总尝试/总时限预算，避免多层重复退避。
- 汇总处理决定：采纳为 Minor，补充 total retry budget、SDK行为核验与抖动边界。来源核验：需要，官方错误码/限流文档已查。

### CTX-01｜指令与消息角色

- 路径：`ideas/Position/FDE/knowledge/CTX/CTX-01.md`
- 原文 blob SHA：`e256f0761f9bd8226e9e0f3e58b71bfd0796ad21`
- 学习者/编辑、资深 FDE/交付：未发现需分级问题；消息角色差异、可信/不可信内容和服务端授权边界清楚。
- AI/软件/安全发现：
  - **Suggestion｜“角色逃逸”表述可区分消息边界与内容级注入**。「构造与版本化」称结构化消息对象可避免字符串拼接导致的“角色逃逸”。结构化 API 有助于保留消息边界；把用户文本放进内容字段本身通常不会更改 role，但不安全序列化控制格式或内容级提示注入仍有风险。建议改成：正确序列化可避免角色/控制标记边界被破坏，但结构化消息不防止内容级提示注入，仍须把用户/检索内容视为不可信并由服务端授权。
- 汇总处理决定：采纳为 Suggestion，修订概念描述而保留原安全要求。官方来源核验：需，官方消息角色和 Prompt injection 指引已查。

### CTX-02｜Few-shot 与示例

- 路径：`ideas/Position/FDE/knowledge/CTX/CTX-02.md`
- 原文 blob SHA：`0af5a74f20e02d0be79208f779102bc1574dd932`
- 三角色均未发现需分级问题。示例选择、脱敏、测试集隔离和对照实验有教学闭环，few-shot 不被误说成参数训练、实时知识或工具权限。

### CTX-03｜任务拆解

- 路径：`ideas/Position/FDE/knowledge/CTX/CTX-03.md`
- 原文 blob SHA：`c77ed0eafc49350a7ac8d67274a37b2c94342206`
- 三角色均未发现需分级问题。拆解步骤涵盖输入/输出、事实源、权限、停止/超时和人工升级；高风险写动作交审批，错误传播和幂等恢复与练习/验收匹配。

### CTX-04｜上下文组装

- 路径：`ideas/Position/FDE/knowledge/CTX/CTX-04.md`
- 原文 blob SHA：`33ab00ce95afd48cee61a5ef199b132709e5d562`
- 三角色均未发现需分级问题。授权后检索、租户/来源/时效信息、低信任内容隔离、冲突升级、摘要回源和预算边界齐全；无权材料不应只因“只给模型看”而传入模型。

### CTX-05｜记忆与摘要

- 路径：`ideas/Position/FDE/knowledge/CTX/CTX-05.md`
- 原文 blob SHA：`c1827a3cbe9812c6cc3ea318e164c81792d53a64`
- 三角色均未发现需分级问题。会话历史与持久记忆区分正确；记忆写入有目的、来源、权限、生命周期、纠错/删除和派生索引清理；保留义务留给组织政策、合同及适用规则核实。

### CTX-06｜输出约束

- 路径：`ideas/Position/FDE/knowledge/CTX/CTX-06.md`
- 原文 blob SHA：`5cd1f04f432485d1f0a7ffe20f3a930ddfb950c0`
- 学习者/编辑、资深 FDE/交付：未发现需分级问题；完成/拒绝/截断、schema、业务、权限与证据校验层次清楚，练习提醒合法 JSON 仍可因权限失败而拒绝。
- AI/软件/安全发现：
  - **Minor｜安全升级不应只由模型输出标志触发**。「企业案例」把 `escalated=true` 与创建人工审核任务相连，未说明独立确定的安全规则/后端策略也会捕获漏标场景。模型可能漏检，若升级完全依赖该字段，停机风险可能未进入人工队列。建议把模型标记限定为建议；确定性后端策略基于检测到的安全事件/政策条件独立判定升级，模型通过校验后只可辅助创建任务。
- 汇总处理决定：采纳为 Minor，明确模型标记不可作为唯一安全触发源。

## 汇总与修订前状态

- Blocker：0；Major：0；Minor：2（LLM-10、CTX-06）；Suggestion：1（CTX-01）。
- 三角色之间没有严重度分歧；首轮独立记录已先于文章修订完成。动态 API 行为要求实施时核对当前目标模型/SDK文档和配置。
- 未调用供应商 API、未对模型做计费/性能试验，也未接入真实租户、记忆存储或 SAP。文章保持 Draft，Owner Accepted 未改变。


## 修订与复验记录（2026-12-03）

| 文章 | 最终修订提交 SHA | 最终 blob SHA | 独立复验角色与证据 | 结果 |
|---|---|---|---|---|
| LLM-10 | `843247629eee3a3349f0501fba6a9279a720d6c4` | `b61fd925bcce776fe6c66b97c2b342bbf9d75222` | 学习者/编辑、资深 FDE/交付、AI/软件/安全；随机抖动，指定单一重试责任层；SDK重试计入总尝试预算，应用层负责时仅在SDK支持才关闭或设为单次，必要双层重试合并次数与deadline | 首轮 Minor 关闭；复验 Suggestion 关闭；通过，无新问题 |
| CTX-01 | `6e0fd1e5b944d5e280bca029475132a6045881e5` | `793a4cc42916b43fe16bd1d32978a3f4ad8285b1` | 学习者/编辑、资深 FDE/交付、AI/软件/安全；结构化消息正确序列化维护消息边界，但不防内容级提示注入；外部内容仍不可信，工具授权由服务端实施 | Suggestion 关闭；通过 |
| CTX-06 | `598a457493c3078d5cc53c21b735d33dba36daf8` | `e7d2a62165c4d2f22a1f7b109810de8316f27953` | 学习者/编辑、资深 FDE/交付、AI/软件/安全；停机风险由确定性后端规则或获批安全检测流程独立判断/创建人工审核；模型字段仅辅助，不是唯一触发器 | Minor 关闭；通过 |

- 初审计数：Blocker 0、Major 0、Minor 2、Suggestion 1；复验新增 Suggestion 1。全部已关闭，最终未解决问题0。
- LLM-10、CTX-01、CTX-06 的最终文章已从当前分支回读；其余五篇原文未改。未调用模型 API 或真实数据服务。所有条目仍为 Draft，Owner Accepted 未改变。
