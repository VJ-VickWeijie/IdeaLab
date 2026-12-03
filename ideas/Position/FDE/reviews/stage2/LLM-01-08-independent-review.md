# LLM-01～08｜第六组集中独立审查记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 审查范围：Knowledge-Index 顺序34–41，LLM-01～LLM-08。
- 审查基线：分支 `fde-kb-v1-stage2-review-20261203` commit `a955be9ce82df614f70f865e67f7ad25056d8425`。三名独立审查者直接读取各篇原文；blob SHA 见逐篇记录。未先查看其他角色结论，未修改仓库或运行示例。
- 变化性来源核验：模型 tokenizer、上下文窗口、API 参数、结构化输出、多模态支持、价格和区域策略会变；三名审查者对照官方模型文档、指南、价格页，并确认正文没有硬编码易变能力/价格，且要求按目标模型实时核实。注意：具体模型是否支持图像/音频/视频、输入限制/计量须在实施时查目标模型页面。
- 来源：[OpenAI models](https://platform.openai.com/docs/models)、[pricing](https://platform.openai.com/docs/pricing)、[Structured Outputs guide](https://platform.openai.com/docs/guides/structured-outputs)、[Attention Is All You Need](https://arxiv.org/abs/1706.03762)、[Pillow ImageOps.exif_transpose](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html)、[ImageMagick EXIF orientation guidance](https://usage.imagemagick.org/photos/)。

## 逐篇独立审查结果

### LLM-01｜Token 与 Tokenizer

- 路径：`ideas/Position/FDE/knowledge/LLM/LLM-01.md`
- 原文 blob SHA：`3fea5085c180575afd9a25a1cc91f68a54061630`
- 三角色均未发现需分级问题。正文区分 token/token ID/字符、按模型 tokenizer/API usage 估算消息/工具/多模态载荷预算，不将字符数或 token 比率写成通用换算。
-动态的计费、usage 字段和 tokenizer 应按目标模型及日期核验；正文已标明。

### LLM-02｜Transformer 与 Attention

- 路径：`ideas/Position/FDE/knowledge/LLM/LLM-02.md`
- 原文 blob SHA：`961b0f57892d85707c7bee210cac2c8d3f488b9a`
- 三角色均未发现需分级问题。简化的 Q/K/V 缩放点积、因果 mask、decoder-only 自回归训练/推理解释准确；attention 权重不等于人类可读因果解释；练习和验收与目标一致。

### LLM-03｜训练、推理与微调

- 路径：`ideas/Position/FDE/knowledge/LLM/LLM-03.md`
- 原文 blob SHA：`19fe4d6c5472a35f37cfd64d8d264d0b9b784bca`
- 三角色均未发现需分级问题。预训练/SFT/偏好对齐/推理区分，微调不替代业务评测、数据治理、实时检索或服务端授权；流程包含独立评测、灰度和回滚。平台能力及数据政策未作固定承诺。

### LLM-04｜上下文窗口

- 路径：`ideas/Position/FDE/knowledge/LLM/LLM-04.md`
- 原文 blob SHA：`e75fd7abf2d0acbc554e5fea880e8428fda7dff8`
- 三角色均未发现需分级问题。预算覆盖输入各组成、工具、多模态、输出与余量，按负载分位看使用；容量不等于有效记忆，超限不应静默删授权约束。具体窗口与用量需按模型当前页面核对。

### LLM-05｜采样与输出稳定性

- 路径：`ideas/Position/FDE/knowledge/LLM/LLM-05.md`
- 原文 blob SHA：`9ba3efa8dcef5a3faea09ddb2cb6a0390b6cd778`
- 三角色均未发现需分级问题。temperature/top-k/top-p、重复性、格式和事实准确性区分恰当；低温或确定性模式不被说成事实保证；练习要求校验、评测与人工门槛。具体参数名称/默认值需查目标 API。

### LLM-06｜模型选型

- 路径：`ideas/Position/FDE/knowledge/LLM/LLM-06.md`
- 原文 blob SHA：`d0c7a31f2e309faa18ccd9cbafcdf04e8c387c02`
- 三角色均未发现需分级问题。选型涵盖质量、失败代价、P95、可靠性、总成本、治理/数据驻留、供应商退出；以端到端代表性任务评测，不以榜单或型号宣传代替验证。未硬编码模型/价格/区域事实。

### LLM-07｜结构化输出

- 路径：`ideas/Position/FDE/knowledge/LLM/LLM-07.md`
- 原文 blob SHA：`4fce7526a229bf865d7e7c47cc56ad0b4dc93ef7`
- 三角色均未发现需分级问题。schema 约束形状而非真实/授权/业务正确；校验流程覆盖拒绝、截断、结构与实体/权限/证据验证；工具调用与结构化输出区分清楚。模型接口支持需接入时核对官方资料。

### LLM-08｜多模态模型

- 路径：`ideas/Position/FDE/knowledge/LLM/LLM-08.md`
- 原文 blob SHA：`2a3ebfa4ccc13cc929ee2804966a510a9fd0a4dd`
- 学习者/编辑：未发现需分级问题；指出案例对图片/音频输入不可信、权限、脱敏、事务码确认和读写边界处理充分。
- 资深 FDE/交付发现：
  - **Suggestion｜EXIF 方向校正应早于清除元数据**。位置：“企业案例”照片处理。若图像方向存于 EXIF Orientation，先剥除 EXIF 可能失去旋转信息，影响 OCR/铭牌识别。建议先应用方向，再移除元数据；或要求解码器自动应用方向。Pillow 官方 `exif_transpose` 将图像按 orientation 转换并移除方向信息，ImageMagick 文档也建议在 strip 前 auto-orient。
- AI/软件/安全审查者发现：
  - **Suggestion｜元数据清理不能替代内容级敏感信息处理**。案例正文第11、19行其他位置已一般性提醒客户现场影像脱敏、检查屏幕数据，但“清除照片 EXIF”一项容易被窄读为已完成隐私脱敏。建议在企业案例中并列要求：检查/裁剪或遮挡可见人员、编号、屏幕及背景；音频对话/告警音转写内容同样检查敏感信息和授权范围。
- 汇总处理决定：将两项合并成该篇一项 Suggestion，修订案例：先按方向信息正规化图像，再移除元数据；另加图像可见内容、音频转写内容的数据/权限检查。这是案例边界具体化，不是对其一般安全章节的反向否定。
- 动态核验：实际模型模态、文件格式、大小/时长限制及计费必须查目标模型当期官方页面，文章已有提醒。

## 汇总与修订前状态

- Blocker：0；Major：0；Minor：0；Suggestion：1（LLM-08，含图像方向处理顺序与内容级敏感信息两点）。
- 其余七篇三角色均无发现级问题。作者自检不计独立审查。第一轮审查先完成并留痕，随后再修订。
- 未调用模型/API，未测试 tokenizer、视觉/音频识别、输出 schema、产品价格或性能；文稿级来源核验不代表目标服务验证。所有文章状态保持 Draft，Owner Accepted 未改变。


## 修订与复验记录（2026-12-03）

- LLM-08 最终修订提交：`149e2a51a86c651dc6f2f4eeed75b91b2a3d5172`；文件 blob SHA：`3b143b31670094acebfcd0914b452562ab993d76`。
- 学习者/编辑、资深 FDE/交付、AI/软件/安全三角色均直接回读最终文章并确认通过：先按 EXIF Orientation 正规化方向再清理敏感元数据；另检查图像可见人员/设备编号/屏幕/背景和音频/转写内容中的敏感信息，并按授权政策遮挡、裁剪或拒收。案例、练习和验收目标一致；未发现新问题。
- Pillow `ImageOps.exif_transpose` 官方文档说明按 Orientation 转置图像并移除方向数据；ImageMagick `-auto-orient` 文档说明先使用方向信息自动旋正。图像具体解码/转换行为需按所用工具版本验证。
- 本组初审统计：Blocker 0、Major 0、Minor 0、Suggestion 1；Suggestion 已关闭，最终未解决问题0。LLM-01～08 仍为 Draft，Owner Accepted 未改变。
- 未调用模型/API，未使用真实客户影像、音频或数据；未验证目标多模态模型的输入限制、精度、价格或性能。
