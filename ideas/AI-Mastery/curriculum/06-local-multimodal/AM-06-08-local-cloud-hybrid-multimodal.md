---
id: AM-06-08
title: 本地与云端混合多模态流程
module: "06"
lesson: "08"
prerequisites: [AM-06-04, AM-06-06, AM-06-07, AM-07-05]
capability_tags: [MULTI, RESOURCE, SAFE, SYS]
reading_minutes: 45
practice_minutes: 75
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: File inputs | OpenAI API
    url: https://developers.openai.com/api/docs/guides/file-inputs
    source_version: "not-stated; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
  - title: Images and vision | OpenAI API
    url: https://developers.openai.com/api/docs/guides/images-vision
    source_version: "not-stated; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
  - title: Audio and voice | OpenAI API
    url: https://developers.openai.com/api/docs/guides/audio
    source_version: "not-stated; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
  - title: Data controls in ChatGPT
    url: https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt
    source_version: "Help Center article updated 2026-12-08; account/workspace behavior can change"
    checked_on: 2026-12-08
    source_type: official
  - title: Data controls in the OpenAI platform
    url: https://developers.openai.com/api/docs/guides/your-data
    source_version: "not-stated; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
  - title: ComfyUI repository README
    url: https://github.com/Comfy-Org/ComfyUI#features
    source_version: "default branch, commit not pinned; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
---

# AM-06-08｜本地与云端混合多模态流程

> 适用对象：需要在 Windows、家庭存储、ChatGPT/Codex 或 API 之间安排图片、PDF、语音和视频处理的学习者　理论阅读：约 45 分钟　个人实操：约 75 分钟（未运行）
> 能力映射：MULTI、RESOURCE、SAFE、SYS　前置课程：[AM-06-04](AM-06-04.md)、[AM-06-06](AM-06-06-image-pdf-structured-processing.md)、[AM-06-07](AM-06-07-speech-video-generative-media-workflows.md)、[AM-07-05](../07-security-resource-management/AM-07-05-data-boundaries-sap-synthetic.md)

## 1. 学习目标与前置知识

完成本课后应能依据敏感度、质量、延迟、费用、硬件和留存要求，决定各步骤在本地、家庭 NAS 或云端运行；设计本地预处理、最小上传、云端分析、本地校验/归档的分段架构；逐阶段记录工具、版本、输入输出、失败回退。

先修 [AM-06-04](AM-06-04.md)、[AM-06-06](AM-06-06-image-pdf-structured-processing.md)、[AM-06-07](AM-06-07-speech-video-generative-media-workflows.md) 和 [AM-07-05](../07-security-resource-management/AM-07-05-data-boundaries-sap-synthetic.md)。阅读无需账号。练习用人工合成数据，禁止企业/SAP/NAS 私密资料。最低验收：提交路线决策表与合成端到端记录，明确 not-run 步骤；不得把 ChatGPT Plus/Work、Codex 和 API 的账户资格或数据规则混为一谈。

## 2. 基本概念与专业术语

- **Local inference（本地推理）**：在自己控制的设备执行处理；还需考虑权限、日志、同步盘、插件和恶意文件。
- **Cloud inference（云端推理）**：数据或特征提交给托管服务；须核实服务、账号/组织政策、费用、区域、保留和删除边界。
- **Hybrid pipeline（混合管线）**：一个任务中不同步骤在不同环境运行，如本地脱敏、云端解释、本地校验。
- **Data minimization（数据最小化）**：只传完成任务所需的数据。
- **Data residency / retention（数据驻留/保留）**：数据处理位置及保留期；聊天记录、API 文件对象、滥用监控日志和备份是不同对象。
- **Privacy boundary（隐私边界）**：哪些人/服务能访问原件、OCR 文本、metadata 和结果。
- **Latency / throughput / cost（延迟/吞吐/成本）**：响应时间、单位时间任务量、现金和设备开销；须以实测和当前价格表核验。
- **De-identification（去标识化）**：移除或替换直接标识符；不能保证不会从组合字段重新识别。
- **Fail-closed / fallback（失败关闭/回退）**：服务不可用、许可不明或质量不足时停止或转人工，不自动转发给未知服务。

## 3. 底层运作原理

混合管线须为每次跨边界传输设立门：

~~~text
合成/公开输入
  ↓ 本地检查、缩放、脱敏、抽取必要字段
  ↓ 出站门：数据分类 + 最小化 + 目的地批准
可选云端图像/音频/文件服务
  ↓ 返回：schema 校验 + 来源核对 + 人工质检
本地：保存批准后的派生物 / 清理临时文件
~~~

派生结果也可能泄露：OCR 会提取地址，缩略图还会带人脸，转录摘要可能识别说话人。路由决策要覆盖原件、裁剪图、OCR 文本、prompt、请求、错误日志、返回结果、临时文件和备份，而非只看原件。ChatGPT Plus、Work、Codex UI/工具及 API 是不同入口；一处账户设置不能自动适用于另一处。

截至核实日，OpenAI API 文件指南描述的 PDF 输入行为、格式/大小和对应端点限制只适用于当前文档中的 API 路径，不能泛化为 ChatGPT 上传行为。ChatGPT 数据控制帮助页说明可用控制取决于登录状态、计划、账号及 workspace 设置；API 平台文档又按 endpoint、application state、abuse monitoring 和组织资格区分。遇到不确定处，使用合成数据并停止外传。

## 4. 主流工具及技术方案比较

| 路线 | 控制性 | 质量/资源边界 | 使用条件 |
|---|---|---|---|
| Windows 本地（含 ComfyUI） | 原件可留本机；仍需查插件、遥测、同步和本地日志。 | 受 RTX 4060 8GB、RAM、磁盘、驱动、模型许可及配置限制；不能保证容量。 | 隐私优先且资源/许可已核验。 |
| 家庭 NAS + PC | 可在家庭网络存档/共享。 | DXP4800 SKU、UGOS、共享权限、网络、休眠及备份策略须实查；不等于隔离环境。 | 经核实家庭 ACL/备份后作受控存储。 |
| ChatGPT Plus/Work 交互式处理 | 人工提问与复核方便。 | 上传能力、模型、工作区数据规则依账户/组织变化；不等于 API 权限。 | 先确认当前产品入口、组织政策、隐私控制。 |
| OpenAI 或其他云 API | 可用托管视觉/语音能力，减少本机推理要求。 | 文件外传、价格、保留、地域、endpoint 支持按具体服务和账户核实。 | 仅处理已获准数据，且费用/数据控制清楚。 |
| Codex Skills/CLI/API/MCP 接本地/云工具 | 可串起可审阅的处理步骤。 | 每个 tool/server 的执行位置、权限、文件范围和数据去向须查；名称不证明本地化。 | 最小授权、先 dry-run、人工审核输出。 |

先按数据隐私/许可排除不合适路线，再比较质量、延迟和成本。服务价格、数据留存或删除机制未知时，不写承诺，也不自动切换目的地。

## 5. 贴合学习者需求的应用案例

**合成 SAP 培训票据与讲解片段：** 本地制作虚构票据和虚构旁白草稿；本地检查文件属性；若确有云端视觉分析需求，只发送合成页面；返回 JSON 在本地做 schema 校验；ComfyUI 本地生成示意图；编辑器本地合成。记录输入/输出、版本、许可证、处理位置和核查点。这里仅为设计，不调用服务、生成媒体或测性能。

SAP 案例不上传真实 ABAP 或业务数据，改用人工构造源码。RTX 4060 8GB 只是设备清单起点，不证明任何模型可运行。DXP4800 仅能在家庭场景核实确切 SKU、UGOS、权限、备份后作为存储使用；不开放公网入口。

## 6. 公司阅读｜理论部分

对每步填写决策字段：

| 检查问题 | Windows 本地 | 家庭 NAS | 云/API/工作区 |
|---|---|---|---|
| 数据是否允许进入？ | 本机用户/同步/插件权限 | 家庭账户与 ACL | 组织政策、产品入口和处理条款 |
| 依赖是什么？ | GPU/驱动/模型/磁盘 | SKU/固件/网络/共享设置 | 账户/API权限/费用/模型 |
| 怎么核验？ | 本地文件和日志 | 共享证据与备份 | schema/来源/request记录/人工核查 |
| 如何清理？ | 临时目录/回收站/备份 | 快照/复制/回收站 | 文件对象、会话、日志、备份要分别核查 |

若包含企业/身份数据而服务授权不明，禁止上传；若本地模型/许可未知，用合成材料，不下载权重；若云质量是必要条件，先确定获准字段、目的地、保留与成本。返回无证据或校验失败时转人工，不自动写入 GitHub/NAS/SAP。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- 个人 Windows；当前不登录/上传 ChatGPT、Work、Codex、MCP、ComfyUI、NAS 或 API；不安装或下载模型/节点/媒体。
- 仅用虚构票据 JSON、虚构语音文字和虚构图像描述。无企业资料。
- 后续如实测服务，先核实组织许可、文件限制、模型版本、价格、数据控制、区域/保留、API key 管理与撤销。不清楚则不外传。

### 操作步骤

1. 定义三条合成输入：虚构维修票据、虚构短语音转录稿、虚构 ComfyUI 图像描述。记录数据类别、来源、许可、格式和预期字段。
2. 为每条分别画本地路线和云路线：本地抽取/脱敏→受控出站门→可选云分析→本地校验。每个越界箭头标服务名和授权依据；未核实写 unknown。
3. 列数据最小化字段：必需字段、可删除字段、可替换 synthetic ID 字段，以及摘要/脱敏后剩余的重识别风险。
4. 制作服务核查清单：产品入口（Plus/Work/Codex/API/ComfyUI partner node）、账号/workspace、允许数据类别、格式/大小、费用/额度、保留/删除、日志/备份。当前不登录或发请求。
5. 制定返回校验：PDF 查页码/证据位置；语音查专名/时间戳；ComfyUI 查 workflow、模型/节点和 metadata。任何输出都不可自动覆盖源文件或写回系统。
6. 分别记录本地/云/人工选择理由及资源、网络、费用、质量状态。未测量的指标写 not-measured。
7. 写错误分支：服务无响应、超预算、权限不足、schema 错、节点不可用、分级不清时，转 blocked/manual review，不自动改投其他服务。
8. 给原件、派生 OCR、日志、上传对象、输出副本与备份各列清理 owner/方法。本课没有创建或删除文件，状态仍 not-run。

### 清理与回退

练习只产出路由表。未来云实验须使用合成文件，分别记录文件对象/临时请求/会话/日志清理证据及其未知边界。撤销 key、停用 webhook、停本地 server 和删工作流依赖是不同动作，不用一个动作宣称全链路清除。

## 8. 常见错误及解决方案

- **有 Plus/Work 就等于能调用 API →** 混淆订阅和开发者 API → 查当前产品入口/组织设置 → 只用实际获准的入口 → 未知就采用本地合成设计。
- **OCR 文本上传后就匿名 →** 仍含账号、地点、日期组合 → 按字段与背景检查 → 最小化或替换合成 ID → 重识别风险不清则不外传。
- **NAS 在家就自动安全 →** 弱口令、共享权限、远程暴露/备份会改变风险 → 查 SKU/固件/ACL/网络 → 最小权限和家庭 LAN → 未核实不作安全结论。
- **本地失败就自动 fallback 云端 →** 路由器绕过数据授权 → 检查自动切换逻辑 → 默认停止并人工选择 → 无云端批准不回退。
- **删本地原件即全链路删除 →** 云对象、会话、日志或备份可能仍在 → 按服务/endpoint 查保留机制 → 逐层处理并记录证据 → 无法证实时说明未知。
- **schema 合法就代表内容真实 →** 类型验证不是事实验证 → 对照原始证据 → 人工复核关键字段 → 缺原件时标无法核实。
- **只比较模型价钱 →** 忽略传输、失败重试、存储、人工复核和设备成本 → 分列一次性/持续成本 → 在批准环境实际测量 → 未测就不做预算承诺。

## 9. 课后练习、参考答案与验收标准

**练习：**为合成票据、合成旁白文本、ComfyUI 图像描述做本地、NAS、云/API 三路由比较，标注数据边界、质量核验、成本/延迟证据、回退、删除与未测项目。

<details><summary>展开参考答案</summary>

票据优先本地文本/OCR；若确需云端，仅发送合成样本，并先核对入口和数据政策。旁白先用有许可的本地路线做设计；云转录需核实服务/文件限制/费用和素材授权。ComfyUI 图像若本地许可模型与资源可确认则可本地计划；未知时保持 not-run，不自动切 partner/API node。NAS 只作为权限/备份已核实的家庭存档选项。所有路线记录版本、输入、输出、授权和删除边界。本答案是设计模板，不是性能测量。

</details>

**验收标准：** 有数据分类/来源、处理位置、准确的产品入口、权限/账户核查、资源/费用/保留、质量验证和回退；至少一个“未知就停止”分支；Plus/Work/Codex/API 不混用；未测项标 not-measured/not-run。

## 10. 知识延伸及跨领域应用

此课把 [AM-06-05](AM-06-05-comfyui-workflows-nodes-resources.md) workflow manifest、[AM-06-06](AM-06-06-image-pdf-structured-processing.md) 字段复核、[AM-06-07](AM-06-07-speech-video-generative-media-workflows.md) 媒体检查放到一个端到端架构。[AM-08-06](../08-ai-system-integration/AM-08-06-end-to-end-workflow.md) 可再组合个人 PC、NAS 和本地服务；[AM-07-06](../07-security-resource-management/AM-07-06-api-cloud-local-costs.md) 需另行核算资源/成本。SAP 只用人工合成源码和数据做离线纯逻辑检查，不用个人云账户上传企业代码。Skills、CLI、API、MCP 各自核实执行位置与数据出口。

## 11. 官方参考资料、版本及核实日期

- [OpenAI File inputs](https://developers.openai.com/api/docs/guides/file-inputs)：API 当前文件输入指南，版本未注明；接口间处理差异；2026-12-08 核实。不能泛化到 ChatGPT UI。
- [OpenAI Images and vision](https://developers.openai.com/api/docs/guides/images-vision)：API 图像输入/输出指南，版本未注明；2026-12-08 核实。模型行为动态，不能当账户可用证明。
- [OpenAI Audio and voice](https://developers.openai.com/api/docs/guides/audio)：API 音频路径指南，版本未注明；2026-12-08 核实。
- [Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt)：OpenAI Help Center 当前账户数据控制指南；说明设置取决于账户/计划/workspace；2026-12-08 核实，未来重查。
- [Data controls in the OpenAI platform](https://developers.openai.com/api/docs/guides/your-data)：API endpoint / application state / data retention 官方指南，版本未注明；2026-12-08 核实。API 数据留存不可套用于消费端订阅。
- [ComfyUI repository README](https://github.com/Comfy-Org/ComfyUI#features)：Comfy-Org 官方默认分支，commit 未固定；2026-12-08 核实；功能列表不是硬件或账户资格的验证。

**待核实项：** 用户当前 ChatGPT Plus/Work/Codex 功能和管理设置、API/ComfyUI partner node 资格及费用、保留/删除、GPU/驱动、NAS SKU/UGOS均未在本机确认。2027学习前按实际入口重查，并遵守组织政策。

### 实验与证据记录

- **检查项：** 合成多模态本地—云端路由设计
- **状态：** not-run
- **日期：** 未运行
- **环境/版本：** 未登录产品账户，未运行本地模型/ComfyUI，未连接 NAS/API
- **操作或命令：** 未执行；未上传
- **预期结果：** 决策表记录权限、资源、费用、质量、数据位置、回退和未执行项
- **实际结果：** 未运行
- **证据位置与限制：** 待合成练习；不是账户权限、数据控制、模型对比或端到端测试报告。

