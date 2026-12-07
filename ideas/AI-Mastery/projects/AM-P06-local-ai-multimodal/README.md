# AM-P06｜Windows 本地 AI 多模态小实验设计包

> **当前状态：设计稿；所有运行与性能证据均为 `not-run`。** 没有下载模型、安装/更新 ComfyUI 或自定义节点、运行 GPU/推理/媒体流程，也没有调用云端 API。

## 目标与关联课程

为一台学习者报告为 Windows + RTX 4060 8GB、已有 ComfyUI 本地生成经验的个人电脑，设计一项低负载、可复现、合成数据、离线优先的图像生成练习。先记录电脑、驱动、运行时和许可证，再由学习者选择许可可接受的模型，审查静态工作流依赖，最后在获得授权的个人环境内运行低分辨率、单张输出并记录真实显存、耗时和人工质量评估。若硬件/驱动/许可/节点无法核实，则提交结构完整的阻塞记录，不猜性能或勉强安装。

- **关联课程：** AM-06-01 至 AM-06-08。
- **前置知识：** 能查看 Windows/NVIDIA/ComfyUI 版本；了解文件权限和来源许可；能区分模型、工作流和运行环境。
- **用户环境背景（用户提供、尚未本次核实）：** Windows 本地电脑、RTX 4060 8GB、ComfyUI 生成经验。实际 SKU、显卡显存、驱动、CUDA/PyTorch/ComfyUI/节点版本均留空，后续不得由背景描述推断。
- **方案决策：** 第一阶段仅计划文本提示词 → 本地图像生成 → 保存到个人实验目录；使用合成票据描述作为安全的 prompt 文本，不导入真实票据图片、相片或公司材料。若模型许可、资源预算或可复现性不清楚则停止。图像到图像、OCR、音频、视频或云端方案仅作之后的方案比较，不纳入本次基线实验。

## 项目文件

```text
AM-P06-local-ai-multimodal/
├── README.md
├── inventory/
│   ├── environment-capture.csv
│   └── model-license-register.csv
├── workflow/
│   ├── workflow-contract.json
│   └── dependency-input-output.csv
├── fixtures/
│   ├── synthetic-ticket.json
│   ├── synthetic-prompt.md
│   └── media-metadata.csv
├── answers/
│   └── acceptance-and-expected-results.md
├── evidence/
│   ├── run-log.md
│   └── gpu-quality-metrics.csv
└── cleanup/
    └── recovery-and-blockers.md
```

`workflow-contract.json` 是 AM-P06 自定义静态教学契约，不是 ComfyUI 可导入的 UI workflow JSON，也不是 API 格式；节点、checkpoint 和 Python 依赖均未解析到真实名称/版本，不声称可直接运行。`media-metadata.csv` 中生成文件名是未来输出的占位符，没有图片/视频媒体文件。

## 合成数据与隐私

[`fixtures/synthetic-ticket.json`](fixtures/synthetic-ticket.json) 是一张人工编造的虚构收据文本，没有真实商户、订单、姓名、电话、地址、银行卡、二维码或 SAP 数据。Prompt 只描述无品牌图形和虚构票据版式。基线无输入图像；图像输入 hash/metadata 留空；将来生成的图片只有在实际运行后才能记录尺寸、格式、hash、metadata 和保存位置。

## 环境、版本和许可记录

先复制 [`inventory/environment-capture.csv`](inventory/environment-capture.csv) 和 [`inventory/model-license-register.csv`](inventory/model-license-register.csv) 到未来个人实验记录，按只读核查步骤逐项填入实际值。当前所有 `actual_value` 均为空、状态为 `not-run` 或 `not-verified`。用户提及的 RTX 4060 8GB 只是背景线索，不是本机检测结果。

记录至少覆盖 Windows build、GPU 型号/SKU/显存、NVIDIA driver、CUDA runtime（区分驱动支持与实际应用所带 runtime）、Python、PyTorch/torchvision、ComfyUI commit/release/build、启动器/安装形态、builtin/custom nodes 及其 pinned commit、模型/LoRA/VAE/encoder 的精确文件、来源、许可证与用途限制。`model-license-register.csv` 中的未知项必须先停止模型下载和推理；不得仅凭文件大小、社区标签或“open-weight”推断可商用/可再分发。

## 计划工作流与依赖边界

基线仅做 text-to-image：

```text
合成 prompt + 空白/合成 negative prompt
       ↓
经许可登记的模型与文本编码部件（实际名称待选）
       ↓
采样与 latent 初始化（节点/参数待目标模型说明确认）
       ↓
解码与 Save Image（仅个人隔离实验输出目录）
       ↓
图像文件 + 实际显存/耗时/质量记录
```

逐节点、输入、输出和不确定依赖见 [`workflow/dependency-input-output.csv`](workflow/dependency-input-output.csv)。ComfyUI 的保存工作流与 API 格式可能不同；本设计不提供一个看似有效但缺少节点/模型依赖的伪 `.json` workflow。未来应在本地 UI 中由所选 ComfyUI 版本生成真实导出，并记录 UI/API 格式、节点类名和版本；目前没有导出文件。

## 未来获准实践步骤

此处是 2027 年学习者使用本人设备时的计划，当前没有执行：

1. 先填写环境采集表，仅用只读命令查看 Windows/NVIDIA/现有 ComfyUI 环境版本；不得升级驱动、运行时、Python 环境或 ComfyUI。
2. 选择模型前，核对原始模型来源、精确 revision/hash、model card、许可及适用目的，分别检查 base model、LoRA、VAE、encoder、字体/输入素材等全部依赖。不能确认许可即标 `blocked`，不下载。
3. 确认安装形态、现有工作区备份和可用磁盘空间；不使用公司同步目录、NAS、共享文件夹或企业数据。节点来源不明或要求未审阅执行代码时停止，不安装。
4. 在离线副本中按 [`workflow/workflow-contract.json`](workflow/workflow-contract.json) 建立 ComfyUI workflow；逐节点核对模型/节点匹配、输入 prompt、分辨率、batch、输出目录和 UI/API 导出格式。未得到目标版本的真实 workflow JSON 前不得把本文契约导入 ComfyUI。
5. 优先单张 512×512（计划值，不是硬件保证）低复杂度图像；正式运行前记录无其他 GPU 任务、启动/显存基线、随机种子、模型 hash、精确节点/参数、时间和环境。若显存余量、温度、风扇/系统告警或许可有疑问，降低负载或停止。
6. 若运行，分别记录墙钟总耗时、采样阶段耗时（如工具能准确给出）、系统可用 GPU memory 前后值和峰值、系统内存、OOM/失败信息；指标定义见 [`evidence/gpu-quality-metrics.csv`](evidence/gpu-quality-metrics.csv)。不要将 `nvidia-smi` 的某次瞬时采样称作可靠峰值。
7. 对输出使用人工评分 rubric（构图、提示词符合度、文字伪影/错误、可用性/安全），保存盲评人/日期/提示词和模型配置；不把 prompt 吻合的一张图推演为一般性能结论。
8. 中断后遵循 [清理、回退和阻塞路径](cleanup/recovery-and-blockers.md)，保留最小合成日志，不自动删除模型或用户文件。

云端/托管方案只通过本 README 的“方案比较”矩阵讨论，当前不登录、不上传、不调用 API、不产生费用。

## 方案比较（不调用服务）

| 路径 | 优点 | 成本/风险 | 本批决策 |
|---|---|---|---|
| 本地 ComfyUI，合成 prompt → 图像 | 文件留在个人设备；节点可视化；适合观察 VRAM/节点链。 | 显存、驱动、版本、模型许可和 custom node 供应链需要自行确认；效果/速度未测。 | 计划基线；先查版本/许可。 |
| 本地脚本/其他推理 UI | 可用脚本固定参数或有更简单 UI。 | 框架/依赖/模型支持各异，环境隔离成本；不是 ComfyUI workflow 证据。 | 仅作为备用比较，不新装。 |
| 托管云生成/推理 API | 降低本地 GPU 约束，易于托管。 | 可能上传 prompt/输入素材；收费、保留策略、资格、网络和服务条款动态变化。 | 不调用；未来需要独立授权、隐私/费用审查。 |
| 先做静态契约和阻塞报告 | 无安装、下载或 GPU 压力；可完整记录未具备条件。 | 无运行性能或生成质量证据。 | 环境、license 或依赖不能确认时的合格交付。 |

没有依据对三种技术路径作画质、速度或成本排名。云端矩阵只是决策工具而非服务测试。

## 验收与证据

课程目标、字段验收和参考预期见 [`answers/acceptance-and-expected-results.md`](answers/acceptance-and-expected-results.md)。GPU/时间/质量数据写入 [`evidence/gpu-quality-metrics.csv`](evidence/gpu-quality-metrics.csv)，单次运行写入 [`evidence/run-log.md`](evidence/run-log.md)。当前实际值为空；计划分辨率 512×512、batch 1 是建议起点，不是执行配置或“兼容 8GB”保证。若设备/版本/模型许可尚未确认，项目可交付 `blocked` 的有因说明，不得以 `executed-pass` 代替。

## 来源、版本和核实日期

- [ComfyUI 安装文档](https://github.com/Comfy-Org/ComfyUI/blob/master/docs/installation.md)：Comfy-Org 官方仓库 `master` 文档，页面未展示固定 commit/version（记录 `not-stated`，moving branch）；支持确认安装路径/依赖会随 GPU/平台变化。核实日期 2026-12-08。
- [ComfyUI Workflow API Format](https://github.com/Comfy-Org/docs/blob/main/development/api-development/workflow-api-format.mdx)：Comfy-Org 官方 docs `main`，commit/release 页面未固定（`not-stated`）；说明保存 UI workflow 与 API submission JSON 格式不同。此项目不使用 Cloud API。核实日期 2026-12-08。
- [PyTorch Get Started Locally](https://pytorch.org/get-started/locally/)：PyTorch 官方动态安装选择器，页面内容随发布时间变化，不给项目固定一组 CUDA/PyTorch 安装命令；Windows/Python/GPU 适配需按未来实际环境查询。核实日期 2026-12-08。
- [Hugging Face Model Cards](https://huggingface.co/docs/hub/model-cards)：Hugging Face 官方文档，网页无固定文档版本（`not-stated`）；说明模型卡可列 license/license link 和模型用途等元信息。Hub 元数据存在不等于许可适用于目标用途，需读具体模型/资产许可证。核实日期 2026-12-08。
- 用户已提供“RTX 4060 8GB、Windows、ComfyUI 经验”的环境背景；本次不读取用户电脑、不执行命令，也没有核对具体厂商 SKU、机器显存、驱动和软件版本。

## 状态声明

- 项目设计内容：已通过独立内容审查，待项目所有者验收；不代表项目运行或性能测试通过。
- 运行/显存/耗时/图像质量证据：`not-run`。
- 模型、ComfyUI、依赖和自定义节点版本/许可：未选定、未验证。
- 文件下载、安装/更新、GPU 推理/媒体生成、云/API/NAS/企业/SAP连接：均未发生。

