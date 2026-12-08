---
id: AM-06-07
title: 语音、视频与生成媒体流程
module: "06"
lesson: "07"
prerequisites: [AM-06-05, AM-07-05]
capability_tags: [MULTI, LOCAL]
reading_minutes: 40
practice_minutes: 70
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: Audio and voice | OpenAI API
    url: https://developers.openai.com/api/docs/guides/audio
    source_version: "not-stated; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
  - title: Speech-to-text | OpenAI API
    url: https://developers.openai.com/api/docs/guides/speech-to-text
    source_version: "not-stated; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
  - title: FFmpeg Documentation
    url: https://ffmpeg.org/documentation.html
    source_version: "current docs; exact build not pinned"
    checked_on: 2026-12-08
    source_type: official
  - title: ComfyUI repository README
    url: https://github.com/Comfy-Org/ComfyUI#features
    source_version: "default branch, commit not pinned; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
---

# AM-06-07｜语音、视频与生成媒体流程

> 适用对象：想把录音、字幕、生成和剪辑拆成可追踪步骤的学习者　理论阅读：约 40 分钟　个人实操：约 70 分钟（未运行）
> 能力映射：MULTI、LOCAL　前置课程：[AM-06-05](AM-06-05-comfyui-workflows-nodes-resources.md)、[AM-07-05](../07-security-resource-management/AM-07-05-data-boundaries-sap-synthetic.md)

## 1. 学习目标与前置知识

完成本课后你应能将媒体任务拆成素材授权、转码/抽帧、ASR（Automatic Speech Recognition）、人工校正、字幕、配音/生成、剪辑合成与质量检查；为每一步记录输入输出格式、工具/模型、处理位置和失败回退；为 RTX 4060 8GB 制定资源核验清单，不预言可运行；检查字幕同步、音画、响度和生成内容标识。

先修 [AM-06-05](AM-06-05-comfyui-workflows-nodes-resources.md) ComfyUI 工作流及 [AM-07-05](../07-security-resource-management/AM-07-05-data-boundaries-sap-synthetic.md) 内容/素材权利边界。练习只使用虚构文字脚本，无须录音、摄像头、付费 API 或新软件。最低验收：提交非敏感样例流程图和质检单，指出转录、字幕、生成和导出哪些步骤尚未执行。不得用用户/员工/客户/第三方未授权的声音或影像。

## 2. 基本概念与专业术语

- **ASR / transcription（语音识别/转录）**：将音频转换为文字；专有名词、数字、口音和标点可能错。
- **Diarization（说话人分离）**：标注不同片段可能由谁说，不必然识别真实身份。
- **Timestamps / alignment（时间戳/对齐）**：让词或句片段对应播放时间；文字正确不代表时码准确。
- **Subtitle / caption（字幕/说明字幕）**：文本与播放时段相连；caption 还可能包括音效描述，具体规范依发布平台。
- **TTS（Text-to-Speech）**：文字转语音；模拟真实人物声音需授权和明确披露。
- **Frame rate / time base（帧率/时间基）**：表示帧和时间的换算；转码、剪切或 VFR 可能导致不同步。
- **Codec / container（编码/封装）**：编码决定压缩表示，容器组合视频、音频、字幕及元数据；扩展名不能证明具体编码。
- **Generative media（生成媒体）**：模型生成或编辑音频、帧、视频、图像；各阶段可能有不同模型、许可证。
- **Quality checkpoint（质检点）**：按清单检查内容、同步、音量、尺寸、黑帧/静音、来源和披露。

## 3. 底层运作原理

媒体流程连接多条时间轴：音频波形 → ASR 文本及时间片段 → 人工校正 → 字幕 cue；视频帧 → 选段/生成/编辑 → 编码；最后把音轨、画轨和字幕封装并播放检查。

~~~text
获授权素材 → 元数据/时长检查 → 转码或切片
  ├─ audio → transcription → 人工校字/时码 → SRT/VTT
  └─ video/images → edit/generate → 镜头与许可审查
                    ↓
           对齐字幕/音轨/画面 → 导出 → 播放质检
~~~

ASR 可处理已录音文件，也可处理实时流；应按真实任务区分文件转录、实时转录、TTS 和 voice agent。核对语种、专名、数字、否定词、重叠说话及时间戳。FFmpeg 可执行转码和滤镜，但命令返回成功不等于剪辑语义、许可和成片质量合格。ComfyUI 可用节点组织图像/视频/音频生成流程，模型、节点、授权和显存需逐项核实。

## 4. 主流工具及技术方案比较

| 方案 | 优势 | 边界 |
|---|---|---|
| 本地编辑器 + FFmpeg | 文件可留在本机，转码/字幕等步骤可复现。 | build、codec、参数和许可要核实；复杂剪辑需人工播放检查。 |
| 本地 ASR/生成模型 | 可离线处理，减少上传。 | GPU/许可/语言准确度和输出质量要实测；8GB 显存不保证可运行。 |
| 云 ASR/TTS/视频 API | 免于本机承担全部推理，可按任务选服务。 | 上传、费用、时长/格式、保留和模型退役需核实。 |
| ComfyUI 工作流 | 节点图便于查看生成步骤。 | 自定义/API 节点可能联网收费；依赖需版本登记。 |
| 桌面 NLE（非线性编辑器） | 人工校对、多轨剪辑直观。 | 插件和商业授权需检查，软件本身不验证转录真伪。 |

OpenAI 音频文档当前把 file transcription、live transcription、TTS 等作为不同路径；产品名和停用时间动态变化。不要将某 model ID 写死为长期建议。ChatGPT Plus/Work 订阅也不自动代表开发者 API 权限或相同数据策略。

## 5. 贴合学习者需求的应用案例

**合成学习短片 storyboard：** 用虚构角色/地点写 10 秒脚本，人工标注镜头和字幕；可在获许可前提下用已有 ComfyUI 模型生成一张草图。若以后合成旁白，先查服务的声音许可、AI 披露、费用和留存。最后人工编辑并检查。当前案例仅为流程设计，没有生成音频/视频。

如打算本地 ComfyUI + RTX 4060 8GB，先记录已安装模型/节点、分辨率、帧数、精度和驱动，后续真实运行再判断能力；不引用网络上的单次速度数据代替本机证据。NAS 仅作个人归档，需要核查家庭权限和备份。

## 6. 公司阅读｜理论部分

按内容、技术、授权三条线阅读：

- 内容：原话是否准确？人名、型号、数字和否定词如何复核？
- 技术：时长、帧率、时间码、采样率、编码和字幕轨是否兼容？
- 授权：声音、音乐、图片和视频来源是否许可？AI 合成如何披露？

为每一步设 checkpoint：素材清单、转录错字表、字幕抽查、音画/响度播放、导出元数据和生成内容声明。无实际环境时标记待执行；API 成功响应不证明最终媒体质量。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- 个人 Windows；当前只设计流程，不录音、下载、安装或运行 FFmpeg、ComfyUI、模型、节点、媒体或 API。
- 未来练习只用原创、已授权或合成素材；不上传会议/同事/客户音视频、企业屏幕或真实 SAP 操作。
- 先核对编辑器/编解码器版本与许可。API 费用、隐私、组织策略和删除规则不明时不上传。

### 操作步骤

1. 写一段不超过 10 秒的虚构脚本，给每句标说话人角色与字幕起止时间；不录制真人。
2. 建资产表：asset ID、来源/作者、授权/生成说明、版本、处理位置、预期发布范围；未确认素材状态写 not-approved。
3. 画输入输出图：脚本→字幕草案→可选 TTS/ASR→人工校对→画面生成/剪辑→合成导出→播放质检；标注每个本地/云端边界。
4. 设计三条字幕 cue，检查开始早于结束、时段不超过总时长、无覆盖或明显漏句。仅做纸面数据，不创建媒体文件。
5. 为 ASR 设计复核表：专名、数字、同音词、否定词、说话人、语言切换、时码漂移；错误须标回原始片段。
6. 写导出前检查：画幅/分辨率/帧率、音轨采样率/声道、字幕轨、黑帧/静音、片头片尾、metadata。
7. 设计 AI 内容披露和来源标注，记录模型/工作流版本；发布规则按目的地、地区和用途另核。
8. 将每项标为已运行/计划/未验证。当前所有媒体质量、耗时、显存与 API 项保持 not-run。

### 清理与回退

日后仅清理本次个人合成目录。停止本地应用后核对准确路径；不批量删除 ComfyUI 输出/NAS 数据。云处理时分别核查上传对象、历史记录、日志和备份，不把删除本地文件说成所有副本已删除。

## 8. 常见错误及解决方案

- **字幕错拍 →** 长文件切片、VFR 或时间基差异 → 对照音轨和时间戳 → 校正字幕后从头播放 → 未播放则标待验证。
- **ASR 错专名/数字 →** 口音、噪声、缩写或语言模型偏差 → 对照音频/脚本 → 人工校字 → 不以流畅代替准确。
- **转码无音轨/文件异常 →** 流映射或封装参数不当 → 查流信息并在播放器复核 → 明确输入流和目标编码再设计 → 保留原件，不覆盖。
- **未经授权克隆声音 →** 将参考音频当普通提示素材 → 核实来源和授权 → 改用许可明确的合成声音并披露 → 无同意不上传/生成。
- **GPU OOM/速度慢 →** 帧数/分辨率/模型超过当前设备能力 → 记录失败节点、资源和版本 → 缩小任务或重新规划位置 → 未实测不作性能声称。
- **ComfyUI API node 外发素材 →** 工作流有远端节点 → 只读查 node/服务和凭据引用 → 禁用外传支路 → 费用和上传规则未确认不运行。
- **生成画面被误当真实记录 →** 未披露合成 → 审看片尾和发布说明 → 标注生成内容和来源 → 可能造成误导时停止发布。

## 9. 课后练习、参考答案与验收标准

**练习：**为 30 秒虚构教程写流程图、素材来源表、字幕校验表和导出质检单，预设“名称听错”“字幕晚 500 ms”“无授权音乐”三种故障。

<details><summary>展开参考答案</summary>

名称听错：对照原始音轨/脚本，保留更正版本；字幕晚 500 ms：在字幕编辑阶段修正，再从头到尾播放复核；无授权音乐：阻断并替换为许可明确素材，不先用后补授权。每步记录工具/版本/输入输出/位置/失败点。未有实际音频视频运行时，保持 not-run。

</details>

**验收标准：**区分转录、字幕、生成、剪辑、导出；覆盖授权/披露、同步、音视频编码和隐私；素材为原创/合成/授权；未运行不称生成或验证通过。

## 10. 知识延伸及跨领域应用

衔接 [AM-06-05](AM-06-05-comfyui-workflows-nodes-resources.md) ComfyUI 依赖与 [AM-06-08](AM-06-08-local-cloud-hybrid-multimodal.md) 本地/云路由。多角色 AI-Workflow 的媒体任务也需明确输入权限、文件版本、审核人和最终发布责任。SAP 培训素材只用合成界面与 ABAP 示例，不录制公司屏幕/会议。

## 11. 官方参考资料、版本及核实日期

- [Audio and voice](https://developers.openai.com/api/docs/guides/audio)：OpenAI API 当前音频路径指南，版本未注明；比较转录、Realtime、TTS 和 voice agent；2026-12-08 核实。
- [Speech-to-text](https://developers.openai.com/api/docs/guides/speech-to-text)：OpenAI 当前转录指南，版本未注明；区分录音文件和实时流；2026-12-08 核实。页面列出的旧模型停用计划会动态变化，正式实践前重查。
- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)：FFmpeg 官方文档入口，build 未固定；转码/滤镜参考；2026-12-08 核实；核对本机 build/编解码许可。
- [ComfyUI repository README](https://github.com/Comfy-Org/ComfyUI#features)：Comfy-Org 官方仓库默认分支、commit 未固定；当前多模态工作流能力范围；2026-12-08 核实。功能清单不证明本机模型可运行。

**待核实项：**本机编辑器/FFmpeg build、媒体模型许可、RTX4060 8GB 资源、API/订阅资格/费用与数据政策均未验证，学习前复查。

### 实验与证据记录

- **检查项：** 合成媒体流程图及字幕/音画质检设计
- **状态：** not-run
- **日期：** 未运行
- **环境/版本：** 未运行任何媒体工具或模型
- **操作或命令：** 未执行；未录制或上传真实媒体
- **预期结果：** 形成可追踪流程和失败点清单
- **实际结果：** 未运行
- **证据位置与限制：** 待个人练习时填写；没有转录准确率、画质、耗时或 GPU 实测数据。

