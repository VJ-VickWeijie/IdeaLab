---
id: AM-06-06
title: 图片与 PDF 的结构化处理
module: "06"
lesson: "06"
prerequisites: [AM-04-04, AM-06-04, AM-07-05]
capability_tags: [MULTI, KNOW, SAFE]
reading_minutes: 40
practice_minutes: 65
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: Images and vision | OpenAI API
    url: https://developers.openai.com/api/docs/guides/images-vision
    source_version: "not-stated; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
  - title: File inputs | OpenAI API
    url: https://developers.openai.com/api/docs/guides/file-inputs
    source_version: "not-stated; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
  - title: Tesseract OCR: Improving the quality of the output
    url: https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html
    source_version: "project documentation; package version not pinned"
    checked_on: 2026-12-08
    source_type: official
  - title: PyMuPDF Documentation
    url: https://pymupdf.readthedocs.io/en/latest/
    source_version: "latest docs; package version not pinned"
    checked_on: 2026-12-08
    source_type: official
---

# AM-06-06｜图片与 PDF 的结构化处理

> 适用对象：需要从图片、扫描件或 PDF 提取可核对字段的学习者　理论阅读：约 40 分钟　个人实操：约 65 分钟（未运行）
> 能力映射：MULTI、KNOW、SAFE　前置课程：[AM-04-04](../04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md)、[AM-06-04](AM-06-04.md)、[AM-07-05](../07-security-resource-management/AM-07-05-data-boundaries-sap-synthetic.md)

## 1. 学习目标与前置知识

完成本课后你应能判断 PDF 是可搜索文本、扫描图像还是混合页面；选择本地文本提取、OCR（Optical Character Recognition）或视觉语言模型路线；把候选输出限制在 schema 并校验类型、范围、缺失/歧义；设计人工复核表和字段证据定位。

先修 [AM-04-04](../04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) 来源元数据、[AM-06-04](AM-06-04.md) 本地 API/服务网络边界、[AM-07-05](../07-security-resource-management/AM-07-05-data-boundaries-sap-synthetic.md) 隐私/注入风险。无需上传任何材料。练习只用人工构造的合成票据/表单，不扫描真实收据、SAP 文件、身份证件或公司 PDF。最低验收：交付三项合成文档的结构化结果、页码/位置证据、字段校验、人工复核结论和数据处理位置。

## 2. 基本概念与专业术语

- **Born-digital PDF（原生数字 PDF）**：页面包含可提取文字对象；不代表文本顺序或表格结构可靠。
- **Scanned PDF（扫描 PDF）**：页面主要由图像构成，需 OCR 或视觉模型读取。
- **OCR**：将页面图像字符检测/识别为文本，可能输出行/词边界框；会错认、漏行或混列。
- **Layout analysis（版面分析）**：识别页面区块、列、表格、标题、脚注以及字段空间关系。
- **Vision-language model（视觉语言模型，VLM）**：联合解释图像与文本，可抽取字段；结果需按原图/原文复核。
- **Schema validation（结构校验）**：检查字段、类型、格式、枚举和业务规则；通过 schema 只说明格式合格，不证明内容真实。
- **Evidence localization（证据定位）**：保留页码、框坐标、OCR 行或文本区间，供人工复核。
- **OCR confidence（OCR置信度）**：OCR 引擎内部评分，不是经校准的字段正确概率。
- **Human review（人工复核）**：按照预设规则检查高风险、低置信、格式错误和歧义字段。

## 3. 底层运作原理

处理链路先识别文件/页面类型，再抽取文本与布局，规范化字段，做格式/业务校验，最后人工检查异常：

~~~text
原件 → 来源/安全检查 → 原生文本提取或页面渲染
    → OCR/版面分析/VLM → 候选字段 + 证据位置
    → JSON schema/业务规则校验 → 人工复核 → 受控结果表
~~~

原生文本层可能按对象顺序返回，与视觉阅读顺序不同；扫描件识别会受分辨率、旋转、反光、字体和语言影响。表格单元关系需要布局分析。视觉模型能结合整页解释，也可能补全模糊值或混淆邻列。可靠管线应记录输入版本与字段证据，把缺失写 null，把歧义标 needs-review，不猜着补齐。

截至核实日，OpenAI File inputs 文档说明 Responses API 的 PDF 输入会同时提供提取文本和页面图像给支持图像输入的模型；普通非 PDF 文档主要提取文本，非 PDF 内嵌图表未必进模型上下文。这是对应 API 的当前描述，不能泛化成 ChatGPT Plus/Work 上传处理或数据保留规则。

## 4. 主流工具及技术方案比较

| 方案 | 优势 | 限制 | 场景 |
|---|---|---|---|
| 本地 PDF 文本提取 | 不需 OCR；本地处理可避免上传。 | 只处理文本层，阅读顺序/表格可能错乱。 | 可搜索文本 PDF。 |
| 本地 OCR + layout parser | 原始图可留本地；产生文字和位置。 | 语言包、版本和扫描质量影响结果；表格/手写不稳定。 | 合成单据、批量个人预处理。 |
| 云端 VLM/API | 可联合理解页面布局和问题；可要求结构化结果。 | 上传、费用、保留和账户资格需按服务核验；仍需人工复核。 | 已获准非敏感资料。 |
| ChatGPT Plus/Work 交互上传 | 适于人工审阅/追问。 | 功能、模型、上传限制和组织数据策略随账户变化；不是 API 契约。 | 确认工作区允许后的个人资料。 |
| 本地预处理 + 选择性云端 | 可先裁剪/脱敏，只传必要页。 | 需审查派生文字、缩略图是否仍含敏感信息。 | 隐私与版面能力折衷。 |

优先尝试文本层；当空间布局对答案重要时才渲染/OCR/VLM。流畅回答不替代数字、单位、小数点和金额人工核对。

## 5. 贴合学习者需求的应用案例

**合成维修票据：**人工构造三张虚构票据页图，只含随机商店名、日期、金额、税额。结果 schema 包含 document_id、page、merchant、date、currency、subtotal、tax、total、evidence_ref、status。校验 subtotal + tax 与 total 是否一致，并说明容差。不要用真实 SAP 发票或同事报销单。

SAP 教学可用假发票字段测试日期格式、金额范围和小数精度等纯逻辑，但只能说明这些合成测试向量满足规则，不能证明真实 SAP 字段、权限或业务流程。

## 6. 公司阅读｜理论部分

先检查来源和授权，再判断：

1. 能否选中复制文字？可以时先提取，再检查阅读顺序。
2. 表格、印章、勾选框或相对位置是否影响答案？需保留页面图和位置证据。
3. 字段可否为空？区分 null、not-found、ambiguous、needs-review。
4. 金额、账号、SAP ID、合同条款等字段风险多高？高影响值需要人工复核并减少上传。
5. 输出验证了什么？JSON 可解析不证明字段来自原文，规则通过也不证明业务规则本身正确。

不可信文件中可能出现要求忽略指令的文字、二维码或链接。文档只是数据；不要自动执行宏、打开嵌入链接或调用工具。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- 未来个人 Windows；只用手工制作的合成票据。本课未安装 OCR 软件/包/模型，未上传文件，未调用 API。
- 如将来使用已有本地工具，只处理个人临时副本并记录版本。选择 ChatGPT/API/Work 上传前，核实账户/组织允许、数据控制、大小/格式限制、费用与政策。
- 停止条件：来源或许可不明，含真实个人/企业数据，有可执行附件/宏，或需上传至未批准服务。

### 操作步骤

1. 在个人临时目录手工制作三份合成票据：清晰文字、低对比扫描样式、一个有歧义字段。使用自造文档 ID。
2. 为每份列预期字段、字段来源页码/位置和必须人工核查项。结果表允许 null/ambiguous。
3. 纸面选择路线：可选文本则本地提取；无文字层则考虑本地 OCR；复杂表格才评估 VLM。记录数据位置，本课不运行任何工具。
4. 写 JSON schema 草案，明确金额类型、日期格式、币种枚举、null 语义和证据定位。自由文本不可作为唯一输出。
5. 对照合成页逐字段记录候选值、证据框、校验结果、人工复核角色/日期和最终值。歧义项标 needs-review。
6. 手工检查加总、日期、币种、重复虚构单号和缺失字段；将解析候选与人工修订分开记录。
7. 来源清单写文件名、合成声明、版本/hash 状态、处理工具版本、存储位置和清理方式；未计算的 hash 写 not-calculated。
8. 检查产物只含合成数据，并声明 OCR/VLM/API 和识别质量都未实测。

### 清理与回退

未来练习后仅清理本次合成临时目录。若使用云端，分别核查文件对象、历史记录、日志和备份范围；不能确认删除时不得上传敏感资料。

## 8. 常见错误及解决方案

- **扫描 PDF 提取空白 →** 没有文字层 → 只读确认页面是图像 → 评估本地 OCR 路线 → 未获许可/未安装时不下载，留待后续。
- **表格列顺序错误 →** 文本对象顺序不等于视觉布局 → 对照坐标和页面 → 使用版面分析或人工重建 → 金额/单位不确定则 review。
- **模型补齐缺失金额 →** schema 不允许空值或提示诱导完整输出 → 对照原页 → 允许 null/ambiguous 并要求证据 → 无法核对时不导出已确认值。
- **金额小数点或日期错 →** 低对比/格式区域差异 → 看原始区域和格式 → 人工更正并保留候选值 → 关键字段不可只依赖 OCR confidence。
- **JSON 合法但事实错误 →** schema 只校验格式 → 查原图证据 → 人工复核和交叉规则 → 无源证据就标无法验证。
- **将 Work 文件处理等同 API →** 产品入口不同 → 查当前产品/账号设置 → 对实际入口做独立评估 → 未知时只用本地合成样例。
- **上传后发现敏感 →** 上传前未分类 → 停止后续分享并查删除/报备要求 → 按安全政策处理 → 无法确认删除或访问范围时按潜在泄露处置。

## 9. 课后练习、参考答案与验收标准

**练习：**三张合成维修票据：一张未印币种，一张总额与小计/税额冲突，一张扫描模糊。设计 schema、证据表和人工核查流程，不运行 OCR/VLM。

<details><summary>展开参考答案</summary>

每条结果有 document_id、page、merchant、date、currency、subtotal、tax、total、evidence_ref、field_status、review_status。币种缺失写 null + needs-review；合计不一致保留候选并标 validation-failed，不自动修正；模糊字段标 ambiguous 并记录需查看区域。人工核对另记角色、日期和原因，不覆盖原输出。校验通过不证明票据真实，当前也没有运行识别器。

</details>

**验收标准：**三个样例都有来源/位置；缺失和歧义不被猜补；schema 和至少两项交叉规则明确；人工复核可追溯；数据路线清楚。不得把格式通过率写成识别准确率。

## 10. 知识延伸及跨领域应用

接 [AM-06-08](AM-06-08-local-cloud-hybrid-multimodal.md) 本地/云端分工和 [AM-04-07](../04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) 来源评测。可用于 SAP 教学合成发票或 ComfyUI 生成的虚构表单，但须重新建立字段金标准、来源和许可边界。企业财务、SAP 导出、合同、证件和录音都不是个人练习数据。

## 11. 官方参考资料、版本及核实日期

- [Images and vision](https://developers.openai.com/api/docs/guides/images-vision)：OpenAI API 当前图像输入/输出文档，未标版本；2026-12-08 核实。视觉能力不保证 OCR 字段准确。
- [File inputs](https://developers.openai.com/api/docs/guides/file-inputs)：OpenAI Responses API 当前文件处理文档，未标版本；PDF文本/图像和非PDF限制；2026-12-08 核实。仅限当前接口行为。
- [Tesseract quality guide](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html)：Tesseract 官方文档，软件版本未固定；图像/版面质量影响；2026-12-08 核实。
- [PyMuPDF Documentation](https://pymupdf.readthedocs.io/en/latest/)：PyMuPDF 官方最新版文档，包版本未固定；PDF文本和页面处理入口；2026-12-08 核实。安装前需核对版本、许可和依赖。

**待核实项：**本机 OCR 版本、账户文件权限、API费用/限额/数据控制及当前图像模型均未验证；2027 学习前复核。

### 实验与证据记录

- **检查项：** 合成图片/PDF结构化字段与人工复核表
- **状态：** not-run
- **日期：** 未运行
- **环境/版本：** 无 OCR/VLM/API 环境记录
- **操作或命令：** 未执行；未上传真实材料
- **预期结果：** 每字段有来源位置/空值状态及人工复核路径
- **实际结果：** 未运行
- **证据位置与限制：** 待合成练习填写；不声称模型准确率或数据策略已验证。

