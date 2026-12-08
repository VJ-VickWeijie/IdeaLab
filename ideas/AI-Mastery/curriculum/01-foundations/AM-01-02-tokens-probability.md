---
id: AM-01-02
title: Token、概率与输出约束
module: "01"
lesson: "02"
prerequisites: [AM-01-01]
capability_tags: [CTX, TASK]
reading_minutes: 30
practice_minutes: 45
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: OpenAI Tokenizer
    url: https://platform.openai.com/tokenizer
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: OpenAI tiktoken
    url: https://github.com/openai/tiktoken
    source_version: main branch, version not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: Attention Is All You Need
    url: https://arxiv.org/abs/1706.03762
    source_version: arXiv:1706.03762v7
    checked_on: 2026-12-07
    source_type: primary
  - title: Structured model outputs
    url: https://developers.openai.com/api/docs/guides/structured-outputs
    source_version: not-stated; dynamic API documentation
    checked_on: 2026-12-07
    source_type: official
  - title: Create a model response (Responses API reference)
    url: https://developers.openai.com/api/reference/resources/responses/methods/create
    source_version: not-stated; dynamic API reference
    checked_on: 2026-12-07
    source_type: official
---

# AM-01-02｜Token、概率与输出约束

> 适用对象：需要控制 AI 输出结构、长度和可核验性的学习者　理论阅读：约 30 分钟　个人实操：约 45 分钟
> 能力映射：CTX、TASK　前置课程：[AM-01-01](AM-01-01-language-models.md)

## 1. 学习目标与前置知识

学完后能够：

1. 解释 token 与字符、词语的区别，说明切分方式依模型/编码而变。
2. 用“候选 token 的概率分布”解释模型续写；区分 logits、概率和最终选出的 token。
3. 通过同一合成任务比较自由文本约束与字段/格式约束，分析差异来自哪里。
4. 识别格式正确与内容真实是两种不同的质量条件。

先修 [AM-01-01](AM-01-01-language-models.md)。练习只需个人 Windows 和文本编辑器；在线 Tokenizer 可选且不是必要条件。无需 GPU、SAP 或 API 密钥。若查看云端工具，确认当前隐私策略并仅粘贴合成文本。

## 2. 基本概念与专业术语

- **Token**：模型处理的离散单元，可能对应常见字符片段、标点、空格或字节层面的片段，不等同于一个汉字或一个英文词。
- **Tokenizer（分词器）**：将输入文本编码成 token ID 序列、并把 ID 解码回文字的组件。不同模型可使用不同词表或编码。
- **Token ID**：词表中某 token 的整数索引。ID 是符号，不表示语义大小。
- **Logit**：softmax 之前对各候选 token 的未归一化分数。
- **概率分布**：对候选 token 分数归一化后得到的条件概率；每一步都依当前上下文变化。
- **采样（sampling）**：按分布随机抽取候选。贪心选择则取当前最高分候选，二者不是同一种策略。
- **Temperature（温度）**：常用来调节 logits 的相对尖锐程度；具体接口是否支持及取值行为由模型/接口文档决定。
- **Top-p / nucleus sampling**：一种基于累计概率截取候选集合的采样策略；不应和“输出格式约束”混为一谈。
- **约束解码/结构化输出**：用 schema、语法或解码规则限制允许输出集合。具体保证范围依实现而定，结构符合 schema 不证明数值或事实正确。

## 3. 底层运作原理

文本先被编码为 ID，例如教学示意 `"金额 12" → [id₁,id₂,id₃]`。这只是符号示例，不对应某模型真实词表。模型根据前文计算词表中各候选的 logits，再经概率转换和解码策略得到下一个 token；选定 token 加到上下文后重复此过程。

```text
文本 → tokenizer → token IDs → 模型 logits → 概率转换
                                   ↓ 解码策略/约束
                            下一 token → 追加上下文 → 循环
```

教学用小分布（非真实模型输出）：`{“通过”: 0.55, “拒绝”: 0.35, “待确认”: 0.10}`。贪心会在这一步选“通过”；采样可能选中其他候选。加入规则只允许 `“通过”` 或 `“拒绝”` 时，输出空间缩小，但若正确答案其实是“待确认”，约束反而会排除正确选项。模型概率不是事实置信度，输出选项也不等于通过验证。

输出长度限制约束生成量；JSON/schema 约束约束结构或取值形状；任务指令约束语义目标。三类控制解决不同问题，往往要组合使用。温度调节随机性倾向，不会修复缺失上下文、错误证据或不充分的业务定义。token 计数还会受到消息封装、工具定义、多模态负载等影响，纯文本估数不能替代产品实际用量统计。

## 4. 主流工具及技术方案比较

| 方法 | 可控制内容 | 优点 | 限制/选择条件 |
|---|---|---|---|
| 清晰自然语言要求 | 语气、范围、步骤、拒绝猜测 | 易读、快速、适合草稿 | 不能保证机器可解析或每次完全一致 |
| 固定模板/分隔符 | 章节、字段名、边界 | 易于阅读与人工检查 | 模型可能漏项或格式漂移 |
| JSON Schema / 结构化输出 | 字段类型、必需项、枚举等 | 便于程序消费；接口可能提供结构约束 | 可用功能依 API/模型而异；结构正确不等于业务事实正确 |
| 规则代码与校验器 | 允许值、范围、字段关系 | 确定且可重复，适合硬约束 | 需编写维护；规则外情况可能报错或被漏掉 |
| tokenizer 本地估算 | 文本编码和 token 数近似/精确计数（对应编码） | 离线可重复估算输入体量 | 编码需与目标模型匹配；接口附加内容仍可能导致实际计数差异 |

OpenAI 官方 Tokenizer 页面可用于理解其支持的模型族；`tiktoken` 是 OpenAI 开源仓库中的 Python BPE tokenizer。不能推断它精确对应所有厂商或所有多模态请求。当前支持清单与产品选项应在操作当天核对。

## 5. 贴合学习者需求的应用案例

**同一任务：** 对合成 ABAP 逻辑判断输入金额是否被示例规则接受，并输出原因。规则仅为 `amount < 0 → reject`，否则 `accept`，不代表企业业务规则。

自由文本提示可能返回解释段落，但字段名和结果格式不稳定；模板要求 `结果/原因/待确认`，更易人工审阅；JSON schema 可以规定 `result` 为 `accept|reject|unknown`、`reason` 为字符串。仍应由本地确定性逻辑验证 `amount=-1,0,1` 对应结果，而不是相信模型给出的 JSON。`unknown` 必须保留，避免 schema 强迫模型在证据不足时臆选。

在 GitHub PR 说明或 Codex 代码审阅中，结构化输出适合形成候选检查清单；是否接受补丁由人基于差异、规则和测试决定。不要把 token 数或 JSON 格式当作正确性指标。

## 6. 公司阅读｜理论部分

本节只阅读。设想把合成规则输入 AI：

```text
候选判断：accept / reject / unknown
证据：只引用本题给出的规则与输入
未知：列出规则没有定义的情况
```

逐项检查三层：

1. **切分层：** tokenization 是内部表征；人类写的空格/换行不保证每个词一个 token。
2. **选择层：** 每一步从条件分布中生成候选；重采样或更改上下文会改变路径。
3. **约束层：** 模板、schema 或规则验证可以限制输出形状/范围；内容依据仍需来自任务和证据。

在公司环境里，只有公司批准的工具、账户和数据策略才允许承载工作信息。为了教学演示，不需要复制任何企业提示词、字段或代码。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- 个人 Windows、文本编辑器；可选浏览器使用 OpenAI Tokenizer。只输入公开或自造短句，不上传任何工作资料。
- 本练习不调用 API、不需密钥、不安装包、不运行模型；Tokenizer 页面动态行为和具体模型列表在操作日待核实。
- 使用如下合成文本：`虚构单据 X-17，金额为 12。规则：负数拒绝，零和正数接受。` 这是教学样例，不是 SAP 数据。

### 操作步骤

1. 建立 `token-probability-exercise.md`，写下本课合成任务和目标 JSON 字段：`result`、`reason`、`unknowns`。预期：任务不含真实业务信息；若意外混入敏感内容，立即删除且不提交。
2. 第一轮采用自由文本要求：说明规则并给 `-1、0、1` 三个结果，列出未知，不声称运行代码。记录原文。预期：可读解释；如果漏了案例，记缺项，不自行补写成模型答案。
3. 第二轮保留相同规则、相同输入，只加模板：`result: ... / reason: ... / unknowns: ...`。对比两轮是否有信息增减、格式变化或虚构。预期：结构更明确，但答案内容仍可能不完整。
4. 可选打开官方 Tokenizer 页面，粘贴短句，观察页面显示的切分和 token 数。先确认页面所示模型族，再记为“该页面该编码的演示”，不将数值外推到其他模型或多模态请求。若页面无法访问，跳过并记录未完成。
5. 手工验算规则：`-1=reject`，`0=accept`，`1=accept`。在笔记中说明格式改善与语义正确性是两个独立检查。

### 清理与回退

关闭页面并删除练习文本（或保存在个人练习文件夹）。无安装、凭据、本地服务或远端调用需要回退。若页面模型清单与正文描述不符，以操作日官方界面为准并记录日期。

## 8. 常见错误及解决方案

- **现象：** 按“一个汉字约等于一个 token”估上下文。**原因：** 把 token 当字符。**确认：** 用不同中英混合文本观察 tokenizer。**修复：** 以当前模型官方 tokenizer/接口统计为准。**边界：** 多模态和消息封装会额外占用内容，示例估数不能做账单依据。
- **现象：** 温度较低就认为事实更准确。**原因：** 将生成稳定性等同真实性。**确认：** 检查是否存在可追溯来源和独立校验。**修复：** 增加来源、测试和拒答选项。**边界：** 解码设置不能补足模型未知信息。
- **现象：** JSON 可解析就认定正确。**原因：** 把语法约束当语义审计。**确认：** 检查字段值是否与给定输入规则一致。**修复：** 用 JSON parser + 业务断言分别核验。**边界：** parser 仅验证语法与类型。
- **现象：** 本地 tokenizer 数与平台用量不一致。**原因：** 模型编码、系统消息、工具、缓存或多模态计量差异。**确认：** 比较目标模型和 API 返回的 usage 字段（若有）。**修复：** 以服务端 usage 和当日文档为准。**边界：** 无实际请求时不能声称计量相同。

## 9. 课后练习、参考答案与验收标准

**练习：** 对“用合成规则判断 -1、0、1，并说明未知”任务，制作两种输出约束（自由文本 + 有字段模板，或模板 + JSON schema 草图），比较差异来源。不得改变任务输入。

**产物：** 两份输出样例或手工构造示例、差异说明、三组规则核验表，以及“未运行”标注。

<details><summary>展开参考答案</summary>

| 输入 | 规则结果 | 说明 |
|---:|---|---|
| -1 | reject | 小于 0 |
| 0 | accept | 等于边界值，按题设接受 |
| 1 | accept | 大于 0 |

字段模板主要改变可读结构，schema 草图还可约束枚举和必填字段；它们不会自动增加规则证据。若模型把 0 说成拒绝，是语义错误；若漏 `unknowns`，是字段/完整性缺陷；若 JSON 有多余逗号，是格式缺陷。没有实际工具运行时，这些为手工样例分析。

</details>

**验收标准：** 练习输入相同；两种约束确实不同；指出至少1项结构变化和1项不变的事实核验责任；`-1、0、1` 均正确；不把模拟分布或手工样例称为真实模型输出。缺少练习证据或误称 tokenizer 数值通用则不通过。

## 10. 知识延伸及跨领域应用

- [AM-01-03](AM-01-03-context-window-attention.md) 学上下文窗口与截断；[AM-02-04](../02-tools-operations/AM-02-04-json-schema-auth.md) 学结构化提示与输出校验；[AM-07-04](../07-security-resource-management/AM-07-04-prompt-injection-untrusted-content.md) 学密钥与 API 安全。
- 对 GitHub issue/PR 可先生成结构化候选，再做程序校验与人工审阅；对 ComfyUI 文本工作流可把参数字段与自然语言描述分开。图像、音频 token 化与文本编码不同，不能直接套用本课计数直觉。
- 对受监管或高后果任务，除 schema 外应建立允许值、来源追踪、拒绝策略和人工签核。

## 11. 官方参考资料、版本及核实日期

- OpenAI，[Tokenizer](https://platform.openai.com/tokenizer)，产品页面版本未标注（`not-stated`）；页面说明 token 作为模型处理文本单元并提供交互示例；页面模型族可能变更，2027开学前待复核；查阅 2026-12-07。
- OpenAI，[tiktoken GitHub 仓库](https://github.com/openai/tiktoken)，当前 `main` 分支、页面未固定发行版本（`not-stated`）；OpenAI 的快速 BPE tokenizer；查阅 2026-12-07。仓库代码随时更新，安装步骤未在本课执行。
- Vaswani 等，[Attention Is All You Need](https://arxiv.org/abs/1706.03762)，arXiv:1706.03762v7；序列模型与 Transformer 原始论文；查阅 2026-12-07。
- OpenAI，[Structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs)，API 指南页面版本未标注（`not-stated`）；支持本课关于特定 API schema 约束机制的比较，不代表 ChatGPT UI 或所有模型具有相同保证；查阅 2026-12-07。
- OpenAI，[Create a model response](https://developers.openai.com/api/reference/resources/responses/methods/create)，Responses API reference 页面版本未标注（`not-stated`）；temperature/top_p 参数是否存在及适用范围须以具体模型和当前接口说明为准；查阅 2026-12-07。

### 实验与证据记录

- **检查项：** 同一合成任务的两种输出约束比较
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 待记录；在线 tokenizer 页面为动态版本
- **操作或命令：** 未执行；第7节是待实践步骤
- **预期结果：** 能解释结构约束如何改变格式，并区分格式与事实正确性
- **实际结果：** 未运行
- **证据位置与限制：** 待2027个人练习记录；示例分布为教学虚构值，不是模型测量数据
