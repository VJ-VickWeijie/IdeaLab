---
id: AM-06-05
title: ComfyUI 工作流、节点与资源管理
module: "06"
lesson: "05"
prerequisites: [AM-06-01, AM-07-03]
capability_tags: [LOCAL, MULTI]
reading_minutes: 40
practice_minutes: 70
practice_environment: personal-windows-local-gpu
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: ComfyUI repository README
    url: https://github.com/Comfy-Org/ComfyUI#features
    source_version: "default branch, commit not pinned; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
  - title: Workflow Templates
    url: https://docs.comfy.org/interface/features/template
    source_version: "not-stated; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
  - title: ComfyUI Registry claim process
    url: https://docs.comfy.org/registry/claim-my-node
    source_version: "not-stated; checked 2026-12-08"
    checked_on: 2026-12-08
    source_type: official
---

# AM-06-05｜ComfyUI 工作流、节点与资源管理

> 适用对象：已有 ComfyUI 使用经验、想让工作流可读、可复现且安全的 Windows 用户　理论阅读：约 40 分钟　个人实操：约 70 分钟（未运行）
> 能力映射：LOCAL、MULTI　前置课程：[AM-06-01](AM-06-01.md)、[AM-07-03](../07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)

## 1. 学习目标与前置知识

完成本课后，你应能从 ComfyUI workflow JSON 还原输入、模型加载、条件、采样/处理和输出路径；区分内置节点、自定义节点与远端 API 节点；为模型、节点、许可证和本机依赖制作清单；针对 RTX 4060 8GB 写出需采集的显存/驱动/模型证据，而不凭硬件型号承诺可运行。

先修 [AM-06-01](AM-06-01.md)（CPU/GPU/显存）和 [AM-07-03](../07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)（文件、扩展与权限安全）。阅读无需登录、网络或启动 ComfyUI。实践只审核个人已有工作流，不安装/下载模型、节点或依赖。最低验收：交付 manifest，含 JSON 文件、节点清单、模型身份与许可证来源、输入输出、版本、资源和隐私风险；本机路径需脱敏。

## 2. 基本概念与专业术语

- **Workflow（工作流）**：节点及连接构成的可复用处理图。图文件本身不包含或保证模型、依赖和运行环境。
- **Node / graph（节点/图）**：节点接收指定类型输入并输出数据；边表达数据依赖，画布位置不必等于运行顺序。
- **Built-in node（内置节点）**：ComfyUI 核心提供的节点；版本更新可能改变参数或行为。
- **Custom node（自定义节点）**：第三方代码扩展，可能安装 Python 依赖、访问本地文件或联网；来源、权限和许可证都需核实。
- **Partner/API node（合作/API 节点）**：通过远端服务运行模型或取回资产；输入、提示词、账户身份可能离开本机，也可能产生费用。
- **Checkpoint / diffusion model / VAE / text encoder / LoRA**：模型组件类别，承担不同任务，不能仅凭文件名推断配套关系或许可。
- **Workflow JSON / API format**：可编辑画布和服务端执行格式可能不同，存下其中一种不保证另一种可直接运行。
- **Seed（随机种子）**：控制部分随机路径的参数；相同 seed 不锁定模型、节点、运行时、精度或输出文件。
- **VRAM/offload（显存/卸载）**：推理中权重和中间张量占显卡显存；部分模式可将数据放到系统内存/磁盘，但性能和行为会变化。
- **Model card/license（模型卡/许可证）**：说明权重来源、用途和限制；代码开源不等于权重可任意商用。

## 3. 底层运作原理

常见链路是载入模型、构造文本/图像条件、采样或处理 latent/帧、解码并保存。执行器按节点输入依赖安排处理。复现需要 workflow 图、ComfyUI 版本、节点代码版本、模型文件身份/许可、参数、输入素材和运行配置，而不只是 seed。

~~~text
素材与参数 → 编码/条件 → 采样/处理 → 解码/合成 → 保存
                   ↑           ↑           ↑
              text encoder   model/LoRA    VAE/codec
~~~

显存占用受模型权重、分辨率、帧数、批量、中间张量、缓存和同时载入组件影响。ComfyUI 官方项目说明有异步队列、部分图重跑、VRAM/RAM 管理与 offload 等机制，但具体结果取决于版本、节点、模型和参数。8GB 只是设备容量，不足以推断固定模型/尺寸/帧数一定能运行。

工作流图或输出媒体可能留有 prompt、文件名、路径、seed 和其它元数据。分享前要同时检查 JSON 和媒体元数据。

## 4. 主流工具及技术方案比较

| 方案 | 优点 | 限制 | 使用条件 |
|---|---|---|---|
| 核心内置节点 | 依赖路径较短，图可直接审阅。 | 仍依赖模型许可、版本及本机资源。 | 从最小图起步或本地创作。 |
| Custom nodes | 补充核心未提供的模型和流程。 | 第三方代码有供应链、依赖、权限和维护风险。 | 来源/代码/许可证明确且确有必要时。 |
| Partner/API nodes | 可调用本地难以运行的托管模型。 | 上传、计费、账户、地区、保留规则依服务而定。 | 仅在已获准的非敏感任务中使用。 |
| 本地运行 | 原始文件可不出机，离线可用。 | 驱动、GPU、存储、依赖和许可能力由用户维护。 | 隐私优先且硬件/模型已核实。 |
| Cloud 执行 | 降低本机算力要求。 | 内容出机、费用、账户和存留依赖服务商。 | 质量/资源需求明确且允许外发时。 |
| 单体工作流 / 子图 | 单体一眼可读；子图便于重复封装。 | 单体可能杂乱；子图会隐藏内部节点与依赖。 | 稳定流程可封装，但需保存内部版本。 |

不要根据用户设备型号或“社区常用”判断模型兼容。先选数据位置，再确认具体版本/许可/节点来源和资源；未知就保持不运行。

## 5. 贴合学习者需求的应用案例

为一个已使用过的个人图像生成工作流建立归档，不重新生成：保存 JSON 版本；内置/自定义/远端节点清单；模型组件、来源 URL 和许可证；输入素材来源；输出位置；联网依赖和潜在费用。只记录可查到的 RTX 4060 显存、驱动、运行时版本，不推算速度或可用性。

若用于 SAP 培训插图，只能使用虚构界面、字段和数据，不导入 SAP GUI 截图、公司源码或文档。即使是本地模型，也先核对模型权重许可再公开结果。

## 6. 公司阅读｜理论部分

不启动任何工具，沿工作流图追踪：输入素材从哪来、模型/节点从哪来、哪个节点写文件、哪个节点可能联网。对第三方节点、未知节点和绝对路径做标记。再回答：

1. 哪些步骤只读素材，哪些有写入/联网副作用？
2. 若缺少某个 node class、模型或 VAE，会在哪个环节失败？
3. 另一个电脑要复现，缺少哪些精确版本、许可证或本地资产？
4. 设备显存记录是否足以确认安全余量？如果没有运行记录，答案是未知。

显存故障排查顺序：输入分辨率/帧数、模型组件、批量、缓存、节点实现、系统内存和磁盘。不要看到 OOM 就反复排队或先升级硬件。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- 未来个人 Windows；只读审核已有 ComfyUI 工作流和已有模型清单。本课当前未访问 ComfyUI/本机 GPU。
- 不安装或下载模型、节点、依赖及软件更新；不执行 Queue，不启用 partner/API node，不联网调用模型。
- 仅使用个人创作或合成素材；不使用企业文件、真实 SAP 代码、客户资料、个人身份照片或凭据。发现远端调用/自动下载时停止。

### 操作步骤

1. 选择已有个人 workflow JSON，在新建的个人审阅目录复制一份；确认不覆盖原文件，并记录来源/日期。
2. 用现有文本编辑器或已有 ComfyUI 的只读视图列出输入节点、模型节点、主要处理节点、保存节点及连线。读不懂的类型记 unknown。
3. 将节点标成核心、第三方、partner/API、unknown；登记仓库地址、release/commit、依赖和 license。不要为了填表而访问或安装。
4. 对照已有模型文件清单记下名称、版本、模型卡和 license 链接。文件名、扩展名或能被下拉框识别都不是许可证证据。
5. 制作 manifest：OS、ComfyUI commit、GPU/VRAM、驱动/运行时（未知则写 unknown）、节点版本、模型身份/license、输入来源、输出位置、需联网节点和风险。未计算文件 hash 写 not-calculated。
6. 只读检查分辨率、批量、帧数、模型加载数、路径和 prompt 是否含隐私；说明可能影响显存的因素，不估算吞吐量。
7. 检查 JSON 与既有输出媒体是否含绝对路径、提示词、seed 或个人数据，写出脱敏计划；不要分享、运行或修改原件。
8. 标记所有许可/兼容性/性能未知项为 needs-review 或 not-run，不以本次静态阅读替代模型实测。

### 清理与回退

审阅副本可保留；如清理，只移除明确创建的本次副本。不要删除 ComfyUI 模型目录、custom_nodes 或整个用户目录。发现 token/敏感路径时停止分享并按凭据处理流程撤销/轮换。

## 8. 常见错误及解决方案

- **提示缺节点 →** 节点未安装、导入失败或版本不匹配 → 记录 node class 和 workflow 来源 → 核查精确来源/版本 → 来源不清时不装不跑。
- **结果不同 →** 模型、VAE、LoRA、节点或参数版本不同 → 对照 manifest → 固定依赖后另做受控复验 → 许可不清时不发布。
- **VRAM 不足 →** 高分辨率、帧数、批量、缓存或模型副本造成峰值 → 记录失败节点和资源状态 → 减小合成任务或分阶段设计 → 不能以猜测的 VRAM 余量声称可行。
- **模型文件可选但输出异常 →** 架构/权重格式或配套组件不匹配 → 看来源模型卡和节点输入要求 → 选择明确兼容配置 → 名称相似不算证据。
- **节点要求网络/API key →** 会外发内容/访问远端服务 → 只读检查目标和配置 → 改为本地或阻断 → 未核实授权和费用不运行。
- **分享后暴露本机路径 →** JSON 或媒体 metadata 带个人路径/prompt → 审阅副本和文件 metadata → 移除敏感项并复查 → 不确定时不分享。
- **以为本地可任意商用 →** 混淆运行地点和许可证 → 查看模型卡/权重条款 → 限定使用场景 → 未知时不公开或商用。

## 9. 课后练习、参考答案与验收标准

**练习输入：** 一份个人已有工作流及其模型清单；没有工作流时画一份手工节点图，不安装任何内容。提交 manifest、风险清单、复现条件和脱敏清单。

<details><summary>展开参考答案</summary>

记录 workflow 版本、输入、节点类别/版本、模型组件/来源/license、ComfyUI commit、OS/GPU/VRAM/驱动待记录项、输出路径和联网节点。未知 node、hash 或许可标 unknown/not-calculated/needs-review。分享前检查 JSON 和媒体 metadata 中的路径、prompt 和个人素材。不得写“RTX 4060 8GB 保证可运行”；答案是审阅设计，不是生成测试结果。

</details>

**验收标准：** 数据路径清楚；模型和节点有来源/版本/license 或待核实状态；资源字段区分测量和推测；外部调用已标出；未安装/运行；没有性能结论或敏感路径。

## 10. 知识延伸及跨领域应用

衔接 [AM-06-01](AM-06-01.md) 显存、[AM-06-02](AM-06-02.md) 本地模型、[AM-06-08](AM-06-08-local-cloud-hybrid-multimodal.md) 混合路由。自动化可只读解析 JSON 形成依赖报告，不应自动安装节点或调用 API。NAS 如作家庭备份，先核对 SKU、固件和访问权限，不公开暴露服务。本课 manifest 可成为 P06 的准备材料，但项目验收仍需独立日志与许可核查。

## 11. 官方参考资料、版本及核实日期

- [ComfyUI repository README](https://github.com/Comfy-Org/ComfyUI#features)：Comfy-Org 官方仓库默认分支，commit 未固定；工作流图、JSON、资源管理、custom node 和本地 API 概述；2026-12-08 核实。主分支不保证某 Desktop 发行版已具备相同功能。
- [Workflow Templates](https://docs.comfy.org/interface/features/template)：ComfyUI 官方文档，版本未注明；模板及所需模型入口；2026-12-08 核实。模板/依赖会随版本变化。
- [ComfyUI Registry claim process](https://docs.comfy.org/registry/claim-my-node)：ComfyUI 官方文档，版本未注明；节点注册及作者认领概念；2026-12-08 核实。注册不等于代码安全或许可适合本用途。

**待核实项：** 本机 ComfyUI 形态/commit、节点/模型版本和许可证、RTX 4060 驱动/CUDA/PyTorch、当前显存与磁盘均未核实；未来实践前逐项记录。

### 实验与证据记录

- **检查项：** 既有个人 ComfyUI workflow 依赖、许可和资源清单
- **状态：** not-run
- **日期：** 未运行
- **环境/版本：** 未访问 ComfyUI 或本机 GPU
- **操作或命令：** 未执行；未下载/安装/运行模型或节点
- **预期结果：** 形成可审阅的依赖、许可、资源、隐私清单
- **实际结果：** 未运行
- **证据位置与限制：** 待学习时记录；本课不证明本机工作流或任何模型性能已验证。

