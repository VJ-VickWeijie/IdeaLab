# AI Mastery V1.0｜64 课目录与依赖基线

**状态：** 已批准的 M2 目录基线；M4 的 64 篇正文与 8 个项目均已进入 main，M5 全库独立审查 PASS。目录继续作为学习目标、先修关系和能力映射的基准，学习者证据待 2027 正式学习。 本目录将课程规模固定为 8 模块 × 8 课。课程 ID 稳定为 `AM-模块-课次`；学习顺序可跨模块调整，课程 ID 不随之改变。

PR #29 的能力摸底是学习者自述，不是认证测验。下列课程的“能力映射”表示练习优先方向，不代表当前水平的客观评分。实际掌握情况须在 2027 年学习练习后，以作业和实践证据更新。

## 能力映射标签

| 标签 | 对应的摸底方向 |
|---|---|
| `TASK` | 任务设计、范围界定、验收 |
| `COLLAB` | Work/Codex 分工、代理协作与交接 |
| `CTX` | 上下文、记忆、摘要和长任务交接 |
| `TOOLS` | Skills、CLI、API、MCP |
| `AUTO` | 自动化与工作流 |
| `LOCAL` | 本地模型、显存及推理 |
| `KNOW` | Git、项目指令、知识检索与 RAG |
| `ABAP` | SAP ABAP 静态检查及纯逻辑测试边界 |
| `RESOURCE` | 模型选型、质量、速度与成本 |
| `EXT` | 自定义、可复用工具 |
| `SAFE` | 最小权限、沙盒、密钥与数据边界 |
| `MULTI` | 图片、PDF、语音、视频等多模态 |
| `SYS` | Windows PC、DXP4800 NAS、GitHub 与 AI 整合 |

## AM-01｜AI 基础与运作原理

### [AM-01-01｜语言模型与生成推理](01-foundations/AM-01-01-language-models.md)

- **目标：** 解释训练、推理和生成的差别；区分规则步骤与模型判断。
- **先修：** 无
- **练习证据：** 绘制问答输入、生成、输出和不确定环节图。
- **能力映射：** CTX, RESOURCE

### [AM-01-02｜Token、概率与输出约束](01-foundations/AM-01-02-tokens-probability.md)

- **目标：** 说明 Token 化、下一个 Token 预测和采样如何影响输出。
- **先修：** AM-01-01
- **练习证据：** 用同一任务比较两种输出约束并解释差异来源。
- **能力映射：** CTX, TASK

### [AM-01-03｜上下文窗口、截断与注意力](01-foundations/AM-01-03-context-window-attention.md)

- **目标：** 估算上下文容量，检查材料遗漏或截断对结果的影响。
- **先修：** AM-01-02
- **练习证据：** 对合成长文记录保留证据、遗漏内容及影响。
- **能力映射：** CTX

### [AM-01-04｜上下文压缩与长任务交接](01-foundations/AM-01-04-context-handoff.md)

- **目标：** 把长任务整理为状态、决策、证据和待办。
- **先修：** AM-01-03
- **练习证据：** 交接包让新接手者能继续执行，并找出未决事项。
- **能力映射：** CTX, COLLAB

### [AM-01-05｜会话记忆、项目指令与知识边界](01-foundations/AM-01-05-memory-project-instructions.md)

- **目标：** 区分会话上下文、项目指令、持久记忆和外部知识。
- **先修：** AM-01-04
- **练习证据：** 为合成项目制作来源、作用范围和维护者清单。
- **能力映射：** CTX, KNOW

### [AM-01-06｜幻觉、证据与不确定性表达](01-foundations/AM-01-06-hallucination-evidence.md)

- **目标：** 识别缺少证据的陈述，建立主张到来源的核查链。
- **先修：** AM-01-01
- **练习证据：** 给合成回答逐项标注可证、待证和无法证实的主张。
- **能力映射：** TASK, COLLAB

### [AM-01-07｜模型选择与任务匹配](01-foundations/AM-01-07-model-selection.md)

- **目标：** 按难度、风险、延迟、质量和成本选择模型与推理方式。
- **先修：** AM-01-01, AM-01-06
- **练习证据：** 为三类合成任务制作带理由和升级条件的选择表。
- **能力映射：** RESOURCE

### [AM-01-08｜上下文组织对照实验](01-foundations/AM-01-08-context-organization-experiment.md)

- **目标：** 控制任务与验收条件，比较上下文组织方式的影响。
- **先修：** AM-01-03, AM-01-04, AM-01-06
- **练习证据：** 保留对照输入、评分依据、未控制变量和验证状态。
- **能力映射：** CTX, COLLAB, RESOURCE


## AM-02｜AI 工具与操作技术

### [AM-02-01｜AI 工具调用与函数接口](02-tools-operations/AM-02-01-tool-calling.md)

- **目标：** 解释模型提出调用、应用执行工具、结果回到上下文的边界。
- **先修：** AM-01-02, AM-03-04, AM-07-01
- **练习证据：** 绘制只读调用序列，标出执行主体、数据和副作用。
- **能力映射：** TOOLS, EXT, SAFE

### [AM-02-02｜Windows CLI 与终端操作](02-tools-operations/AM-02-02-windows-cli.md)

- **目标：** 识别 shell、命令、参数、工作目录、输入输出和退出码。
- **先修：** AM-07-01
- **练习证据：** 在临时目录进行只读盘点并记录命令、输出、退出码。
- **能力映射：** TOOLS, EXT, SAFE

### [AM-02-03｜HTTP、REST 与 API 生命周期](02-tools-operations/AM-02-03-http-rest-api-lifecycle.md)

- **目标：** 解释请求方法、状态码、重试和速率限制。
- **先修：** AM-02-02, AM-07-01
- **练习证据：** 使用本地模拟端点说明 GET/POST；不访问企业端点。
- **能力映射：** TOOLS, EXT, SAFE

### [AM-02-04｜JSON、Schema 与认证](02-tools-operations/AM-02-04-json-schema-auth.md)

- **目标：** 校验结构化输入输出，处理令牌和错误响应。
- **先修：** AM-02-03, AM-07-03
- **练习证据：** 用虚构令牌和模拟接口验证格式；证据不含真实密钥。
- **能力映射：** TOOLS, SAFE, EXT

### [AM-02-05｜Skills 规范、发现与执行边界](02-tools-operations/AM-02-05-skills-boundaries.md)

- **目标：** 解析 Skill 结构，区分指令内容、工具授权和实际执行能力。
- **先修：** AM-02-02, AM-07-01, AM-07-04
- **练习证据：** 审查示例 Skill 并输出能力、依赖和风险清单。
- **个性化边界：** ChatGPT Plus 是否可用以当时账户/工作区界面和官方资格说明核实；若不可用，转用 Codex 当前正式支持的本地 Skill 方式；若也不可用，则用普通提示/本地模板人工执行相同步骤，并标明没有自动 Skill 支持。
- **能力映射：** TOOLS, SAFE, KNOW

### [AM-02-06｜构建可复用 Skill](02-tools-operations/AM-02-06-reusable-skill.md)

- **目标：** 编写目标明确、可发现、输入输出清晰并能拒绝异常输入的 Skill。
- **先修：** AM-02-05, AM-03-03
- **练习证据：** 提交本地 Skill 草案、输入输出案例和边界说明。
- **个性化边界：** 在用户实际可用的产品界面验证 Skill 的发现和调用；不可用时交付可人工复用的 `SKILL.md`/提示模板，并将产品自动发现状态记为 `needs-platform-validation`，不把人工照做报告为自动执行。
- **能力映射：** TOOLS, EXT, SAFE

### [AM-02-07｜MCP 主机、客户端与服务器](02-tools-operations/AM-02-07-mcp-host-client-server.md)

- **目标：** 解释 MCP 角色、能力发现、传输和授权边界。
- **先修：** AM-02-01, AM-02-03, AM-02-04, AM-07-01
- **练习证据：** 绘制本地 MCP 连接图并列出工具、资源和权限。
- **能力映射：** TOOLS, EXT, SAFE

### [AM-02-08｜最小 MCP 工具实验](02-tools-operations/AM-02-08-minimal-mcp-tool.md)

- **目标：** 构建或运行本地最小服务并核对调用、错误和关闭路径。
- **先修：** AM-02-07, AM-07-02, AM-07-03
- **练习证据：** 留存本地服务、合成输入、调用日志和停止步骤。
- **能力映射：** TOOLS, EXT, SAFE


## AM-03｜AI 任务与代理协作

### [AM-03-01｜需求澄清与范围控制](03-tasks-agents/AM-03-01-requirements-clarification.md)

- **目标：** 将模糊需求转成目标、约束、非目标和决策点。
- **先修：** AM-01-06
- **练习证据：** 提交合成任务澄清表，区分已知、假设和待决定项。
- **能力映射：** TASK

### [AM-03-02｜提示词结构与任务上下文](03-tasks-agents/AM-03-02-prompt-context.md)

- **目标：** 用背景、目标、边界、输入和输出格式降低歧义。
- **先修：** AM-03-01, AM-01-03
- **练习证据：** 提交结构化请求、失败输入和修订理由。
- **能力映射：** TASK, CTX

### [AM-03-03｜任务书、工作包与交接](03-tasks-agents/AM-03-03-task-packages-handoff.md)

- **目标：** 将目标拆成可并行、可交接、可检查的工作包。
- **先修：** AM-03-01, AM-01-04
- **练习证据：** 任务书含依赖、输入、负责人、产物、风险和退出条件。
- **能力映射：** TASK, COLLAB, CTX

### [AM-03-04｜验收断言与证据设计](03-tasks-agents/AM-03-04-acceptance-evidence.md)

- **目标：** 将目标改写成可观察的通过、失败和未验证条件。
- **先修：** AM-03-03, AM-01-06
- **练习证据：** 验收矩阵逐项连接证据位置和缺陷返工路径。
- **能力映射：** TASK, COLLAB

### [AM-03-05｜Work 与 Codex 的任务交接](03-tasks-agents/AM-03-05-work-codex-handoff.md)

- **目标：** 按实际环境能力分配研究、协调、实现和检查任务。
- **先修：** AM-03-03, AM-03-04
- **练习证据：** 合成变更交接单标记已核实及未核实的平台能力。
- **能力映射：** COLLAB, TOOLS, TASK

### [AM-03-06｜真实子代理与角色模拟](03-tasks-agents/AM-03-06-subagents-role-simulation.md)

- **目标：** 区分独立执行上下文、多角色分析和角色扮演。
- **先修：** AM-03-03
- **练习证据：** 记录独立输入、实际代理数和交叉质疑证据。
- **能力映射：** COLLAB, TASK

### [AM-03-07｜模型路由与多模型协作](03-tasks-agents/AM-03-07-model-routing.md)

- **目标：** 为子任务选模型、合并冲突并保留证据。
- **先修：** AM-01-07, AM-03-04
- **练习证据：** 提交路由决策表和冲突处置记录；不虚称切换模型。
- **能力映射：** RESOURCE, COLLAB

### [AM-03-08｜失败、重试与任务恢复](03-tasks-agents/AM-03-08-retry-recovery.md)

- **目标：** 按错误类型制定停止、重试、降级和交接策略。
- **先修：** AM-03-04, AM-03-05
- **练习证据：** 用模拟错误提交恢复状态图和重试上限。
- **能力映射：** TASK, COLLAB, AUTO


## AM-04｜AI 知识与数据管理

### [AM-04-01｜项目文件组织与 Markdown 导航](04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md)

- **目标：** 建立适合 GitHub 手机与桌面阅读的层级和入口。
- **先修：** AM-03-03
- **练习证据：** 提交目录图和导航草案；相对链接须在文件存在后核对。
- **能力映射：** KNOW, CTX

### [AM-04-02｜Git、提交与版本差异](04-knowledge-data-management/AM-04-02-git-commit-diff.md)

- **目标：** 用提交、分支和差异审查记录改动并恢复回退点。
- **先修：** AM-02-02, AM-07-02
- **练习证据：** 在临时仓库提交小改动、检查差异并演练回退。
- **能力映射：** KNOW, TOOLS, SAFE

### [AM-04-03｜AGENTS 指令与规则优先级](04-knowledge-data-management/AM-04-03-agents-instructions-priority.md)

- **目标：** 组织项目指令并识别来源冲突、注入内容和作用范围。
- **先修：** AM-03-02, AM-07-04
- **练习证据：** 为合成仓库编写指令并解释来源可信度和冲突处理。
- **能力映射：** KNOW, CTX, SAFE

### [AM-04-04｜知识元数据、来源与版本](04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md)

- **目标：** 用稳定 ID、来源、版本和日期管理知识资产。
- **先修：** AM-04-01, AM-04-02
- **练习证据：** 为公开/合成资料填元数据；未核实来源不得标已核实。
- **能力映射：** KNOW

### [AM-04-05｜检索、分块与嵌入](04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md)

- **目标：** 比较关键词和向量检索，观察分块粒度对召回的影响。
- **先修：** AM-04-04, AM-02-04
- **练习证据：** 保存小型合成语料、查询、候选结果及失败案例。
- **能力映射：** KNOW, TOOLS

### [AM-04-06｜RAG 流程与答案生成](04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md)

- **目标：** 将检索结果纳入上下文并生成带证据的回答。
- **先修：** AM-04-05, AM-01-06
- **练习证据：** 提交带引用问答及无结果时的拒答或澄清策略。
- **能力映射：** KNOW, CTX

### [AM-04-07｜引用核查与检索评测](04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md)

- **目标：** 评估召回与证据支持度，定位检索或生成失效。
- **先修：** AM-04-06, AM-03-04
- **练习证据：** 用合成评测集记录期望证据、检索来源和判定。
- **能力映射：** KNOW, TASK

### [AM-04-08｜知识库更新、过期与删除](04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md)

- **目标：** 管理版本变化、重复内容、失效和删除传播。
- **先修：** AM-04-04, AM-04-07
- **练习证据：** 模拟资料更新，证明旧版本已追踪处置。
- **能力映射：** KNOW, SAFE


## AM-05｜AI 自动化与工作流

### [AM-05-01｜事件、条件与触发器](05-automation-workflows/AM-05-01-event-conditions-triggers.md)

- **目标：** 区分定时、事件触发和条件判断。
- **先修：** AM-03-04, AM-07-01
- **练习证据：** 为模拟任务列规则、误触发、漏触发和停止条件。
- **能力映射：** AUTO, TASK

### [AM-05-02｜本地脚本与可控工具](05-automation-workflows/AM-05-02-local-scripts-controlled-tools.md)

- **目标：** 将重复操作封装成有参数校验、副作用受限的脚本。
- **先修：** AM-02-02, AM-02-04, AM-07-02
- **练习证据：** 提交只读合成数据脚本及错误退出示例。
- **能力映射：** AUTO, TOOLS, EXT, SAFE

### [AM-05-03｜工作流编排与状态传递](05-automation-workflows/AM-05-03-workflow-orchestration-state.md)

- **目标：** 组织有序步骤、分支、状态字段和人工检查点。
- **先修：** AM-05-01, AM-05-02, AM-03-08
- **练习证据：** 提交模拟流程图、状态定义和分支验收用例。
- **能力映射：** AUTO, TASK

### [AM-05-04｜幂等、重试与持久状态](05-automation-workflows/AM-05-04-idempotency-retry-state.md)

- **目标：** 避免重复副作用并恢复部分失败任务。
- **先修：** AM-05-03, AM-03-08
- **练习证据：** 对比模拟数据重复运行前后的状态和恢复记录。
- **能力映射：** AUTO, SAFE

### [AM-05-05｜定时运行、休眠与运行环境](05-automation-workflows/AM-05-05-scheduling-runtime.md)

- **目标：** 判断本机、NAS 或托管任务的运行前提与失败窗口。
- **先修：** AM-05-01, AM-05-04
- **练习证据：** 设计本地计划任务并说明休眠、网络和时区影响。
- **能力映射：** AUTO, SYS

### [AM-05-06｜日志、通知与可观测性](05-automation-workflows/AM-05-06-logs-notifications-observability.md)

- **目标：** 记录运行身份、输入摘要、状态、错误和耗时。
- **先修：** AM-05-03, AM-05-04
- **练习证据：** 提交脱敏日志格式及模拟成败记录。
- **能力映射：** AUTO, SAFE

### [AM-05-07｜自动检查与回归验证](05-automation-workflows/AM-05-07-automated-checks-regression.md)

- **目标：** 将验收断言转为重复检查，区分脚本与人工判断。
- **先修：** AM-03-04, AM-05-03
- **练习证据：** 提交合成用例及真实运行证据；未运行项留空并标记。
- **能力映射：** AUTO, ABAP, TASK

### [AM-05-08｜审批、回退与中断恢复](05-automation-workflows/AM-05-08-approval-rollback-recovery.md)

- **目标：** 为高影响操作设置人工审批、撤销与停止方式。
- **先修：** AM-05-04, AM-05-06, AM-07-01, AM-07-02
- **练习证据：** 模拟审批前阻断与失败后回退并保留事件记录。
- **能力映射：** AUTO, SAFE, TASK


## AM-06｜本地 AI 与多模态应用

### [AM-06-01｜CPU、GPU、显存与本地推理资源](06-local-multimodal/AM-06-01.md)

- **目标：** 理解显存、系统内存、吞吐和上下文对运行的影响。
- **先修：** AM-01-07
- **练习证据：** 在 Windows 记录 RTX 4060 8GB 资源观察方法，并区分预估与实测。
- **能力映射：** LOCAL, RESOURCE

### [AM-06-02｜量化、精度与模型占用](06-local-multimodal/AM-06-02.md)

- **目标：** 解释量化对存储、显存、速度和质量的取舍。
- **先修：** AM-06-01, AM-01-07
- **练习证据：** 提交一致合成任务的配置比较，标注已测和未测。
- **能力映射：** LOCAL, RESOURCE

### [AM-06-03｜本地文本模型选择与运行](06-local-multimodal/AM-06-03.md)

- **目标：** 按许可证、硬件、质量和用途选择本地模型。
- **先修：** AM-06-02, AM-07-03
- **练习证据：** 留存模型来源/许可、启动步骤和本地合成样例结果。
- **能力映射：** LOCAL, RESOURCE, SAFE

### [AM-06-04｜本地推理 API 与客户端](06-local-multimodal/AM-06-04.md)

- **目标：** 调用本地端点、校验请求并管理服务网络边界。
- **先修：** AM-02-03, AM-02-04, AM-06-03
- **练习证据：** 提交本机或可信局域网配置及请求/错误记录。
- **能力映射：** LOCAL, TOOLS, SAFE

### [AM-06-05｜ComfyUI 工作流、节点与资源管理](06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md)

- **目标：** 检查现有流程的输入、模型依赖和显存路径。
- **先修：** AM-06-01, AM-07-03
- **练习证据：** 交付本地工作流和依赖清单；脱敏路径与凭据。
- **能力映射：** LOCAL, MULTI

### [AM-06-06｜图片与 PDF 的结构化处理](06-local-multimodal/AM-06-06-image-pdf-structured-processing.md)

- **目标：** 组合 OCR/解析、视觉模型和字段校验。
- **先修：** AM-04-04, AM-06-04, AM-07-05
- **练习证据：** 用合成票据/文档生成结构化结果和人工核对表。
- **能力映射：** MULTI, KNOW, SAFE

### [AM-06-07｜语音、视频与生成媒体流程](06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md)

- **目标：** 区分转录、字幕、生成、编辑步骤及质量检查点。
- **先修：** AM-06-05, AM-07-05
- **练习证据：** 用非敏感样例绘制媒体流程并记录失败位置。
- **能力映射：** MULTI, LOCAL

### [AM-06-08｜本地与云端混合多模态流程](06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md)

- **目标：** 按隐私、质量、延迟和资源选择数据处理位置。
- **先修：** AM-06-04, AM-06-06, AM-06-07, AM-07-05
- **练习证据：** 提交路线选择表及合成端到端记录，列明未执行步骤。
- **能力映射：** MULTI, RESOURCE, SAFE, SYS


## AM-07｜AI 安全与资源管理

### [AM-07-01｜最小权限与能力清单](07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)

- **目标：** 列明用户、模型、工具、脚本和服务的实际权限。
- **先修：** AM-03-01
- **练习证据：** 为本地模拟项目制作权限矩阵和批准点清单。
- **能力映射：** SAFE, TASK

### [AM-07-02｜Windows 沙盒与安全实验区](07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md)

- **目标：** 限制文件、进程和网络访问，降低操作影响。
- **先修：** AM-07-01, AM-02-02
- **练习证据：** 提交实验区边界和撤销步骤；不得触及授权目录外真实数据。
- **能力映射：** SAFE, TOOLS

### [AM-07-03｜密钥、令牌与认证材料](07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)

- **目标：** 安全存储、注入和轮换凭据，避免提交或泄露。
- **先修：** AM-07-01, AM-02-03
- **练习证据：** 用假凭据演示读取配置和脱敏日志，检查无明文凭据。
- **能力映射：** SAFE, TOOLS

### [AM-07-04｜提示注入与不可信内容防护](07-security-resource-management/AM-07-04-prompt-injection-untrusted-content.md)

- **目标：** 识别文档、网页或工具结果中的指令型攻击。
- **先修：** AM-01-06, AM-07-01
- **练习证据：** 用合成攻击文本说明接受/拒绝理由和隔离策略。
- **能力映射：** SAFE, KNOW

### [AM-07-05｜企业数据边界与 SAP 合成案例](07-security-resource-management/AM-07-05-data-boundaries-sap-synthetic.md)

- **目标：** 区分公开、个人、内部和敏感数据处理边界。
- **先修：** AM-07-01, AM-07-03, AM-07-04
- **练习证据：** 用虚构 ABAP/业务样例制作允许/禁止处理表。
- **能力映射：** SAFE, ABAP

### [AM-07-06｜API、云端与本地资源成本](07-security-resource-management/AM-07-06-api-cloud-local-costs.md)

- **目标：** 比较请求额度、时延、硬件和人工核验成本。
- **先修：** AM-01-07, AM-02-03, AM-06-01
- **练习证据：** 用合成用量制作估算表，标出价格来源日或待核实。
- **能力映射：** RESOURCE

### [AM-07-07｜质量、速度与成本对照评测](07-security-resource-management/AM-07-07-quality-speed-cost-evaluation.md)

- **目标：** 用一致输入和评分标准比较模型与流程。
- **先修：** AM-01-08, AM-03-04, AM-07-06
- **练习证据：** 提交小型合成评测集与评分规则；不填造性能数值。
- **能力映射：** RESOURCE, TASK

### [AM-07-08｜风险分级与发布验收](07-security-resource-management/AM-07-08-risk-grading-release-acceptance.md)

- **目标：** 按影响、可逆性和证据强度制定停止与升级条件。
- **先修：** AM-07-01, AM-07-02, AM-07-03, AM-07-04, AM-07-05, AM-07-06, AM-07-07
- **练习证据：** 为模块 08 原型制作风险矩阵和阻断清单。
- **能力映射：** SAFE, RESOURCE, TASK


## AM-08｜AI 系统整合与实战

### [AM-08-01｜AI 系统架构与信任边界](08-ai-system-integration/AM-08-01-architecture-trust-boundaries.md)

- **目标：** 绘制模型、客户端、服务、数据和人工审批的连接。
- **先修：** AM-02-07, AM-03-04, AM-07-01
- **练习证据：** 交付端到端架构图、数据流与所有外部接口。
- **能力映射：** SYS, SAFE

### [AM-08-02｜Windows PC 与 DXP4800 NAS 分工](08-ai-system-integration/AM-08-02-windows-pc-nas-roles.md)

- **目标：** 设计家用实验环境的文件、计算和备份边界。
- **先修：** AM-04-02, AM-07-01, AM-07-02
- **练习证据：** 提交目录方案和访问矩阵；不配置公网暴露或企业资料。
- **能力映射：** SYS, SAFE

### [AM-08-03｜网络、身份与服务认证](08-ai-system-integration/AM-08-03-network-identity-auth.md)

- **目标：** 规划本机/局域网服务、认证和防火墙入口。
- **先修：** AM-02-04, AM-07-02, AM-07-03, AM-08-02
- **练习证据：** 提交拓扑与端口清单，默认关闭公网入口。
- **能力映射：** SYS, SAFE

### [AM-08-04｜GitHub 仓库与课程内容集成](08-ai-system-integration/AM-08-04-github-course-integration.md)

- **目标：** 管理导航、版本、审阅和敏感信息检查。
- **先修：** AM-04-01, AM-04-02, AM-07-03
- **练习证据：** 提交测试分支变更清单、链接与密钥检查证据。
- **能力映射：** SYS, KNOW, SAFE

### [AM-08-05｜工具服务化与 MCP 集成](08-ai-system-integration/AM-08-05-tool-service-mcp.md)

- **目标：** 将本地脚本封装为受控服务并定义访问协议。
- **先修：** AM-02-08, AM-05-02, AM-08-03
- **练习证据：** 交付本地接口、权限、错误响应和关闭流程。
- **能力映射：** SYS, TOOLS, EXT, SAFE

### [AM-08-06｜PC、NAS、GitHub 与 AI 端到端流程](08-ai-system-integration/AM-08-06-end-to-end-workflow.md)

- **目标：** 整合文件、检索、模型、工具和人工检查。
- **先修：** AM-04-08, AM-05-08, AM-06-08, AM-08-04, AM-08-05
- **练习证据：** 用合成资料提交流程图与证据状态，列明未执行环节。
- **能力映射：** SYS, KNOW, AUTO, MULTI

### [AM-08-07｜系统监控、备份与故障恢复](08-ai-system-integration/AM-08-07-monitoring-backup-recovery.md)

- **目标：** 跟踪运行状态、日志、备份和恢复结果。
- **先修：** AM-05-06, AM-05-08, AM-08-06
- **练习证据：** 用模拟故障完成恢复记录，注明实测与未验证边界。
- **能力映射：** SYS, AUTO, SAFE

### [AM-08-08｜综合项目：受控的个人 AI 工作系统](08-ai-system-integration/AM-08-08-personal-ai-system-capstone.md)

- **目标：** 交付可审查、可恢复且边界清楚的家庭实验原型。
- **先修：** AM-08-01, AM-08-02, AM-08-03, AM-08-04, AM-08-05, AM-08-06, AM-08-07
- **练习证据：** 展示 PC/NAS/GitHub/AI 数据流、权限、证据、风险与交接入口。
- **能力映射：** SYS, TASK, COLLAB, SAFE


## 推荐学习路径与依赖调整

课程 ID 固定，学习路径按实际依赖交错安排：

1. AM-01 全部：形成生成、上下文和证据基础。
2. AM-03 全部：先练任务边界、验收和代理协作。
3. AM-07-01 与 AM-02-02：建立最小权限概念，再学习安全的临时目录和只读命令。
4. AM-07-02、AM-02-03、AM-07-03、AM-02-04：先完成沙盒/CLI/API 基础，再进入密钥与结构化认证实践。
5. AM-07-04 至 AM-07-05，随后 AM-02-01、AM-02-05 至 AM-02-08：再学不可信内容边界、工具调用、Skills 和 MCP。
6. AM-04 全部 → AM-05 全部 → AM-06 全部：知识管理、自动化、本地和多模态。
7. AM-07-06 至 AM-07-08 → AM-08 全部：资源评估、风险验收与系统整合。

上述顺序消除了初稿中 CLI 与沙盒、认证与凭据管理之间的循环依赖。正式冻结前再以课程前置关系表检查所有 ID 存在、无重复和无环。

## 定稿范围

本目录给出 64 个稳定课程 ID、标题、目标、先修、练习产物和能力映射；其作用是教材设计基线。每课正文仍须完整落实[教材规范](LESSON_STANDARD.md)。官方产品说明、SDK、协议、硬件和接口版本需在编写相关课时逐课复核，当前目录不宣称运行过相关实验。

