# M4 模块 01｜独立质量审查

**审查日期：** 2026-12-07（Asia/Shanghai）  
**审查角色：** 独立质量审查员（与 AM-01 教材及 AM-P01 项目作者为不同执行上下文）  
**范围：** 模块 01 八篇课程、模块入口 README、AM-P01 README/fixtures/templates/evidence，以及 M2 `LESSON_STANDARD.md`、`COURSE_CATALOG.md`、`PROJECTS_AND_EVIDENCE.md`、M3 批次约束。  
**方法：** 逐课核对 front matter、11 节、目录目标/先修/练习证据、公司理论与个人实践区分、操作前提和失败/回退、参考答案/验收标准、来源版本和日期；检查项目步骤与清单是否一致及相对链接。使用官方网页直接核对了动态产品/资料元数据及论文编号。未运行模型、命令、课程实验或盲测；本报告仅是内容静态审查。

## 审查结论

**结论：通过本轮独立审查。** 初审发现 3 项 S2，作者修复后由本审查者逐项复验，均已关闭；未发现 S1 或未关闭 S2。独立审查期间八篇课程状态为 `draft`。报告完成后，协调者根据缺陷已关闭的结果，按逐课规范将八篇更新为 `reviewed`；项目所有者接受数仍为 0，所有实操证据状态保持 `not-run`。审查者未自行更改课程状态。

## S2 缺陷

### S2-01｜AM-01-02 的关键主题缺少直接官方来源（已关闭）

- **文件：** `curriculum/01-foundations/AM-01-02-tokens-probability.md`，front matter `sources` 及第 11 节；第 2、3、4 节也涉及温度、top-p、JSON Schema/结构化输出和 schema 约束范围。
- **证据：** 当前列出的来源是 Tokenizer、`tiktoken` 和 Transformer 原论文。它们支持 tokenization/BPE/Transformer 基础，但不能直接支持本课对 OpenAI API 结构化输出能力、参数行为及其适用限制的产品层说明。课程把结构化输出作为本课核心方案之一，却没有对应的官方 API 参考。
- **修复与复验：** 作者在 front matter 与第 11 节增加 OpenAI 官方 [Structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs) 和 [Create a model response](https://developers.openai.com/api/reference/resources/responses/methods/create) 页面，注明版本未标/动态、核实日与适用边界。审查者重新比对关键概念和来源，题名/用途与正文相符，缺陷关闭。

### S2-02｜AM-01-04 同一论文 ID 对应了错误且矛盾的来源题名（已关闭）

- **文件：** `curriculum/01-foundations/AM-01-04-context-handoff.md`，front matter `sources` 第 3 项与第 11 节第 3 项。
- **证据：** Front matter 将 `https://arxiv.org/abs/2307.03172` 标为 “Context Rot: How Increasing Input Tokens Impacts LLM Performance”；arXiv 页面显示其实际标题为 “Lost in the Middle: How Language Models Use Long Contexts”，提交于 2023-07-06、当前版本 v3，2023-11-20 修订。第 11 节用的是正确题名，造成同一课内部来源记录矛盾。
- **修复与复验：** 作者将 front matter 题名修正为论文原题，将 front matter 和第 11 节版本统一为 `arXiv:2307.03172v3 (2023-11-20)`；审查者复核后与 arXiv 官方页面一致，题名、编号、版本和日期一致，缺陷关闭。
- **核实来源：** [arXiv:2307.03172](https://arxiv.org/abs/2307.03172)，页面核对日期 2026-12-07。

### S2-03｜AM-P01 步骤引用不存在的“两个方案文件”（已关闭）

- **文件：** `projects/AM-P01-context-handoff/README.md`，“交付物”“设计方案”“操作步骤”第 1–2 步；`fixtures/` 与 `templates/` 文件清单。
- **证据：** README 第 1 步要求复制 task brief 与“两个方案文件”，但 `fixtures/` 中只有已填写的 `handoff-summary.md` 一个方案；另一种结构化方案是空模板 `templates/handoff-structured.md`，需要练习者另行填制。README 前文还说“两种输入都放在 `fixtures/`”，与实际目录状态不符。
- **修复与复验：** 作者新增已填充的 `fixtures/handoff-structured.md`，README 明确区分两份冻结 fixture 与空白模板；操作步骤已改为复制实际存在的三个 fixture 和评分表。审查者重新列举目录并核对 README 文件名、A/B 输入及操作顺序，缺陷关闭。

## 逐课结果

- **AM-01-01｜语言模型与生成推理：通过本轮静态检查。** 11 节齐全，目标、概念、生成链路、方案比较、合成 ABAP 案例、理论/实操分离、错误处理和练习答案相互对应。清楚区分模型解释与 SAP/ABAP 运行证据。官方 API 与 Work/Codex 页面版本标为未注明，动态功能留待复核。
- **AM-01-02｜Token、概率与输出约束：通过（含 S2-01 修复复验）。** 结构和练习齐全，示例分布明确标为虚构，格式正确与事实正确分开；新增来源直接支持结构化输出/Responses API 参数说明。
- **AM-01-03｜上下文窗口、截断与注意力：通过本轮静态检查。** 目标与练习证据对齐；区分窗口容量与利用质量，输入预算公式标明为估算，并限定长上下文论文的外推范围。操作步骤和证据日志仍为未运行状态。
- **AM-01-04｜上下文压缩与长任务交接：通过（含 S2-02 修复复验）。** 内容有实质步骤、模板、边界和参考答案，目标与目录一致；论文元数据已校正并核实。
- **AM-01-05｜会话记忆、项目指令与知识边界：通过本轮静态检查。** 明确记忆、项目指令、仓库文件和权限边界差别；练习是本地合成资料，不强迫改账户设置。外部产品说明均提示按当前账户/工作区核实。
- **AM-01-06｜幻觉、证据与不确定性表达：通过本轮静态检查。** 细分主张、来源、支持度、未核验状态；合成 ABAP 案例没有伪称代码运行或 SAP 验证，练习提供判据和参考答案。
- **AM-01-07｜模型选择与任务匹配：通过本轮静态检查。** 任务/风险/隐私硬门槛、核验方法、升级和停止条件完整；没有编造价格、模型排名或 RTX 4060 性能，API 价格注明动态并要求操作日复核。
- **AM-01-08｜上下文组织对照实验：通过本轮静态检查。** 预先固定变量和评分、说明未控制变量、禁止虚构分数，且将实验当前状态保持 `not-run`；文件哈希明确不证明条件语义等价。

## 模块入口、项目与安全检查

- 模块入口列出 8 个稳定课程 ID 和 AM-P01；目标文件位于同一批次预期路径。跨模块链接以 ID 或正文说明为主，没有发现指向不存在外部课文的相对链接。
- AM-P01 的合成声明、盲测条件、2 分量表、停止/清理边界及日志字段整体充分。S2-03 修复后，冻结的两份方案 fixture、空白模板、步骤和目录完全对应；没有需要企业数据或真实 SAP 的步骤。日志没有预填成绩。
- 审查期间八篇教材 `content_status` 均为 `draft`，`evidence_status` 均为 `not-run`。报告完成后，协调者将八篇状态更新为 `reviewed`；所有者接受数仍为 0，课程和项目实操证据仍为 `not-run`。内容审查不等同于用户对 PR 的验收。
- 已抽查官方来源映射：OpenAI Memory/Projects/Work-Codex 官方帮助页支持教材中对产品资格变化及功能边界的谨慎表述；`openai/tiktoken` 官方仓库说明其为 OpenAI 模型用的 BPE tokenizer；GitHub Docs 支持模块入口使用 Markdown 与折叠答案的写法。其余动态页面仍须在 M6 发布及 2027 正式学习前复核。

## 复验结果与剩余状态

1. S2-01 至 S2-03 均已由独立审查者复验关闭；新增引用 URL、论文题名/版本日期和 AM-P01 文件清单均已复核。复验未遗留 S3 阻断或待修项。
2. 本报告不把作者自检当作执行证据。报告完成后协调者已将八篇课程标为 `content_status: reviewed`；项目所有者接受数仍为 0。作者和学习者均未运行练习，课程及项目实操证据仍为 `not-run`（平台内适配项另标 `needs-platform-validation`）。
3. M4 后续批次与 M5 全量独立审查仍按项目阶段计划执行；本报告只覆盖模块 01，不替代所有者对模块 PR 的审阅/批准。

