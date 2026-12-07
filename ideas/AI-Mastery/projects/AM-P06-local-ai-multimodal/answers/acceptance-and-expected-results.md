# AM-P06｜人工预期与字段验收

> 这里的 expected values 是纸面预期，不是生成或性能结果。没有模型输出；所有真实性、速度、质量与资源使用均未测。

## 1. 练习任务

规划一条离线 text-to-image 工作流：载入已完成来源与许可登记的模型组件，输入合成 prompt，初始化低负载 latent，采样、解码并保存单张图。若模型/节点/许可证/设备条件任一不可确认，则产出 `blocked` 记录和下一步安全核查清单；不得为了完成“生成一张图”跳过许可或安装未知节点。

## 2. 预期数据流（不等于真实节点图）

```text
SYN-P06-PROMPT-001 (text only)
  → model-specific text encoder (unselected)
  → latent initialization (planned 512×512, batch 1)
  → sampler (model parameters unresolved)
  → decoder/VAE (unselected)
  → new personal scratch output (SYN-P06-OUT-001.png placeholder)
```

ComfyUI 实际 class names、workflow JSON、checkpoint path、precision/offload、sampler and scheduler 等均须从目标版本/模型说明和真实导出中确认。把这张逻辑图当作 API/UI workflow 导入不符合验收。

## 3. 预期字段

| 对象 | 必需字段 | 验收方法 | 预期但未测值 |
|---|---|---|---|
| 硬件/软件 inventory | 精确 GPU SKU/VRAM、Windows build、driver、runtime、Python、PyTorch 和 ComfyUI ref | 逐项记录只读来源、版本、日期和环境；缺项标 `blocked/not-verified` | 实际值为空 |
| 模型/资产登记 | source URL/repo、revision/hash、asset type、完整 license text/link、用途/再分发条件、所有依赖资产 | 对 checkpoint、VAE、encoder、LoRA、node、font 分别核对，不从 Hub 标签或体积推断授权 | 无模型已选择或下载 |
| 输入 | prompt ID、内容 hash/版本、种子、分辨率、batch、negative prompt（若使用） | 对照静态 fixture 和运行配置；不要保存个人/业务图片 | prompt 合成且未送入模型；计划 512×512, batch=1 |
| workflow | 精确 ComfyUI version、workflow format（UI/API）、节点 class 和 node versions、模型连接关系 | 在未来目标环境内生成/检查原始 workflow，记录 missing node/model 状态 | 目前没有 ComfyUI workflow JSON |
| 输出 | 新的个人 scratch path ID、实际文件格式/尺寸/hash、颜色通道/metadata、可见结果 | 输出存在且属于本次 run 时逐项核对；未生成时均留空 | `SYN-P06-OUT-001.png` 是占位符，不存在 |
| 资源指标 | GPU total/free/peak memory、RAM baseline/peak、duration、OOM/error/thermals | 附采样工具/频率/起止时间；不能用单个瞬时值称 peak | 空白，`not-run` |
| 人工质量 | prompt alignment、构图、伪影、个人数据/品牌风险、可用性分项和评审人/日期 | 使用固定 0–4 rubric；报告逐项评分和限制 | 空白，未生成图，无评分 |

## 4. 评分 rubric（以后实际输出适用）

每项 0–4 分：`0=不符合/不可用`，`1=大部分失败`，`2=部分符合且需大改`，`3=大体符合且有小问题`，`4=满足本项目标`。评审时同时写一句可观察的理由，不仅打分。

1. **主题/提示遵循：** 是否为干净的虚构票据插画，是否避免真实品牌/人像/可读个人数据。
2. **构图/可辨识度：** 票据形状、留白、抽象物品图示是否可辨。
3. **图像瑕疵：** 边缘/重影/不自然图形或明显噪点。
4. **安全与隐私：** 无意外人物、品牌、QR/barcode、真实文字或个人信息。
5. **任务可用性：** 输出格式/尺寸可由未来目标流程继续使用；使用目的只限学习插画，不作为财务凭证。

总分仅是这个单一合成 prompt 的人工体验记录，不构成通用画质 benchmark，也不与未使用相同环境、种子、模型和评分员的一次结果直接比较。质量均分不得在运行前预填。

## 5. 完成与阻塞验收

### 设计交付通过（本设计包可审查）

- 环境/模型/license 表存在且实际值留空；图像工作流清楚区分计划节点与真实节点。
- 输入数据全部合成，媒体清单指明源图像未创建、输出图片是占位符。
- 指标表能够记录实际峰值显存、耗时、图像质量和失败状态；当前测量值为空。
- 有逐步阻塞判定、清理和回退说明；不涉及云/API/NAS/企业/SAP连接。

### 未来实验通过（必须有实际证据）

- 使用许可确认的精确模型及全部依赖，能在锁定的个人 ComfyUI 版本加载已审查的 workflow。
- 日志中 workflow 输入、模型 hash、节点版本和运行环境可以重现到同一 run。
- 实际输出文件存在、格式/尺寸/hash 与记录一致，保存目录为个人 scratch，不覆盖任何源。
- VRAM/耗时和显存观察口径明确；失败、OOM 或阻塞也需如实记录。
- 人工评分对应实际可检查的输出文件；不宣传未运行的量化值，也不声称单样例证明通用兼容性。

当前只达到“设计稿待审查”；未来实验状态全部 `not-run`。

