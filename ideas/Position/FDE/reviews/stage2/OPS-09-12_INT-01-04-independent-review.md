# OPS-09～12、INT-01～04｜独立审查首轮记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 仓库：VJ-VickWeijie/IdeaLab
- 工作分支：fde-kb-v1-stage2-review-20261203
- 审查基线：791aaaac86a71de65604fc57b2d5866d67e9457e
- 审查范围：OPS-09～12、INT-01～04，共 8 篇。
- 方法：学习者/编辑、资深 FDE/交付、AI/软件/安全三位审查者分别从 GitHub 读取原文并提交独立结论；首轮结论完成前未共享。审查者未修改文章、索引或报告，未执行代码/基础设施/面试练习。
- 规范：遵循项目规范和 Blocker/Major/Minor/Suggestion 分类。正文保持 Draft，不代表 Owner Accepted。
- 汇总：INT-04 有 1 项 Minor；INT-01～04 有 1 项跨篇 Suggestion（仅学习者/编辑提出，其他两位将四篇评为 Pass）。其余 4 篇 OPS 与 INT-01～03 均通过。意见差异保留。

## 发现

### INT-04｜HTTP与SQL面试｜Minor：401 响应缺少 WWW-Authenticate 要求

- 文件：ideas/Position/FDE/knowledge/INT/INT-04.md
- 原文 blob：31501773f89873a9b3ce44cce80ce12acf815b6e
- 位置：「HTTP/REST必答主题」，将 401 解释为“缺少/无效认证”。
- 独立意见：AI/软件/安全审查者评为 Minor；学习者和交付审查者未提出此项，文章其余部分通过。主审核对规范后采纳。
- 来源：IETF RFC 9110 §15.5.2 规定，生成 401 Unauthorized 响应的服务器必须发送至少一个适用于目标资源的 WWW-Authenticate challenge。[RFC 9110 §15.5.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2)。
- 影响：面试者只复述状态含义时可能遗漏客户端发现/选择认证方案所需的 challenge 响应头，导致协议回答不完整。
- 修复建议：在 401 条目补充 WWW-Authenticate 必须至少出现一个适用 challenge；区分 403 的已认证但拒绝访问情形。
- 决定：修订；提交后复验。

### INT-01～04｜Suggestion：过时的审查过程状态句

- 文件：INT-01、INT-02、INT-03、INT-04。
- 原文 blob：INT-01 `bc5f5b62b26ba57846ca945dd4e17ce3def0d81d`；INT-02 `5b95cf282d5764db051de28474d23280e88f9140`；INT-03 `1a2c5528285f88b260860d28a2f172481be4bdf0`；INT-04 `31501773f89873a9b3ce44cce80ce12acf815b6e`。
- 位置：四篇文末「自检与验收标准」含“独立审查尚未开始/未开始”。
- 独立意见：学习者/编辑提出跨篇 Suggestion，认为该语句是易过时过程状态，不属于稳定教学内容；FDE/交付与技术/安全审查者将各篇按学习内容评为 Pass，未报告此句。意见差异保留。
- 影响：集中审查推进后，这些句子已不准确，会使读者混淆教材内容与实时流程状态；实时审查状态已在 Knowledge-Index 和审查记录中追踪。
- 建议：删掉这些过程状态句，保留实际学习目标/验收条目；审查完成情况由索引和报告记录。
- 决定：主审采纳 Suggestion，在 INT-01～04 做一致性清理并复验。此处不改变文章验收状态。

## 逐篇独立结论

### OPS-09｜容量与限流

- 原文 blob：816d05b09a2e040b948ab12aab9728e162a37ad3
- 学习者/编辑：Pass。吞吐、并发、配额、过载、队列、重试预算及“不绕过 ACL”的练习/验收对应。
- FDE/交付：Pass。容量阈值要求由目标负载和测试确定，不给出可直接上线的默认值。
- 技术/安全：Pass。Little's Law 被限定为平均量关系而非容量承诺，降级和背压有边界。
- 发现：无。无需修订。

### OPS-10｜监控与告警

- 原文 blob：13a0e8755e95abb2b00d7cf81de1645c7a90149c
- 学习者/编辑：Pass。SLI/SLO/SLA、告警 owner/runbook 与题目答案匹配。
- FDE/交付：Pass。覆盖告警责任、升级及监控系统自身故障。
- 技术/安全：Pass。审计事件与可采样遥测区分；告警按用户影响配置。
- 发现：无。无需修订。

### OPS-11｜备份与恢复

- 原文 blob：2c223ac76ef0b57b8ad40da3ce745f96b613bcc3
- 学习者/编辑：Pass。RPO/RTO、隔离恢复、跨系统一致性和演练清楚。
- FDE/交付：Pass。恢复需校验数据、ACL、删除记录并业务批准后切流。
- 技术/安全：Pass。备份成功不等于可恢复；权限删除状态需重放以防数据复活。
- 发现：无。无需修订。具体数据库/对象存储备份能力按版本核验。

### OPS-12｜Kubernetes与部署选型

- 原文 blob：7f4edf3927b8eb74efde4d2de3fc7e6864e52117
- 学习者/编辑：Pass。按团队责任和实际负载选择平台，练习/验收一致。
- FDE/交付：Pass。探针、密钥、平台责任和 AI 上游配额均有涉及。
- 技术/安全：Pass。Deployment/Service/Secret/HPA 与 startup/readiness/liveness 语义准确；官方文档已核对。
- 发现：无。无需修订。企业平台及具体 Kubernetes 版本仍需实施前核验。

### INT-01｜自我介绍与转型故事

- 原文 blob：bc5f5b62b26ba57846ca945dd4e17ce3def0d81d
- 学习者/编辑：Pass（另报告上述过程状态 Suggestion）。合成回答区分示例与个人经历，指标/贡献要求可追问。
- FDE/交付：Pass。要求基于个人证据，不夸大 PoC/生产经历。
- 技术/安全：Pass。经历证据、团队归因和合成数据边界清楚。
- 决定：除删除过时状态句外无需实质修订。

### INT-02｜行为面试 STAR

- 原文 blob：5b95cf282d5764db051de28474d23280e88f9140
- 学习者/编辑：Pass（另报告上述过程状态 Suggestion）。STAR 为组织工具，反思、个人贡献、数据口径和保密边界清楚。
- FDE/交付：Pass。故事具可追问事实和团队责任边界。
- 技术/安全：Pass。未发现鼓励编造数据或泄露雇主资料内容。
- 决定：除删除过时状态句外无需实质修订。

### INT-03｜Python面试

- 原文 blob：1a2c5528285f88b260860d28a2f172481be4bdf0
- 学习者/编辑：Pass（另报告上述过程状态 Suggestion）。主题按概念/场景/陷阱/测试组织，答案与验收对应。
- FDE/交付：Pass。超时/重试/权限等场景可解释且有清楚范围。
- 技术/安全：Pass。可变默认参数、迭代器、协程阻塞等概念准确；示例注明未执行。
- 决定：除删除过时状态句外无需实质修订；按目标 Python 版本核验细节。

### INT-04｜HTTP与SQL面试

- 原文 blob：31501773f89873a9b3ce44cce80ce12acf815b6e
- 学习者/编辑：Pass（另报告上述过程状态 Suggestion）。SQL 连接放大、参数化、NULL、写请求超时与练习匹配。
- FDE/交付：Pass。API 幂等及部分失败题目体现业务边界。
- 技术/安全：Minor，见上文。其余 HTTP 与 SQL 内容 Pass。
- 决定：补充 WWW-Authenticate 规范要求，并清理过时状态句。

## 首轮统计

| 严重度 | 数量 |
|---|---:|
| Blocker | 0 |
| Major | 0 |
| Minor | 1 |
| Suggestion | 1 |

首轮审查完成 8/8。INT-04 待修订与复验；INT-01～04 需清理过时流程句。其余文章无需修订。Owner Accepted 保持原值 0。


## 修订与复验记录（首轮之后追加）

### INT-04｜HTTP 401 challenge

- 修订提交：`efa77ea594e539a8b6883be1074595efcedd3e9c`
- 首次修订后中间 blob SHA：`8175d7553be9824a2d73b3a410f46211a9dab4a4`（随后补充练习后更新为最终 blob）
- 变更：HTTP/REST 主题补充 401 响应须包含适用于目标资源的 WWW-Authenticate challenge；403 描述为请求已理解但拒绝执行，并把权限不足列为常见原因；自检/验收标准同步要求说明 401/403 与 challenge。
- 主代理在提交后回读确认；技术/安全、交付角色从当前分支重新读取并复验；学习者/编辑角色复核验收和可学性。复验日期 2026-12-03。
- 结果：首轮 Minor 已关闭，无新问题。依据：[IETF RFC 9110 §15.5.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2) 与 [§15.5.4](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4)。

### INT-01～03｜删除过时过程状态

各篇均为单篇提交，提交后主代理逐篇回读：

| 文件 | 修订提交 | 最终 blob SHA | 复验结果 |
|---|---|---|---|
| INT-01 | `ac6baef52d0fa7019ec3ba18efad559c4813d16a` | `22292a1663a2fc260781df0f28d8944ed7577b48` | 过时审查状态已删；合成示例、真实性警示及90秒验收保留；通过 |
| INT-02 | `745554be403277a5aaa704fcb373c67eb8eec526` | `e9d006b23da64d7bee70622ae591947e017c3721` | 过时审查状态已删；虚构数据、保密边界及验收保留；通过 |
| INT-03 | `9d99e98b5289300fa980435029984fc0cddcef06` | `5f1ff0a1458bcb8d2f50df2cac2effcc800cd00e` | 过时审查状态已删；未运行代码与 Python 版本核验说明保留；通过 |

- 复验角色：学习者/编辑、AI/软件/安全与 FDE/交付审查者按最终 blob 回读。交付角色报告按 commit SHA 读取时 GitHub API 未解析，随后从指定当前分支读取，返回 blob SHA 与目标一致；技术及学习者也从当前分支确认。
- 结果：跨篇 Suggestion 已关闭；未改文章验收状态。

### 最终处置汇总

| 文章 | 首轮结论 | 是否修订 | 最终复验 | 未解决问题 |
|---|---|---:|---|---|
| OPS-09 | Pass | 否 | 不适用 | 无 |
| OPS-10 | Pass | 否 | 不适用 | 无 |
| OPS-11 | Pass | 否 | 不适用 | 无；目标数据库/存储恢复语义需按版本演练 |
| OPS-12 | Pass | 否 | 不适用 | 无；具体企业 Kubernetes 平台按版本核实 |
| INT-01 | Pass + 跨篇 Suggestion | 是（删除过时状态句） | 通过 | 无 |
| INT-02 | Pass + 跨篇 Suggestion | 是（删除过时状态句） | 通过 | 无 |
| INT-03 | Pass + 跨篇 Suggestion | 是（删除过时状态句） | 通过 | 无 |
| INT-04 | Minor + 跨篇 Suggestion | 是 | 通过，401/403 内容、练习/答案与验收闭环 | 无 |

本组 8 篇审查完成，全部已通过/复验；未运行示例、集群、数据库或真实接口。文章状态仍为 Draft，Owner Accepted 保持 0。


### INT-04｜练习闭环的复验补充

- 学习者/编辑复验在已修正文案后发现练习部分未直接检验 WWW-Authenticate challenge；将此作为一项后续 Minor 记录。该发现发生在首轮报告提交和正文第一轮修订之后，非首轮独立结论。
- 新增练习：给出“401 但无 WWW-Authenticate 响应头”的场景，要求判断缺项；答案要求服务器提供至少一个适用于目标资源的 challenge，并与 403 区别。
- 单篇修订提交：`daffbf853ee157d27f8053e07d560da070d4e9a7`；最终 blob SHA：`9a30bd65c3fdc8a9976c09e426f376cb9547ad07`。主代理提交后回读。
- 技术/安全与 FDE/交付角色各自重新读取最终 blob；复验日期 2026-12-03，均通过。RFC 9110 §15.5.2/§15.5.4 支持正文和答案用语。
- 最终结果：原首轮 Minor、跨篇过程句 Suggestion、练习闭环 Minor 均关闭；无未解决问题。

