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
