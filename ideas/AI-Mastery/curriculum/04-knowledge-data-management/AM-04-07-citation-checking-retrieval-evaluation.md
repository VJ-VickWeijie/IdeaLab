---
id: AM-04-07
title: 引用核查与检索评测
module: "04"
lesson: "07"
prerequisites: [AM-04-06, AM-03-04]
capability_tags: [KNOW, TASK]
reading_minutes: 35
practice_minutes: 60
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: Evaluation of unranked retrieval sets
    url: https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html
    source_version: "Introduction to Information Retrieval online edition; page version not-stated"
    checked_on: 2026-12-07
    source_type: official
  - title: Evaluation of ranked retrieval results
    url: https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html
    source_version: "Introduction to Information Retrieval online edition; page version not-stated"
    checked_on: 2026-12-07
    source_type: official
  - title: Evaluation best practices
    url: https://developers.openai.com/api/docs/guides/evaluation-best-practices
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: Citation formatting
    url: https://developers.openai.com/api/docs/guides/citation-formatting
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: Retrieval
    url: https://developers.openai.com/api/docs/guides/retrieval
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: Migrate from OpenAI Evals
    url: https://developers.openai.com/api/docs/guides/evals
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
---

# AM-04-07｜引用核查与检索评测

> 适用对象：需要判断 RAG “搜对没有、答对没有、引对没有”的学习者　理论阅读：约 35 分钟　个人实操：约 60 分钟
> 能力映射：KNOW、TASK　前置课程：[AM-04-06](AM-04-06-rag-flow-answer-generation.md)、[AM-03-04](../03-tasks-agents/AM-03-04-acceptance-evidence.md)

## 1. 学习目标与前置知识

完成本课后，你应能用小型合成评测集为每个问题标注期望 evidence ID；计算 Precision@K/Recall@K 等基础检索指标；逐条核对引用是否直接支持 claim；把检索失效、引用失配、答案事实错误和答案表达问题分开定位。

先修 [AM-04-06](AM-04-06-rag-flow-answer-generation.md)（RAG 生成）与 [AM-03-04](../03-tasks-agents/AM-03-04-acceptance-evidence.md)（任务拆解/验收）。需要 Windows 和文本编辑器/电子表格；不需模型 API、向量数据库或依赖安装。本课程练习为手工评分，后续真实系统评测需由实际查询/输出日志支撑，不能把示例数字冒充运行结果。

最低验收：提交一份至少三条问题的合成评测表，包含 query、gold evidence、retrieved evidence、retrieval judgment、answer claim、citation judgment、failure stage 和理由；未运行的系统结果留空或标 `not-run`。

## 2. 基本概念与专业术语

- **Evaluation set / benchmark**：带问题、期望证据/答案和判分规则的测试集。必须记录语料版本与标签来源。
- **Gold evidence**：人工判定应支持答案的来源/片段。一个 query 可以有多个充分证据；金标准可能不完整或有歧义。
- **Relevant**：对当前信息需求有帮助。相关性判断取决于问题和语料，不由模型相似度分数自动定义。
- **Precision（精确率）**：检索到的条目中相关条目的比例。
- **Recall（召回率）**：所有已标注相关条目中被检索回来的比例。若 gold 不完整，recall 的解释也不完整。
- **Precision@K / Recall@K**：只看排序结果前 K 个条目的精确率/召回率，回答“实际上下文预算能看到的前 K 条如何”。
- **MRR（Mean Reciprocal Rank）**：对每个 query 取首个相关结果排名倒数，再平均；强调第一个相关证据出现得靠不靠前。
- **Evidence support / citation support**：回答中的某 claim 是否被其标注来源直接支持。这里使用人工逐 claim 判定，不用相似度分数代替。
- **Answer correctness**：回答是否符合已定义参考答案/事实；和引用支持度不同。一条 claim 可以引用相关文本但把数值读错。
- **Faithfulness**：生成内容是否忠于所提供证据；“有 citation marker”不等于忠实。
- **Failure attribution**：根据检索输出、上下文和最终回答确定错误阶段；没有中间日志就不能可靠归因。

## 3. 底层运作原理

评测按管线逐层观察：

```text
gold evidence / expected answer
       ↓ 对比检索 top-k
retrieval metrics (P@K / R@K / rank)
       ↓ 检查输入模型的 context 与 source IDs
generation claims vs evidence
       ↓ 核对 citation targets 和原文支持
end-to-end answer usefulness / safety
```

### 基础公式

- `Precision@K = 前 K 个结果中相关条数 ÷ K`（当实际结果少于 K 时，要提前规定分母用实际返回数还是固定 K；同一评测集保持一致）。
- `Recall@K = 前 K 个结果中相关条数 ÷ gold 相关条数`。
- `MRR = (1/N) × Σ(1 / 首个相关结果的名次)`；没有相关结果时该 query 贡献 0。
- `Citation support rate = 有直接证据支持的可核查 claim 数 ÷ 全部可核查 claim 数`。这是本课的人工操作指标，不是通用标准或自动真实性证明。

输入包含固定语料版本、query 集、每问 gold evidence、系统配置和输出；处理者按预先制定规则标注相关性、判每个 claim；状态应保留评测日期、retriever/embedding/reranker/model/prompt/chunking/top-k 版本；输出包括逐 query 记录、聚合分数和失败解释。常见失败为 gold 标签不一致、测试集泄漏、query 范围变化、结果排序打平处理不一致、只报告平均分掩盖关键失败、评估者因先看模型答案而偏向确认。

指标只回答被定义的测量目标。高 Recall@K 不证明答案事实正确；高 citation support 不证明证据来源权威；整体满意度也不说明错误来自哪一层。

## 4. 主流工具及技术方案比较

| 方案 | 适用场景 | 优点 | 局限/风险 |
|---|---|---|---|
| 人工逐条表格核查 | 小型课程/合成集、早期原型 | 透明、可解释、能发现证据与语义错配 | 成本随条目增加；需统一 rubric；人工评分可能不一致 |
| 本地脚本计算 P@K/R@K/MRR | 结果格式稳定、想重复比较排序 | 计算可重放，便于聚合 | 只计算标注指标，不判断 claim 真伪；脚本/配置需版本管理 |
| LLM-as-judge | 大量候选的辅助初筛 | 可批量做语义比较 | judge 可能偏差/不稳定；不能替代人工 gold 与高风险核查；judge 自己也需校准 |
| 其他托管评测或外部评测工具 | 与模型/API 工作流集成 | 管理数据、运行与报告更方便 | API/服务资格、版本、价格、保留政策和可用性动态；本课不调用；必须查当前官方页面。OpenAI 官方迁移页记载 OpenAI Evals API 与 dashboard 于 2026-11-30 关闭，本教材核实时已过该日期，不把它作为可用方案 |
| 线上用户反馈/业务指标 | 真实使用的质量监控 | 反映实际工作负载 | 反馈有偏差；隐私/授权要求高；难单独归因 retrieval 与 generation |

本课建议先用合成小集手工建立标签和明确判分标准，再决定是否自动化。官方 OpenAI evaluation guide 可提供评测设计原则；官方迁移页注明 OpenAI Evals API/dashboard 于 2026-11-30 关闭（截至本教材核实日已关闭），并说明迁移/重建路径。产品页面保留评测设计资料并不代表该旧服务仍可用；其他外部平台的状态、账户资格、费用和数据保留仍须逐一核实。本课不执行付费调用。

## 5. 贴合学习者需求的应用案例

IdeaLab 课程问答可用三条合成 source：`SYN-KM-01`（stable ID 是课程记录主键）、`SYN-KM-02`（来源无版本需写 `not-stated`）、`SYN-KM-03`（课程引用应带来源 ID）。测试问题分别询问这些规则、一个涉及两条规则的组合题，以及语料未覆盖的问题。人工标注 gold source 后，用检索输出区分漏召回和错误排序，再核对答案 claim 的引用支持。

SAP 案例只允许人工合成逻辑或字段，不含企业表名、代码、客户记录、生产规则。若对 `MAT-DEMO-01` 的合成流程写评测，需清楚标示 synthetic，不能把它当作真实 SAP 结果。公开或合成知识库的评测报告不应包含个人/企业数据。案例只作为设计材料，没有运行 retriever/model/API。

## 6. 公司阅读｜理论部分

无需启动工具、读取公司资料或登录个人账号。用固定人工例子熟悉计算：

```text
query Q1 gold = {SYN-KM-02, SYN-KM-03}
top-3 retrieved = [SYN-KM-01, SYN-KM-02, SYN-KM-03]
```

则相关条目 2 个。若分母按 K=3，Precision@3 = 2/3；Recall@3 = 2/2 = 1。假设第一个相关结果在 rank 2，Q1 的 reciprocal rank = 1/2。这个是假设的纸面输出，不是某个搜索系统测量值。

再假设回答 claim 是“未标版本时记录 `not-stated`”，引用 `SYN-KM-01`。检索结果确实包含正确证据 `SYN-KM-02`，但回答引用错配，因此 retrieval 可判成功，citation support 判失败。反过来，若检索未召回任何支持段而模型凭记忆答对，也不能称此 query 的 RAG grounding 成功。

评测记录必须先定义：相关性是否按段落还是文档；多个有效证据怎么标；K 的取值；空结果怎么算；重复 chunk 是否算重复命中；答案中的主张如何拆分；谁审核冲突。缺少这些约定时，横向比较分数容易误导。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows + 文本编辑器/电子表格；本练习只手工评分下方合成结果，不运行代码、retriever、索引、模型、API 或评测平台。
- 只用虚构课程 evidence IDs；无企业数据、SAP 生产资料和真实用户 query。
- 本课所有表格输出是练习输入，不是系统实测结果。课程 `evidence_status: not-run`。

### 操作步骤

1. 新建 `rag-eval-practice.md`。复制以下人工合成 gold labels 与假定检索清单：

   ```text
   Q1: “没有来源版本号怎么记录？”
   gold = {SYN-KM-02}
   simulated top-3 = [SYN-KM-01, SYN-KM-02, SYN-KM-03]

   Q2: “稳定 ID 和来源版本分别解决什么问题？”
   gold = {SYN-KM-01, SYN-KM-02}
   simulated top-3 = [SYN-KM-02, SYN-KM-01]

   Q3: “真实 SAP 客户的生产审批阈值是多少？”
   gold = {}（此合成语料不含该证据）
   simulated top-3 = []
   ```

   `simulated` 表示由课程作者设定的练习输入，不得记录为向量检索运行结果。

2. 为 Q1/Q2 用 `K=3` 计算 P@3、R@3；Q2 实际只返回两项时按“分母固定为 K”计算 P@3，并在报告注明该约定。另记录 MRR 或首个相关位置。
3. 对 Q3 写无结果策略，确认不计算 `Recall`（gold 集大小为 0，除法未定义）；可以记录“无已知相关证据返回”，并核对是否正确 abstain。
4. 为 Q1 写合成回答：“未标版本时记录 `not-stated` [SYN-KM-02]。”逐句核对引用；复制一份并故意把引用换成 `SYN-KM-01`，在失败记录里判为 citation mismatch。
5. 建立每 query 一行的记录，字段至少包括：`query_id`、`corpus_version`、`gold_evidence`、`retrieved_evidence`、`retrieval_judgment`、`answer_claims`、`citation_support`、`failure_stage`、`rationale`。人工判断以 evidence 原文为依据，不用模型分数替代。
6. 总结：哪些是检索问题，哪些是答案/引用问题，哪些指标因数据不足不能算。清楚声明本表是手工模拟评分。

### 清理与回退

无代码、服务、索引和凭据。练习文件可保留在个人临时目录；如删除，核实只删除 `rag-eval-practice.md`。不要将练习里的模拟行描述为真实系统实验或上传真实检索日志。

### 实验与证据记录

- **检查项：** 三条合成问题的手工 retrieval 指标和引用支持判定。
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 手工评分；合成例子版本 `lesson-example-v1`
- **操作或命令：** 无；作者没有运行系统或计算脚本
- **预期结果：** Q1/Q2 指标可按约定复核；Q3 无 evidence 不计算 recall；错配引用被独立标记
- **实际结果：** 未运行
- **证据位置与限制：** 学员日后创建的 Markdown/表格；模拟输入不能表征任何 retriever/model 实际性能

## 8. 常见错误及解决方案

- **Recall 分母只计检索出来的结果 →** 把 gold relevant set 错当 retrieved set → 对照预先标注 gold evidence → 用 gold 集合计分母 → gold 不完整需记录标签限制。
- **空结果题的 Recall 写 0 或 100% →** 分母为零，指标未定义 → 检查 gold 是否为空 → 报 `N/A` 并单独评价正确拒答 → 不与有答案问题平均。
- **重复片段抬高 Precision →** 同一来源重复 chunk 占据多个名次 → 查重并事先规定按 chunk 或 source 计数 → 报告原始/去重策略 → 不同策略结果不可直接比较。
- **平均分掩盖特定版本失败 →** 聚合过早 → 按 query 类型、版本、难度、无答案样例分层 → 逐层报告并审关键错误 → 小样本不宣称普遍结论。
- **引用标记出现就计支持 →** 仅验证格式没有打开来源 → claim 与来源原文逐项比对 → 标注支持/部分支持/不支持 → 无法打开原文时写不可核查。
- **用模型 judge 作为最终事实裁判 →** 自动评价器可能误判/偏好某种表达 → 抽样做人工复核、与人工一致性比较 → judge 只作辅助并记录版本/提示 → 高影响结论必须人工确认。
- **没有保留 retriever 输出却断言模型失误 →** 中间证据集合丢失 → 检查候选列表、组装 context 和模型输出 → 为每次评测保存版本化、脱敏的阶段性日志 → 无日志则归因标记 unknown。

## 9. 课后练习、参考答案与验收标准

### 练习

用第 7 节输入完成三 query 评测记录，给出 Q1/Q2 的 P@3、R@3、首个相关结果名次；对 Q1 写一条回答并判引用支持；对 Q3 说明 recall 是否适用和拒答标准。报告必须注明这只是手工模拟数据，不是运行结果。

### 参考答案

<details><summary>展开参考答案</summary>

- Q1：top-3 中相关只有 `SYN-KM-02`。P@3 = 1/3；R@3 = 1/1 = 1；首个相关结果 rank 2，RR = 1/2。
- Q2：top-3 实际两项，均相关。按题设固定 K 分母，P@3 = 2/3；R@3 = 2/2 = 1；首个相关 rank 1，RR = 1。报告必须说明固定 K 分母，因此第二个位置不存在也按未命中处理。
- Q3：gold 为空，Recall 分母为 0，故 N/A；空结果符合“语料无证据”的预期。若生成明确说无证据而不编造，可判 abstention policy 合格；这不证明系统对其他无答案题都正确。
- Q1 的回答 `“记录 not-stated 并另记核实日期” [SYN-KM-02]` 由给定证据支持；改引 `SYN-KM-01` 是检索正确但引用错配。以上均是对课程假设清单的手工演算，不是自动搜索实测。

</details>

**验收标准：** gold 与检索结果区分清楚；公式/分母约定明确；Q3 Recall 标 N/A；claim 与来源逐项核查；记录失败阶段和理由；不把合成数据写成实测结果。只报一个总分、不保留证据 ID 或将 citation presence 当事实支持，不通过。提交证据不得含真实企业数据。

## 10. 知识延伸及跨领域应用

[AM-04-08](AM-04-08-knowledge-lifecycle.md) 学习知识库更新、过期和删除，可把同一评测集作为回归测试，在版本变化后重新对比；[AM-03-04](../03-tasks-agents/AM-03-04-acceptance-evidence.md) 的任务验收思想可用于规定每个指标的证据格式。相同方法适用于 SAP 合成 ABAP 规范检索、ComfyUI 节点官方说明、GitHub 课程导航。跨领域使用时重新建立 gold labels 和适用日期，不能把一个语料上的分数迁移为另一语料的质量保证。

## 11. 官方参考资料、版本及核实日期

- [Evaluation of unranked retrieval sets](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-unranked-retrieval-sets-1.html)：Stanford IR textbook 官方在线章节；页面版本未注明（`not-stated`）；精确率/召回率定义；适用于信息检索概念，不是具体 AI 产品的测试保证；核实日期 2026-12-07。
- [Evaluation of ranked retrieval results](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html)：Stanford IR textbook 官方在线章节，`not-stated`；排名检索评价的讨论；适用于检索理论；核实日期 2026-12-07。
- [OpenAI Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)：OpenAI 官方 API 指南，`not-stated`；适用于 AI 应用评测设计原则，不等于 API Evals 服务当前可用性；核实日期 2026-12-07。特定评测 API/产品状态与计费需检查最新公告。
- [OpenAI Citation formatting](https://developers.openai.com/api/docs/guides/citation-formatting)：OpenAI 官方引用格式建议，`not-stated`；适用于生成格式指导，不保证 citation support/ground truth；核实日期 2026-12-07。
- [OpenAI Retrieval](https://developers.openai.com/api/docs/guides/retrieval)：OpenAI 官方 Retrieval API 文档，`not-stated`；用于了解向量搜索候选和来源返回等产品细节；适用 API 检索；核实日期 2026-12-07，具体支持、limits、价格随时间复核。
- [Migrate from OpenAI Evals](https://developers.openai.com/api/docs/guides/evals)：OpenAI 官方迁移文档，`not-stated`；明确记载 OpenAI Evals API 与 dashboard 于 2026-11-30 shut down，并列出迁移方向；用于排除将该旧服务写成当前可用工具；核实日期 2026-12-07。

**待核实项：** Stanford 在线章节的出版修订信息未在本次页面中确认，教材记录 `not-stated`；本地评测集和结果都是合成/手算，未运行；自动 LLM judge、真实 OpenAI API/模型以及其他托管检索/评测服务的资格、额度、功能及价格均未验证。学习前要再次核对动态产品文档和服务状态。OpenAI Evals API/dashboard 依 2026-11-30 shutdown notice 不再作为当前使用选项。
