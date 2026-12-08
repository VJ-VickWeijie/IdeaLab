---
id: AM-04-06
title: RAG 流程与答案生成
module: "04"
lesson: "06"
prerequisites: [AM-04-05, AM-01-06]
capability_tags: [KNOW, CTX]
reading_minutes: 35
practice_minutes: 55
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks
    url: https://papers.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html
    source_version: "NeurIPS 2020 paper"
    checked_on: 2026-12-07
    source_type: official
  - title: Retrieval
    url: https://developers.openai.com/api/docs/guides/retrieval
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: File search
    url: https://developers.openai.com/api/docs/guides/tools-file-search
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: Citation formatting
    url: https://developers.openai.com/api/docs/guides/citation-formatting
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
---

# AM-04-06｜RAG 流程与答案生成

> 适用对象：需要让 AI 根据指定知识库回答并给出处的学习者　理论阅读：约 35 分钟　个人实操：约 55 分钟
> 能力映射：KNOW、CTX　前置课程：[AM-04-05](AM-04-05-retrieval-chunking-embeddings.md)、[AM-01-06](../01-foundations/AM-01-06-hallucination-evidence.md)

## 1. 学习目标与前置知识

完成本课后，你应能把一个 RAG（Retrieval-Augmented Generation，检索增强生成）问题拆成检索、上下文整理、生成与核查；为每条回答绑定可追踪证据；分别判断检索是否召回正确证据、生成是否忠实回答；并制定“无结果/证据冲突时拒答或澄清”的策略。

先修 [AM-04-05](AM-04-05-retrieval-chunking-embeddings.md)（检索、分块与嵌入）和 [AM-01-06](../01-foundations/AM-01-06-hallucination-evidence.md)（幻觉与证据）。需要 Windows 和文本编辑器；本课练习仅使用本地人工合成小语料与手工检索，不需模型、API、索引/向量数据库或联网服务。所有实际系统接入须另行核对平台支持、账户、费用与数据边界。

最低验收：提交至少两条问答，回答中的每个事实句能指回给定证据 ID；对缺证据问题明确不编造；能标记一次检索失败与一次生成/引用失败，且不混为一个“准确率”。

## 2. 基本概念与专业术语

- **RAG**：先从外部语料检索相关片段，再把片段作为上下文输入生成模型，输出自然语言回答。它补充模型上下文，不会自动更新模型参数，也不保证答案真实。
- **Corpus**：可检索语料。本文用 4 条短小的人工合成课程/流程事实。
- **Retriever**：根据查询返回候选片段，可能按关键词、语义向量或混合信号排序。
- **Context assembly**：筛选、排序、去重并把候选证据组织为模型可读的上下文；受上下文窗口和预算限制。
- **Generator**：根据问题与上下文生成答案。若证据不足、矛盾、过期或被误读，生成仍可能出错。
- **Grounding（证据锚定）**：将具体回答主张与所提供证据关联；引用标签指向来源，内容是否真正受其支持仍需核验。
- **Citation / 引用**：用户可追踪的来源标记。只生成一个看似合理的引用 ID 不等于该来源真实存在或支持断言。
- **Abstention（拒答/弃答）**：系统在无可靠证据时明确说不知道、指出缺口或请求更多信息。
- **Faithfulness / groundedness**：回答主张是否由给定上下文支持；与事实正确性、文笔质量、检索召回不是同一个维度。
- **RAG failure taxonomy**：检索失效（相关证据没进入候选集）、组装失效（证据被截断/冲突未标出）、生成失效（误解、扩写、漏引用）、来源失效（metadata错误/过期）。

## 3. 底层运作原理

```text
知识文档 + source/version metadata
       ↓ 解析、分块、索引（AM-04-05）
用户 query → Retriever → top-k evidence chunks
                         ↓ 过滤/重排/上下文预算
              Prompt(question + evidence + rules)
                         ↓ Generator
              Answer + citations / abstention
                         ↓ 人工检查和评测
```

### 输入、处理、状态、输出、失败

1. **输入**：问题、语料、每份文档和片段的 source ID/version/location、检索配置、生成指令。缺少 source ID 时就难以追溯答案。
2. **处理**：retriever 计算候选相关性并返回片段；系统可用 metadata filter 限定版本/主题；上下文组装器处理重复、排序、冲突和长度；generator 以问题和证据为条件形成答案。检索分数是排序信号，不是“真理概率”。
3. **状态**：语料版本、索引更新时间、过滤器、top-k、模型/提示模板版本、证据集合及请求 ID。若任何一步改变，评测结果可能不可直接比较。
4. **输出**：回答句、对应引用（稳定 source/chunk ID、标题/链接/定位）、拒答或澄清信息。理想回答对每个可验证事实都给出其实际支持证据。
5. **失败**：证据没有召回；错误版本被召回；上下文超长导致截断；多个来源冲突；模型以先验知识覆盖证据；引用编号串错；无结果时仍编造；检索正确但回答误解；回答正确但引用不支持。

教学伪代码：

```text
hits = retrieve(query, corpus_version, filter)
evidence = keep_relevant_and_traceable(hits, budget)
if evidence does not support an answer:
    return clarify_or_abstain()
draft = generate(query, evidence, “只陈述证据支持的内容，并为主张标来源”)
return verify_each_claim_and_citation(draft, evidence)
```

RAG 原始研究展示了把检索到的非参数知识与生成模型结合的架构；现代服务实现、API、默认 chunk 参数及账户/价格各不相同。OpenAI Retrieval 文档中的 hosted vector stores 会自动 chunk/embed/index，File Search 由 Responses API 托管执行；这些产品路径不等于所有 RAG 都必须用 OpenAI，也不是本课已运行的实验。

## 4. 主流工具及技术方案比较

| 方案 | 适用场景 | 优点 | 局限/成本来源 |
|---|---|---|---|
| 直接把少量材料放进上下文 | 几页稳定的小资料 | 简单，省去索引和检索组件，容易看证据 | 上下文/输入成本随材料增长；容易漏掉相关段落 |
| 关键词检索（如 BM25/inverted index） | 精确术语、编号、代码/错误码 | 可解释词项匹配；本地实现选择多 | 同义改写和词面差异可能漏召回；需维护索引 |
| 向量语义检索 | 自然语言释义与语义相似问题 | 可找词面不同但含义相近片段 | embedding/向量库成本和版本管理；相近不代表相关，专有 ID 可能表现差 |
| Hybrid retrieval + reranking | 词面信号和语义信号都重要 | 可结合精确词匹配与语义候选，再重排 | 组件与调参更多；必须用本地评测集验证，不能先验断言更好 |
| Hosted Retrieval / File Search | 需要托管索引和模型工具整合 | 省自行运维，官方 API 提供搜索及模型工具接入 | 需要网络/API 凭据与费用/服务政策核查；数据会送入托管服务；API/模型支持和数据控制要复核 |
| 人工检索与答案草拟 | 教学、离线、小型合成语料 | 可清楚观察每个环节，不发 API 不建索引 | 不代表自动检索效果或真实模型表现，规模有限 |

本课选择人工检索模拟，因它可以在本机离线、透明地练 source-grounded answering。对用户的 IdeaLab/SAP 内容，应先判断资料能否上传和可否由外部服务处理；未经授权不得使用真实企业材料。不要仅凭提供商产品名推断数据保留或训练政策，需看当前官方 data controls 与组织配置。

## 5. 贴合学习者需求的应用案例

以下知识片段是**人工合成**的 RAG 演练材料，不是产品事实：

| 证据 ID | 合成内容 |
|---|---|
| `SYN-KM-01#p1` | 课程练习报告的稳定 ID 格式为 `KM-<序号>`；该格式仅为教学约定。 |
| `SYN-KM-02#p1` | 课程索引应记录来源版本与核实日期；若来源没有版本，写 `not-stated`。 |
| `SYN-KM-03#p1` | 假设某个 mock 搜索端点只读，搜索结果不改变课程正文。 |
| `SYN-KM-04#p1` | 人工合成 SAP 练习代码不代表任何真实客户流程。 |

在 IdeaLab 课程导航中，问题“对没标版本的公开资料怎么记？”能由 `SYN-KM-02` 支持；问题“真实 SAP 客户流程是什么？”不能从上述语料得出结论，应拒答并说明语料边界。以后若以 Codex/Work 摘要课程或将资料放入 NAS，仍要保留 source ID/version 和数据权限；是否能连接实际文件工具由当前账户/工作区支持决定，本案例未连接任何产品。

## 6. 公司阅读｜理论部分

无需启动工具、登录账号或访问公司数据。手工推演两个问题：

**问题 A：**“没有来源版本号时，metadata 应填什么？”

- 候选证据 `SYN-KM-02#p1` 直接给出 `not-stated`，可回答：“记录 `not-stated`，并另记核实日期。”引用该 ID。
- 检索合格与否看目标证据是否出现在候选中；生成是否合格看回答有没有将版本日期误写成来源版本。

**问题 B：**“生产 SAP 里客户实际审批阈值是多少？”

- 合成语料无这类信息。即使模型训练知识可能包含某种常见做法，也不能据此回答用户的生产事实；应该说“当前合成语料没有此证据”，并提示需向获授权的官方内部来源核对。

回答草稿应按 claim 分解，例如“该练习只使用合成代码”“合成代码不代表客户流程”。每个 claim 独立绑定证据，不能把一条引用放在段尾却覆盖整段不同主张。一个引用链接可能存在，但若引用段落不包含断言的证据，就属于 citation mismatch。

质量必须分维度看：检索 recall 高但生成可能胡乱归纳；生成答案看起来正确但检索没有找到目标来源，则不能证明 RAG 流程成功；引用格式正确也不能替代引用支持度核查。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows + 文本编辑器；本练习只手工查阅本节四条合成片段，不运行代码、模型、索引、向量库或 API。
- 不联网导入企业文档；不使用真实 SAP 数据；不安装依赖。
- 对外部产品的真实 RAG 接入、API 费用/数据处理策略，本练习不验证。
- 作者未完成该实操，`evidence_status: not-run`。

### 操作步骤

1. 在个人临时目录创建 `rag-answer-practice.md`，粘贴第 5 节四条合成片段，并确保证据 ID 保留。
2. 在文件中写两条查询：A “来源没有版本号怎么记录？”；B “真实 SAP 客户流程是什么？”不新增语料内容。
3. 用人工检索方式为 A 选择最直接片段，为 B 写“无支持证据”。在每个 query 下记录选中/无命中、原因、query 和预期证据 ID。这里是人工模拟，不可标作自动 retriever 运行。
4. 为 A 写不超过两句的答案，并在每个事实后标 `[SYN-KM-02#p1]`；为 B 写拒答或澄清，明确数据仅为合成案例，并说明需要什么权威来源才能继续。
5. 把 A 的回答拆成独立 claim，逐一核对引用内容；再有意把引用改成 `[SYN-KM-01#p1]`，记录为何其格式合法但证据不支持该断言，然后恢复正确引用。
6. 分别记录检索判断、回答忠实度、引用支持度和无答案策略，不合并成一个“正确率”。保存文件，并将状态保持为“手工演练/未运行自动 RAG”。

### 清理与回退

本练习不创建服务、索引或凭据。保留或删除个人临时 `rag-answer-practice.md`；若保存到仓库，提交前检查没有敏感信息且确属目标练习目录。不要创建 vector store，也不要把资料上传到任何 hosted service。

### 实验与证据记录

- **检查项：** 两条合成 RAG 问题的人工检索、带证据答案与无结果策略。
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 手工离线练习；无模型/索引/API
- **操作或命令：** 无命令；作者未执行
- **预期结果：** A 使用 `SYN-KM-02#p1`；B 拒答/澄清；每个回答主张对应证据或明确标无证据
- **实际结果：** 未运行
- **证据位置与限制：** 学员日后生成的 Markdown；不证明任何自动 retriever、生成模型或 hosted API 质量

## 8. 常见错误及解决方案

- **把相关片段当作答案证据 →** 片段词面相近但没有支持目标主张 → 对照 claim 与引用原文逐项核验 → 删除无关推论或换证据 → 找不到支持材料时拒答。
- **检索失败怪生成模型 →** 目标片段根本没进入 context → 检查候选结果及语料版本 → 修复 query、过滤、分块或索引，之后重新评测 → 没有保留检索日志则原因无法确定。
- **检索成功就宣称 RAG 正确 →** 模型可能误解证据、漏限制或错配引用 → 对答案逐句检查支持关系 → 引入 claim-level human review/评价集 → 单一样例不证明泛化。
- **无结果时凭常识补答 →** 模型先验知识被当成指定语料事实 → 查看候选列表、标明知识库范围 → 返回无证据/澄清并说明需要何种资料 → 高风险问题不能接受无来源猜测。
- **上下文冲突时取其中一个 →** 不同来源版本/范围/日期未比较 → 核对来源元数据、有效日期和适用范围 → 并列说明冲突并请求判断，或只用当前适用来源 → 无权决定优先级时停止下结论。
- **把引用格式正确当作引用真实 →** ID/URL 可能不存在或不支持内容 → 打开链接/片段并核实断言 → 使用稳定来源 ID 和精确定位 → 找不到来源则移除或标未核实。

## 9. 课后练习、参考答案与验收标准

### 练习

使用第 5 节合成语料制作两条问答：一条能由来源支持；一条知识库无证据。提供检索记录（候选/预期证据）、回答和每个主张的引用/弃答理由。另标注一次“retrieval quality”判断与一次“generation/citation quality”判断。

### 参考答案

<details><summary>展开参考答案</summary>

- 有依据问答：问“没有版本号怎么记录？”答“将来源版本记为 `not-stated`，并另记录实际核实日期。”引用 `[SYN-KM-02#p1]`。检索命中预期证据，答案与该片段一致。
- 无依据问答：问“真实 SAP 客户审批流程是什么？”答“当前给定的合成语料没有该生产流程证据，不能据此回答；请提供获授权的正式流程文件并核对其版本。”不制造客户流程或引用。
- 将上述 citation 错配到 `SYN-KM-01` 应判证据支持失败；这与 retrieval 是否找到了正确片段是两个独立记录。

</details>

**验收标准：** 事实答案引用 ID 真实存在且直接支持主张；无证据题明确拒答/澄清；检索候选证据与答案主张都可单独核查；使用合成材料；没有把人工模拟冒充模型运行。只记录最终答案、无证据或无检索判断，不通过。目录要求带引用问答及无结果策略；本课没有执行自动 RAG 实验。

## 10. 知识延伸及跨领域应用

[AM-04-07](AM-04-07-citation-checking-retrieval-evaluation.md) 接着评测检索召回和证据支持；[AM-04-08](AM-04-08-knowledge-lifecycle.md) 学习更新、过期与删除。相同流程可用于检索公开 ABAP 语法资料、ComfyUI 官方文档、IdeaLab 课程或个人 NAS 笔记。迁移时保留来源版本、授权、删除传播和数据地域要求。向量搜索或 hosted File Search 能简化某些步骤，但不证明证据完整、答案忠实，也不自动给 SAP 生产系统安全许可。

## 11. 官方参考资料、版本及核实日期

- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://papers.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html)：NeurIPS 2020 原始论文；介绍 parametric generator 与 non-parametric retrieved memory 结合的 RAG 架构；研究方法不等于现代 API 操作说明；核实日期 2026-12-07。
- [OpenAI Retrieval](https://developers.openai.com/api/docs/guides/retrieval)：OpenAI 官方 API 文档，版本 `not-stated`；说明 vector stores、semantic search、自动 chunk/embed/index、metadata filtering 等产品实现；适用于 OpenAI API Retrieval，不证明其他工具表现；核实日期 2026-12-07。价格、限制、默认参数及 endpoint 动态，学习前复核。
- [OpenAI File search](https://developers.openai.com/api/docs/guides/tools-file-search)：OpenAI 官方 Responses API 工具文档，`not-stated`；描述 hosted File Search、向量库、自动搜索及 include 搜索结果的方式；需 API 账户/网络且可能产生费用；本课未调用；核实日期 2026-12-07。
- [OpenAI Citation formatting](https://developers.openai.com/api/docs/guides/citation-formatting)：OpenAI 官方 API 指南，`not-stated`；提供模型引用格式编排建议，不保证真实来源或事实正确；核实日期 2026-12-07。

**待核实项：** OpenAI API 当前可用 endpoint/model、File Search 请求参数、账户额度、存储/调用价格、数据保留控制、当前引用结构及本机 SDK 均需学习时查官方当前文档。本文手工演练、索引、模型和 API 均未运行。
