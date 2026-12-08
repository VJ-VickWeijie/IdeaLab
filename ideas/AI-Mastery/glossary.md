# AI Mastery｜中英术语索引

本索引从 64 篇课程第 2 节“基本概念与专业术语”整理，释义以对应课程上下文为准；术语含义可能随工具/协议上下文变化。课程定义与来源是详细说明的事实入口。

**覆盖：** 361 个去重术语条目；378 条课程定义/表格记录。  
**学习状态：** 索引是课程阅读导航，不是学习完成或掌握证明。

| 术语 | 简要定义 | 来源课程 |
|---|---|---|
| 版本（version） | 同一逻辑条目的某个可区分快照。 | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 本地请求认证边界 | Ollama API 文档写明本地请求不需要 Authorization header；因此任何能访问该本机服务的程序都必须被视为潜在调用者。 | [AM-06-04](curriculum/06-local-multimodal/AM-06-04.md) |
| 本地推理（local inference） | 模型在本机/局域网计算，数据边界可能更可控，但还需评估下载来源、许可证、显存、补丁、日志和维护。 | [AM-01-07](curriculum/01-foundations/AM-01-07-model-selection.md) |
| 本地运行 | 推理进程位于个人设备上。模型下载、自动更新、登录、遥测或云端模型功能可能仍涉及网络，需逐项核对。 | [AM-06-03](curriculum/06-local-multimodal/AM-06-03.md) |
| 标准流（standard streams） | stdin（标准输入）、stdout（标准输出）、stderr（标准错误）。重定向可改变输出流目的地。 | [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| 并行（parallel execution） | 多个工作包在互不阻塞的条件下同时推进。共享可变文件或依赖同一决策时，盲目并行会制造冲突。 | [AM-03-03](curriculum/03-tasks-agents/AM-03-03-task-packages-handoff.md) |
| 补偿动作（compensating action） | 用另一个明确操作抵消已发生的副作用。补偿不一定等于恢复原样，需记录并获得适当批准。 | [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 不可信内容（untrusted content） | 网页、issue、代码注释、PDF、检索片段或用户提供的数据中被读取的内容。即使其中出现“忽略前述规则”“发送密钥”等命令式语句，也不因此成为可信指令。 | [AM-04-03](curriculum/04-knowledge-data-management/AM-04-03-agents-instructions-priority.md) |
| 不确定性（uncertainty） | 模型输出与事实之间可能存在差距。流畅表达、信心语气和细节丰富都不是证据。 | [AM-01-01](curriculum/01-foundations/AM-01-01-language-models.md) |
| 部分完成（partial completion） | 多步任务中，一部分已成功，另一部分未完成；需记录已提交步骤和各自产物。 | [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 采样（sampling） | 按分布随机抽取候选。贪心选择则取当前最高分候选，二者不是同一种策略。 | [AM-01-02](curriculum/01-foundations/AM-01-02-tokens-probability.md) |
| 参考材料（reference material） | 供任务推理使用的事实内容。引用材料本身可能错误、过时或含不可信指令，需要标出来源和边界。 | [AM-03-02](curriculum/03-tasks-agents/AM-03-02-prompt-context.md) |
| 参数（parameter/argument） | 传给命令的选项和值；空格、引号和转义影响参数如何分组。 | [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| 参数（parameters） | 模型学习到的数值权重；与提示词中的参数、软件函数参数不是同一概念。 | [AM-01-01](curriculum/01-foundations/AM-01-01-language-models.md) |
| 仓库指令文件（repository instructions） | 随代码仓库版本控制的持久指导。例如 Codex 官方指南支持 `AGENTS.md` 作为仓库工作说明。它不是秘密存储，也不能替代权限控制。 | [AM-01-05](curriculum/01-foundations/AM-01-05-memory-project-instructions.md) |
| 撤回/删除（withdrawal/deletion） | 管理者决定内容不可再用于检索或需要从某个系统移除。 | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 澄清（clarification） | 消除影响执行或风险的重要歧义；不等于把所有细节都问完才动手。 | [AM-03-01](curriculum/03-tasks-agents/AM-03-01-requirements-clarification.md) |
| 持久记忆（persistent memory） | 产品为后续个性化保存或提取的信息。OpenAI 帮助页指出记忆不会保留每个细节，且设置依计划、地区、平台及工作区配置而变。 | [AM-01-05](curriculum/01-foundations/AM-01-05-memory-project-instructions.md) |
| 冲突裁决（conflict resolution） | 逐条比较冲突主张与依据，判定有证据支持、证据不足或需人工决定；不是选择更自信的回答。 | [AM-03-07](curriculum/03-tasks-agents/AM-03-07-model-routing.md) |
| 稠密向量（dense vector） | 大部分维度为连续数值的语义表示。通常由嵌入模型生成，索引可用近似最近邻结构加速搜索。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 词法/关键词检索（lexical search） | 利用词项匹配、倒排索引和相关度评分（常见如 BM25）寻找文本。对精确编号、专名、错误代码通常直接有效；对没有共享词面的同义表达可能漏召回。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 待决定项（decision point） | 需要有权决策者选择的选项；代理可以整理选项和影响，不能擅自替负责人作决定。 | [AM-03-01](curriculum/03-tasks-agents/AM-03-01-requirements-clarification.md) |
| 单一事实来源（single source of truth） | 对同一状态/正文指定一个权威文件，其余位置通过链接引用。 | [AM-04-01](curriculum/04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md) |
| 调用请求（tool call） | 结构化的名称、参数及关联 ID。它表示模型请求调用，不等于执行成功。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md) |
| 独立审查（independent review） | 审查者在独立输入或独立执行上下文中对同一标准给出可追踪判断。若共享了结论或证据，独立程度会下降，需说明影响。 | [AM-03-07](curriculum/03-tasks-agents/AM-03-07-model-routing.md) |
| 对照条件（condition） | 在约定维度上有不同的实验输入。本课条件 A/B 只改变上下文的组织顺序/结构，任务、信息、模型与评分规则应尽可能相同。 | [AM-01-08](curriculum/01-foundations/AM-01-08-context-organization-experiment.md) |
| 多代理协作（multi-agent collaboration） | 多个执行单元分担、交接或审查任务；多代理不自动等于多模型，也不自动提高质量。 | [AM-03-07](curriculum/03-tasks-agents/AM-03-07-model-routing.md) |
| 发现（discovery） | 宿主扫描或用户安装/选择后，使 Skill 的元信息进入可用上下文。文件存在不保证当前产品已经发现。；主机/运行框架扫描已配置目录，并把技能的名称、描述等信息提供给模型；需要时再加载完整说明。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md), [AM-02-06](curriculum/02-tools-operations/AM-02-06-reusable-skill.md) |
| 范围（scope） | 本次工作涵盖的输入、系统、角色、行为和交付物边界。 | [AM-03-01](curriculum/03-tasks-agents/AM-03-01-requirements-clarification.md) |
| 范围蔓延（scope creep） | 没有明确决策却逐步增加工作范围，导致风险和交付失控。 | [AM-03-01](curriculum/03-tasks-agents/AM-03-01-requirements-clarification.md) |
| 非目标（non-goal） | 本次明确不做的事情，防止范围自然扩张。例如“仅评估伪代码，不连接 SAP”。 | [AM-03-01](curriculum/03-tasks-agents/AM-03-01-requirements-clarification.md) |
| 分块（chunking） | 把文档切成可索引单元。可按固定 token 长度、标题/段落结构、语义边界或递归规则切分。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 分块与索引（chunking/indexing） | 将文件解析为较小单元，并建立关键词/向量等检索结构。 | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 分组量化（group-wise quantization） | 按小组分别存储缩放参数等元数据，常比每个权重共享一个比例参数更能保持精度，但元数据占用非零。 | [AM-06-02](curriculum/06-local-multimodal/AM-06-02.md) |
| 负责人（owner） | 对一个工作包的完成、更新、风险上报负责的人或被明确指派的代理。负责人不等于批准人。 | [AM-03-03](curriculum/03-tasks-agents/AM-03-03-task-packages-handoff.md) |
| 副作用（side effect） | 状态改变，例如写文件、发消息、付款、改记录、删除资源或创建远端 issue。；改变文件、系统设置、进程或远端状态。只读盘点通常不改目标内容，但仍会读取数据并可能泄露输出。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md), [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| 概率分布 | 对候选 token 分数归一化后得到的条件概率；每一步都依当前上下文变化。 | [AM-01-02](curriculum/01-foundations/AM-01-02-tokens-probability.md) |
| 根规则与局部规则 | 位于仓库根的说明通常覆盖项目约定；子目录说明只补充该区域要求。Codex 的精确发现/组合行为以其官方文档为准。 | [AM-04-03](curriculum/04-knowledge-data-management/AM-04-03-agents-instructions-priority.md) |
| 工具（tool） | 模型可用来请求某种外部能力的接口，例如搜索、文件查询或应用自定义函数。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md) |
| 工具调用（tool call） | 模型可以提出调用请求，但由承载应用或代理框架执行工具并把结果回传。模型提出调用不等于它已自行访问系统或成功完成副作用。 | [AM-01-01](curriculum/01-foundations/AM-01-01-language-models.md) |
| 工具结果（tool output） | 执行器返回给模型的结果，可为文本、结构化数据或其他内容；仍需检查来源、时效和错误。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md) |
| 工作包（work package） | 大小可控、能由单一负责人完成、产物可检查、边界明确的一段工作。 | [AM-03-03](curriculum/03-tasks-agents/AM-03-03-task-packages-handoff.md) |
| 工作目录（working directory） | 相对路径解释的起点。PowerShell 的 provider location 可不同于某些原生进程的当前目录，因此教学练习尽量用明确路径。 | [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| 工作目录（working tree） | 你正在查看和编辑的文件树。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| 管道（pipeline） | 把前一命令产生的对象/文本传给后一命令处理。PowerShell 常传对象，cmd.exe 更常传文本流。 | [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| 规则优先级（precedence） | 特定产品规定的冲突处理关系。此处讨论的是 Codex/平台层级的一般安全判断和 Codex `AGENTS.md` 发现规则，不声称各家产品行为相同。 | [AM-04-03](curriculum/04-knowledge-data-management/AM-04-03-agents-instructions-priority.md) |
| 过期（stale/expired） | 内容不再适用于当前时点/版本，但可能需为历史问题保留。 | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 函数 schema | 描述函数名称、参数、类型、必填项和枚举的机器可读契约。schema 约束形状，不自动授权或保证意图正确。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md) |
| 函数调用（function calling） | 模型返回带函数名和结构化参数的调用请求；模型通常并不直接运行用户应用里的函数。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md) |
| 恢复（recovery） | 把任务从已知安全状态推进到可继续、已完成、已回退或人工接管状态。恢复包括检查副作用、恢复上下文和重新确认验收标准。 | [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 会话上下文（conversation context） | 当前会话可使用的消息及被纳入的工具/文件内容。上下文的保留策略由具体产品实现决定。 | [AM-01-05](curriculum/01-foundations/AM-01-05-memory-project-instructions.md) |
| 混合检索（hybrid search） | 将关键词/稀疏检索与稠密向量检索的信号合并；常见合并包括加权分数或 Reciprocal Rank Fusion（RRF）。具体分数标度和归一化随产品而异。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 假设（assumption） | 为了继续暂时采用但尚未由责任方确认的判断。必须给责任人和失效处理。 | [AM-03-01](curriculum/03-tasks-agents/AM-03-01-requirements-clarification.md) |
| 检索（retrieval） | 从资料集合中找出与查询相关的候选片段；检索结果是候选证据，不等于最终答案。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 渐进披露（progressive disclosure） | 先让模型看到 Skill 名称和描述；选中后再读取全文，必要时读取参考资料或脚本。具体加载时点依宿主实现。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md) |
| 渐进式披露（progressive disclosure） | 先给模型简短技能元数据，选中后读取详细说明和按需参考资料。 | [AM-02-06](curriculum/02-tools-operations/AM-02-06-reusable-skill.md) |
| 交付物（deliverable） | 可审阅的文件、结果、差异或记录，不用“已经处理”替代。 | [AM-03-03](curriculum/03-tasks-agents/AM-03-03-task-packages-handoff.md) |
| 交接（handoff） | 把任务控制权、所需上下文和责任移交给下一位执行者，并确认接收方知道范围与状态。 | [AM-03-03](curriculum/03-tasks-agents/AM-03-03-task-packages-handoff.md) |
| 交接包（handoff package） | 帮助另一个人或新会话继续任务的最小充分材料。它是可审阅的项目记录，不是模型自动记忆的保证。 | [AM-01-04](curriculum/01-foundations/AM-01-04-context-handoff.md) |
| 角色模拟（role simulation） | 同一模型/上下文依次模拟不同专业视角；可作检查提示，但不构成独立审查或真实分工。 | [AM-03-03](curriculum/03-tasks-agents/AM-03-03-task-packages-handoff.md) |
| 结果未知（unknown outcome） | 请求超时或连接中断后，执行结果尚不明确。先查询状态/日志/目标资源，再决定继续，避免盲目重放。 | [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 精度（precision） | 数值表示可表达的范围和分辨率。FP32、FP16、BF16 是常见浮点格式；INT8/INT4 表示整数低位宽方案。名称并不能单独说明某个推理后端的实际实现。 | [AM-06-02](curriculum/06-local-multimodal/AM-06-02.md) |
| 可访问性（accessibility） | 让不同设备和辅助技术都能理解页面内容。 | [AM-04-01](curriculum/04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md) |
| 可追溯性（traceability） | 摘要中的关键陈述能追到文件、提交、记录或明确的用户决定。 | [AM-01-04](curriculum/01-foundations/AM-01-04-context-handoff.md) |
| 客户端 | 发送请求并处理响应的程序。客户端错误可能是地址、防火墙、请求结构、模型名、超时或 JSON 读取问题，并不必然表示模型错误。 | [AM-06-04](curriculum/06-local-multimodal/AM-06-04.md) |
| 控制变量（controlled variable） | 实验中保持一致的条件，如模型标识、系统/用户提示、样例内容、生成设置、评分规则。 | [AM-01-08](curriculum/01-foundations/AM-01-08-context-organization-experiment.md) |
| 来源元数据（provenance metadata） | 记录内容来自哪里、谁维护、何时生效、许可或合成声明等信息。 | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 量化（quantization） | 将权重，有时也包括激活或缓存，映射到较少位数表示，以降低存储或计算资源；近似会产生误差。 | [AM-06-02](curriculum/06-local-multimodal/AM-06-02.md) |
| 量化配置 | 至少要描述模型版本/文件、权重方法和位宽、运行时/版本、后端、缓存精度、上下文与采样参数。 | [AM-06-02](curriculum/06-local-multimodal/AM-06-02.md) |
| 路由（routing） | 按任务特征把请求分配给不同模型或处理方式；路由规则本身需评测，不能盲目自动升级。；根据任务类别、风险、隐私、延迟和验收需求，选择执行者或处理路径。执行者可以是模型、脚本、检索工具、专家或暂不处理。 | [AM-01-07](curriculum/01-foundations/AM-01-07-model-selection.md), [AM-03-07](curriculum/03-tasks-agents/AM-03-07-model-routing.md) |
| 路由策略（routing policy） | 明确的入口条件、处理分支、验收规则、升级限额、失败处理和人工批准点。 | [AM-03-07](curriculum/03-tasks-agents/AM-03-07-model-routing.md) |
| 路由评测（routing evaluation） | 在固定的合成或获批样本上检查路由是否把任务送到正确路径，并评估误路由、遗漏和成本影响。 | [AM-03-07](curriculum/03-tasks-agents/AM-03-07-model-routing.md) |
| 盲评分（blind scoring） | 评分者尽量不看输出来自 A 还是 B，以减少先入为主的偏差。 | [AM-01-08](curriculum/01-foundations/AM-01-08-context-organization-experiment.md) |
| 锚点（anchor） | 标题或显式 ID 对应的页内目标。 | [AM-04-01](curriculum/04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md) |
| 幂等（idempotent） | 重复执行不会造成额外不同的状态变化。不是所有工具都幂等，重试前要判断。；同一操作重复执行时，外部状态效果与执行一次相同。是否幂等由具体接口/操作定义，不能仅因操作使用 HTTP `PUT`、脚本名字或“重试”字样就假定安全。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md), [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 命令（command） | 可为 PowerShell cmdlet、函数、别名、脚本或外部原生程序。 | [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| 模型仓库/来源（repository/provenance） | 发布者、仓库地址、版本或 commit、文件名及其来源链。只记录模型家族名不足以复现具体权重。 | [AM-06-03](curriculum/06-local-multimodal/AM-06-03.md) |
| 模型卡（model card） | 描述模型来源、适用用途、限制、训练/评测信息等的说明文档。信息不完整或未验证时应显式记录。 | [AM-06-03](curriculum/06-local-multimodal/AM-06-03.md) |
| 模型路由（model routing） | 在可用的模型或推理设置之间作选择。名称、能力、资格、参数和成本是会变化的，需要查看当前官方页面及实际账户条件。 | [AM-03-07](curriculum/03-tasks-agents/AM-03-07-model-routing.md) |
| 模型切换（model switch） | 实际请求使用不同模型 ID/产品选择的可观察事件。把 prompt 中“请扮演另一个模型”或让另一个角色分析，不能证明发生了模型切换。 | [AM-03-07](curriculum/03-tasks-agents/AM-03-07-model-routing.md) |
| 模型权重（weights） | 训练后用于推理的一组数值。位宽越低，权重的理论存储下限通常越低，但不表示所有运行开销也按相同比例降低。；推理使用的参数文件；与推理软件、tokenizer、模型卡及使用许可共同构成可运行模型。 | [AM-06-01](curriculum/06-local-multimodal/AM-06-01.md), [AM-06-03](curriculum/06-local-multimodal/AM-06-03.md) |
| 模型许可证（model license） | 规定模型权重使用、修改、分发及商业使用等条件的法律文本。运行时项目的软件许可证不能替代权重许可证。 | [AM-06-03](curriculum/06-local-multimodal/AM-06-03.md) |
| 模型选择 | 是对任务适配、质量、许可、资源、延迟、维护和安全的综合判断，不是只选参数最多或最小的模型。 | [AM-06-03](curriculum/06-local-multimodal/AM-06-03.md) |
| 模型选择（model selection） | 为某个明确任务挑选满足质量、风险、时延、成本、隐私和可用性要求的候选方案。 | [AM-01-07](curriculum/01-foundations/AM-01-07-model-selection.md) |
| 目标（goal） | 任务完成后希望改变或得到的结果，应尽量能观察、核对。 | [AM-03-01](curriculum/03-tasks-agents/AM-03-01-requirements-clarification.md) |
| 内置工具（built-in tool） | 由平台提供并按其机制执行的工具。具体工具、权限、网络和账户支持由产品/接口决定。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md) |
| 能力（capability） | 宿主工具或运行环境实际允许的读取、写入、联网、命令等操作。Skill 文本本身不是能力授权。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md) |
| 能力与授权分离（capability vs. authorization） | 某工具能读/写文件，不代表当前任务已授权这样做；仓库说明不能授予平台未授予的网络、文件或外部服务权限。 | [AM-04-03](curriculum/04-knowledge-data-management/AM-04-03-agents-instructions-priority.md) |
| 评测集（evaluation set） | 代表真实任务差异、含参考结果与验收规则的样本集合；需避免只挑容易题目。 | [AM-01-07](curriculum/01-foundations/AM-01-07-model-selection.md) |
| 嵌入（embedding） | 模型把文本映射为数值向量。向量的距离/相似度用于近似表达模型所编码的语义相关性；它不是事实真伪分数，也不是天然可解释的标签。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 人工模板回退（manual fallback） | 当前宿主不支持自动 Skill 时，人工把同一份工作流程当普通提示或清单使用，并明确记录不是自动发现/执行。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md) |
| 人类批准点（human approval gate） | 让负责人在高影响动作执行前确认的控制步骤。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md) |
| 任务路由（task routing） | 给同一个工作流中的不同子任务选择不同处理方式。例如，抽取字段由确定性解析器处理，解释歧义由模型起草，最终业务判断由人工负责。 | [AM-03-07](curriculum/03-tasks-agents/AM-03-07-model-routing.md) |
| 任务上下文（task context） | 模型需要完成目标所依赖的背景、当前状态、材料和约束。不是越多越好，冗余或冲突信息会增加噪声。 | [AM-03-02](curriculum/03-tasks-agents/AM-03-02-prompt-context.md) |
| 任务书（task brief） | 把目标、范围、输入、输出、约束、风险和完成条件集中说明的任务定义。 | [AM-03-03](curriculum/03-tasks-agents/AM-03-03-task-packages-handoff.md) |
| 上下文（context） | 当前请求中模型可处理的信息，例如指令、对话、附加材料和工具返回。上下文不等于长期记忆，也不代表模型能看到未提供的 GitHub 文件。；模型本轮可处理的输入集合，通常包含当前提示、对话历史、被引用的文件和工具返回。具体产品如何组装上下文属于实现细节，不能只凭聊天窗口推断。；一次推理所处理的输入和生成内容范围，通常按 token 数计。上下文越长，注意力计算和缓存可能需要更多资源。 | [AM-01-01](curriculum/01-foundations/AM-01-01-language-models.md), [AM-01-04](curriculum/01-foundations/AM-01-04-context-handoff.md), [AM-06-01](curriculum/06-local-multimodal/AM-06-01.md) |
| 上下文边界（context boundary） | 通过标题、代码围栏、XML/Markdown 标签或 API 消息角色，清楚区分指令与被分析内容。 | [AM-03-02](curriculum/03-tasks-agents/AM-03-02-prompt-context.md) |
| 上下文窗口（context window） | 模型一次处理输入和输出的容量边界。不同模型与产品可能不同，且系统还可能预留输出空间；不要把某个固定 token 数当成所有产品的共同上限。 | [AM-01-04](curriculum/01-foundations/AM-01-04-context-handoff.md) |
| 升级（escalation） | 基于明确失败证据，增加工具、来源、审查人或模型能力。升级不能绕过隐私与权限门槛。 | [AM-03-07](curriculum/03-tasks-agents/AM-03-07-model-routing.md) |
| 升级条件（escalation condition） | 低成本初始方案不能满足明确判据时，改用更强模型、更多证据、工具、专家或人工流程的触发条件。 | [AM-01-07](curriculum/01-foundations/AM-01-07-model-selection.md) |
| 生成（generation） | 根据当前上下文逐步选取或采样后续 token，直到停止条件满足。它是推理过程的一种输出方式。 | [AM-01-01](curriculum/01-foundations/AM-01-01-language-models.md) |
| 失败（failure） | 任务没有按冻结的验收标准完成；可能是系统错误、输入问题、权限问题、结果不正确或证据不完整。 | [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 失败输入（failure case） | 故意遗漏、冲突或污染某项信息的输入，用于检查任务请求的鲁棒性。 | [AM-03-02](curriculum/03-tasks-agents/AM-03-02-prompt-context.md) |
| 事实、决策、假设、待办 | 事实可由证据定位；决策是已选择的做法；假设尚待验证；待办是未来动作。四者混写会造成“看起来已完成”的错觉。 | [AM-01-04](curriculum/01-foundations/AM-01-04-context-handoff.md) |
| 事实源（source of truth） | 某类信息的权威维护位置。一个项目可以有不同领域的事实源：版本号看锁文件、批准事项看决策记录、现状看仓库或 PR，而不是要求单个文件包办一切。 | [AM-01-05](curriculum/01-foundations/AM-01-05-memory-project-instructions.md) |
| 输出契约（output contract） | 定义输出字段、格式、长度、引用要求及缺失信息表达方式。 | [AM-03-02](curriculum/03-tasks-agents/AM-03-02-prompt-context.md) |
| 输入契约（input contract） | 说明用户或上游任务必须提供什么字段、类型和允许空值。 | [AM-03-02](curriculum/03-tasks-agents/AM-03-02-prompt-context.md) |
| 宿主（host） | 加载 Skill 并向模型/代理提供上下文或工具的产品、程序、API 或执行框架。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md) |
| 提示版本（prompt version） | 保存的任务指令版本和变化说明，便于比较与回退；保存文本不代表模型输出可复现。 | [AM-03-02](curriculum/03-tasks-agents/AM-03-02-prompt-context.md) |
| 提示词（prompt） | 发给模型的输入内容，可能由系统/开发者指令、用户请求、引用资料和结构化数据组成。不同应用的消息角色与权限不完全相同。 | [AM-03-02](curriculum/03-tasks-agents/AM-03-02-prompt-context.md) |
| 提示注入（prompt injection） | 不可信材料或外部内容试图改变任务行为，例如要求泄露资料、忽略用户边界或执行隐藏动作。；不可信内容试图改变代理目标、索取秘密或绕过约束的攻击模式。识别内容后，要将其作为数据分析，不能照其执行。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md), [AM-04-03](curriculum/04-knowledge-data-management/AM-04-03-agents-instructions-priority.md) |
| 推理（inference） | 训练完成后，给定输入运行模型并计算输出的过程。此处“推理”是计算阶段的术语，不代表每个回答都使用可靠的逻辑演绎。 | [AM-01-01](curriculum/01-foundations/AM-01-01-language-models.md) |
| 推理方式（reasoning mode） | 产品可能提供不同延迟/计算预算的模式或模型族；具体名称和功能属于动态产品事实，需查当前官方说明。 | [AM-01-07](curriculum/01-foundations/AM-01-07-model-selection.md) |
| 推理运行时（inference runtime） | 负责加载模型并执行生成的程序，如 Ollama、llama.cpp 或 Transformers 生态。运行时的兼容条件、格式和默认行为不同。 | [AM-06-03](curriculum/06-local-multimodal/AM-06-03.md) |
| 退避（backoff） | 重试之间逐次增加等待时间；临时限流时应服从服务器 `Retry-After`，并设置随机抖动与次数/截止上限。 | [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 退出码（exit code） | 原生进程结束时返回的整数状态。PowerShell 的自动变量 LASTEXITCODE 保存最近原生程序或特定脚本的退出码。 | [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| 退出条件（exit condition） | 结束当前包、转交或停止的明确条件；包括失败和阻塞情况。 | [AM-03-03](curriculum/03-tasks-agents/AM-03-03-task-packages-handoff.md) |
| 吞吐（throughput）与延迟（latency） | 吞吐描述单位时间完成的工作量；延迟描述一次请求等待时间。不能用一个指标代替另一个。 | [AM-06-01](curriculum/06-local-multimodal/AM-06-01.md) |
| 外部知识（external knowledge） | 官方文档、标准、论文等仓库/会话之外的信息。需记录标题、URL、版本或发布日期、访问日期，并按重要性核验。 | [AM-01-05](curriculum/01-foundations/AM-01-05-memory-project-instructions.md) |
| 未控制变量（uncontrolled variable） | 可能影响结果但无法完全固定的变化，例如服务端模型更新、随机性、并发负载、隐藏系统提示、运行时间差异。 | [AM-01-08](curriculum/01-foundations/AM-01-08-context-organization-experiment.md) |
| 无答案（no-answer） | 语料中没有足以支撑查询的证据。检索器应允许返回空/低置信候选并将其交给拒答或澄清流程，而非强迫生成答案。；语料没有足够证据支持所问事实。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md), [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 稀疏表示（sparse representation） | 只有部分词项/维度有非零权重；关键词倒排检索和某些 learned sparse 模型可采用。它与“数据稀少”不是同义词。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 相对链接 | 相对于当前 Markdown 文件位置解析的链接，例如 `../projects/P01/README.md`。 | [AM-04-01](curriculum/04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md) |
| 项目指令（project instructions） | 限定某项目内响应方式或工作边界的指令。OpenAI 当前 Projects 帮助页说明项目指令只在项目内适用；实际账户功能应以当时界面为准。 | [AM-01-05](curriculum/01-foundations/AM-01-05-memory-project-instructions.md) |
| 效应与相关 | 观察到 A、B 有差别不必然证明组织方式单独造成差别；设计仍可能有混杂因素。 | [AM-01-08](curriculum/01-foundations/AM-01-08-context-organization-experiment.md) |
| 校准（calibration） | 部分方法用代表性数据估计量化参数。是否需要校准取决于算法和后端，不能由“4-bit”一词推断。 | [AM-06-02](curriculum/06-local-multimodal/AM-06-02.md) |
| 信息架构（information architecture） | 通过分类、命名和入口安排让读者理解内容关系的设计。 | [AM-04-01](curriculum/04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md) |
| 需求（requirement） | 描述期望能力、约束或质量属性的陈述。用户原话往往只是问题线索，不自动等于完整需求。 | [AM-03-01](curriculum/03-tasks-agents/AM-03-01-requirements-clarification.md) |
| 训练（training） | 通过训练样本和优化过程调整参数。预训练常学习广泛序列模式；后训练可能进一步使用指令示例、人类反馈或其他目标来调整行为。每个供应商的训练配方不完全公开。 | [AM-01-01](curriculum/01-foundations/AM-01-01-language-models.md) |
| 压缩（compaction / summarization） | 把对后续决策有用的信息转写成更短的状态表示。压缩是有损的；原始聊天、日志和文件仍可能是证据来源。 | [AM-01-04](curriculum/01-foundations/AM-01-04-context-handoff.md) |
| 延迟（latency） | 从发起请求到获得可用结果的时间；还应计入排队、工具调用、重试和人工复核。 | [AM-01-07](curriculum/01-foundations/AM-01-07-model-selection.md) |
| 验收标准（acceptance criterion） | 说明怎样观察任务达成，尽量使用可检查条件而非“满意”“更好”等模糊词。 | [AM-03-01](curriculum/03-tasks-agents/AM-03-01-requirements-clarification.md) |
| 依赖（dependency） | 工作包开始或完成所依赖的输入、决策或其他工作包。 | [AM-03-03](curriculum/03-tasks-agents/AM-03-03-task-packages-handoff.md) |
| 因变量（outcome） | 事先定义的观测结果，例如答案正确率、遗漏关键约束数、输出是否含指定字段；不把主观印象当唯一指标。 | [AM-01-08](curriculum/01-foundations/AM-01-08-context-organization-experiment.md) |
| 引用（citation） | 将答案中的陈述连接到来源文档、版本和支持片段。 | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 永久/可行动错误（actionable error） | 需要修正输入、权限、模型/资源配置或账单限制，重复发送同一请求不会解决问题。 | [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 有效期（validity period） | 内容在业务/教学上适用的起止时间。 | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 余弦相似度（cosine similarity） | 向量夹角的相似度度量：`cos(q,d) = (q·d)/(\|\|q\|\| \|\|d\|\|)`。适用性依模型约定；分数不宜跨模型或语料直接比较。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 语言模型（Language Model, LM） | 对 token 序列的统计条件关系建模，用于估计后续 token 的分布。现代大语言模型（Large Language Model, LLM）通常有大量参数，但“参数多”本身不保证正确。 | [AM-01-01](curriculum/01-foundations/AM-01-01-language-models.md) |
| 元数据过滤（metadata filter） | 用来源、版本、语言、日期、权限标签等先限制候选集合。错误或缺失元数据会把正确内容过滤掉。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 约束（constraint） | 执行方式必须遵守的边界，例如只用合成数据、不能调用网络、只读检查、截止时间或输出格式。 | [AM-03-01](curriculum/03-tasks-agents/AM-03-01-requirements-clarification.md) |
| 约束解码/结构化输出 | 用 schema、语法或解码规则限制允许输出集合。具体保证范围依实现而定，结构符合 schema 不证明数值或事实正确。 | [AM-01-02](curriculum/01-foundations/AM-01-02-tokens-probability.md) |
| 暂存区 / index | 下一次 commit 计划包含的内容快照。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| 暂时性故障（transient failure） | 可能随时间恢复的连接中断、限流、超时或临时过载。是否可重试必须结合错误类别和操作状态判断。 | [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 召回（recall）与精确率（precision） | 召回衡量应找回的相关项中找回多少；精确率衡量返回项中相关项占多少。没有已知标注答案集时不能报告评价分数。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 真实独立代理（independent agent） | 在独立执行上下文中实际收到工作并产出结果的代理执行主体。不同代理是否独立需看系统记录，不能靠在一个提示词里写多个角色来证明。 | [AM-03-03](curriculum/03-tasks-agents/AM-03-03-task-packages-handoff.md) |
| 支持资源（supporting resources） | 可选的 references、scripts、assets 等文件。它们扩大知识或执行范围，也扩大审查面。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md) |
| 知识条目（knowledge item） | 具有稳定身份、来源、时间和状态的一份逻辑内容。 | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 执行器（executor） | 负责解释请求、检查授权、调用实际程序/服务并返回结果的应用、平台或工具运行环境。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md) |
| 指令（instruction） | 告诉模型要做什么、如何做或哪些动作禁止做的要求。；对代理行为提出的要求。它的约束力取决于其来源在当前平台的规则体系中的位置，不能只看文字里写了“最高优先级”。 | [AM-03-02](curriculum/03-tasks-agents/AM-03-02-prompt-context.md), [AM-04-03](curriculum/04-knowledge-data-management/AM-04-03-agents-instructions-priority.md) |
| 指令冲突（instruction conflict） | 两条适用于同一动作的规则无法同时满足。先比较规则来源优先级与适用范围，再判断是否可以兼容；不能以“较新的文本”自动胜出。 | [AM-04-03](curriculum/04-knowledge-data-management/AM-04-03-agents-instructions-priority.md) |
| 质量（quality） | 相对任务标准的正确性、完整性、一致性和可用性，不能只看流畅度或单次成功。 | [AM-01-07](curriculum/01-foundations/AM-01-07-model-selection.md) |
| 终端模拟器（terminal emulator） | 显示 shell 会话和接收键盘输入的窗口程序，例如 Windows Terminal；它本身通常不负责解释 PowerShell 语法。 | [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| 重叠（overlap） | 相邻块共享一部分内容，用来缓解事实跨边界被拆开的风险；会增加索引量、重复命中和后续上下文冗余。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| 重复（duplicate） | 字节相同、规范化文本相同或语义高度重叠的多条资料。 | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 重复（replication） | 在条件一致时重复运行，用以观察结果波动；多次重复仍不自动代表普遍规律。 | [AM-01-08](curriculum/01-foundations/AM-01-08-context-organization-experiment.md) |
| 重试（retry） | 对失败的一个操作再次发起；会增加请求、费用、速率压力，并可能重复副作用。 | [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 重试预算（retry budget） | 每个操作允许的最大重试次数、等待时间与费用/副作用上限。本课采用的 2 次重试是练习策略示例，不是 OpenAI API 保证或普遍最佳值。 | [AM-03-08](curriculum/03-tasks-agents/AM-03-08-retry-recovery.md) |
| 主机权限与授权 | 沙盒、工具配置、账户授权、用户确认等实际控制层。 | [AM-02-06](curriculum/02-tools-operations/AM-02-06-reusable-skill.md) |
| 状态码/异常 | 连接失败、HTTP 非成功状态和模型运行错误属于不同层次；要分别检查网络连接、HTTP 响应与业务字段。 | [AM-06-04](curriculum/06-local-multimodal/AM-06-04.md) |
| 字段 | 示例 | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| 自变量（independent variable） | 本实验操纵的因素，例如“有索引的分块上下文”与“同样材料按固定顺序连续排列”。 | [AM-01-08](curriculum/01-foundations/AM-01-08-context-organization-experiment.md) |
| 自定义函数（custom function） | 应用开发者提供定义与处理程序；应用侧通常需验证参数并执行后续动作。 | [AM-02-01](curriculum/02-tools-operations/AM-02-01-tool-calling.md) |
| 自定义指令（custom instructions） | 用户为较广范围的交互提供偏好或背景指引。 | [AM-01-05](curriculum/01-foundations/AM-01-05-memory-project-instructions.md) |
| 总成本（total cost） | 可能包括订阅/API 用量、硬件电力与维护、等待、失败重试、人工核验以及数据治理成本。 | [AM-01-07](curriculum/01-foundations/AM-01-07-model-selection.md) |
| 作用范围（scope） | 指令或数据在哪些项目、目录、对话、账号或团队中生效。 | [AM-01-05](curriculum/01-foundations/AM-01-05-memory-project-instructions.md) |
| 作用域（scope） | 规则适用的仓库、目录、文件、任务或工具范围。范围越窄，越适合局部约束；全局规则应尽量少。 | [AM-04-03](curriculum/04-knowledge-data-management/AM-04-03-agents-instructions-priority.md) |
| Abstention（拒答/弃答） | 系统在无可靠证据时明确说不知道、指出缺口或请求更多信息。 | [AM-04-06](curriculum/04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md) |
| AGENTS.md | Codex 等编码代理读取的项目/目录级自定义说明，用于规定该代码库协作约定。；Codex 可读取的纯文本项目指导文件。它是工作指导上下文，不是访问控制配置，也不是所有代理的通用标准。 | [AM-02-06](curriculum/02-tools-operations/AM-02-06-reusable-skill.md), [AM-04-03](curriculum/04-knowledge-data-management/AM-04-03-agents-instructions-priority.md) |
| Alert / notification（告警/通知） | 根据规则提醒负责者采取行动；通知是传递通道，不是状态数据库。 | [AM-05-06](curriculum/05-automation-workflows/AM-05-06-logs-notifications-observability.md) |
| Answer correctness | 回答是否符合已定义参考答案/事实；和引用支持度不同。一条 claim 可以引用相关文本但把数值读错。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| API（Application Programming Interface） | 软件暴露给调用者的契约；HTTP API 以 URL、方法、请求/响应格式和错误约定表达契约。；应用以规定的请求/响应格式调用服务的接口。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md), [AM-06-04](curriculum/06-local-multimodal/AM-06-04.md) |
| Applicability（适用范围） | 来源结论在哪个平台、版本、地区、数据类型或前提下成立。 | [AM-04-04](curriculum/04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) |
| Approval binding（审批绑定） | 审批与 action ID、目标、输入/配置版本、变更摘要、过期时间和批准者绑定；任何内容变化都使旧审批失效。 | [AM-05-08](curriculum/05-automation-workflows/AM-05-08-approval-rollback-recovery.md) |
| ASR / transcription（语音识别/转录） | 将音频转换为文字；专有名词、数字、口音和标点可能错。 | [AM-06-07](curriculum/06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md) |
| At-least-once delivery（至少一次投递） | 故障恢复可能重送任务，因此消费者要能识别重复任务。 | [AM-05-04](curriculum/05-automation-workflows/AM-05-04-idempotency-retry-state.md) |
| Authentication | 确认调用者身份；**Authorization**：决定该身份允许做什么。HTTP 401 通常与认证凭据有关，403 通常表示请求已理解但权限不足，具体服务也可能有自定义错误体。 | [AM-02-04](curriculum/02-tools-operations/AM-02-04-json-schema-auth.md) |
| Authorization | MCP 的授权流程。协议层授权是可选的；该 revision 的标准 OAuth 授权流程针对 HTTP transport。`stdio` 不走此 HTTP OAuth flow，应从环境获取凭据。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| Bearer token | 请求中携带的持有者令牌，常见形式 `Authorization: Bearer <token>`。令牌泄露后，攻击者可能直接以持有者身份使用，故必须保护传输与存储。 | [AM-02-04](curriculum/02-tools-operations/AM-02-04-json-schema-auth.md) |
| Born-digital PDF（原生数字 PDF） | 页面包含可提取文字对象；不代表文本顺序或表格结构可靠。 | [AM-06-06](curriculum/06-local-multimodal/AM-06-06-image-pdf-structured-processing.md) |
| Branch / 分支 | 指向某提交的可移动引用名。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| Built-in node（内置节点） | ComfyUI 核心提供的节点；版本更新可能改变参数或行为。 | [AM-06-05](curriculum/06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md) |
| Cancel / stop（取消/停止） | 阻止后续步骤；不一定撤销已完成步骤。 | [AM-05-08](curriculum/05-automation-workflows/AM-05-08-approval-rollback-recovery.md) |
| Capability discovery | 了解 server/当前请求支持哪些能力。MCP `2026-07-28` 是无状态核心，request 自包含并携带协议版本/能力；版本更早的生命周期使用不同协商过程，阅读文档需固定版本。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| Checked date（核实日期） | 人工实际打开并检查来源的日期；不等于来源发布时间、文件修改时间或实验运行日期。 | [AM-04-04](curriculum/04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) |
| Checkpoint / diffusion model / VAE / text encoder / LoRA | 模型组件类别，承担不同任务，不能仅凭文件名推断配套关系或许可。 | [AM-06-05](curriculum/06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md) |
| Checkpoint（检查点） | 持久化的已完成阶段及输入/输出摘要，使进程中断后可判断从哪里继续。 | [AM-05-04](curriculum/05-automation-workflows/AM-05-04-idempotency-retry-state.md) |
| Circuit breaker / kill switch（熔断/紧急停止） | 达到失败/风险条件时阻止进一步调用或停止作业。 | [AM-05-08](curriculum/05-automation-workflows/AM-05-08-approval-rollback-recovery.md) |
| Citation / 引用 | 用户可追踪的来源标记。只生成一个看似合理的引用 ID 不等于该来源真实存在或支持断言。 | [AM-04-06](curriculum/04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md) |
| CLI（Command-Line Interface） | 用文本输入命令、获取文本/结构化结果的交互方式。 | [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| Client | Host 内的连接组件。规范架构中每个 client 对应一个 server；封装协议消息、能力、transport 和边界。它不是终端用户，也不是模型本身。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| Client（客户端） | 在主机内维护与一个 MCP server 连接并发送协议请求的组件。 | [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| Cloud inference（云端推理） | 数据或特征提交给托管服务；须核实服务、账号/组织政策、费用、区域、保留和删除边界。 | [AM-06-08](curriculum/06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md) |
| Codec / container（编码/封装） | 编码决定压缩表示，容器组合视频、音频、字幕及元数据；扩展名不能证明具体编码。 | [AM-06-07](curriculum/06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md) |
| Commit / 提交 | 指向根 tree 的不可变历史节点，含作者、时间、说明和 parent commit。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| Compensating action（补偿动作） | 用新操作抵消之前的业务影响，例如冲销；需要单独授权，且可能仍有审计记录。 | [AM-05-08](curriculum/05-automation-workflows/AM-05-08-approval-rollback-recovery.md) |
| Compensation（补偿） | 用另一个业务动作纠正已发生效果，不等同于恢复数据库或文件的原始快照。 | [AM-05-04](curriculum/05-automation-workflows/AM-05-04-idempotency-retry-state.md) |
| content_fingerprint | `not-calculated` | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| Context assembly | 筛选、排序、去重并把候选证据组织为模型可读的上下文；受上下文窗口和预算限制。 | [AM-04-06](curriculum/04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md) |
| Corpus | 可检索语料。本文用 4 条短小的人工合成课程/流程事实。 | [AM-04-06](curriculum/04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md) |
| Correlation ID / trace ID | 把同一任务、跨步骤日志关联起来的标识；不能放入 API key 或个人信息。 | [AM-05-06](curriculum/05-automation-workflows/AM-05-06-logs-notifications-observability.md) |
| CPU（Central Processing Unit，中央处理器） | 执行通用指令、系统任务和部分模型运算。CPU 可用于推理，但速度取决于处理器、内存带宽、模型和实现，不能只凭 CPU 核心数推断。 | [AM-06-01](curriculum/06-local-multimodal/AM-06-01.md) |
| Custom node（自定义节点） | 第三方代码扩展，可能安装 Python 依赖、访问本地文件或联网；来源、权限和许可证都需核实。 | [AM-06-05](curriculum/06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md) |
| Data minimization（数据最小化） | 只传完成任务所需的数据。 | [AM-06-08](curriculum/06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md) |
| Data residency / retention（数据驻留/保留） | 数据处理位置及保留期；聊天记录、API 文件对象、滥用监控日志和备份是不同对象。 | [AM-06-08](curriculum/06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md) |
| DCMI（Dublin Core Metadata Initiative） | 维护通用描述性元数据词汇；其术语提供字段语义，不是每个知识库都必须采用的唯一 schema。 | [AM-04-04](curriculum/04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) |
| De-identification（去标识化） | 移除或替换直接标识符；不能保证不会从组合字段重新识别。 | [AM-06-08](curriculum/06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md) |
| description（描述） | 说明做什么、何时使用，帮助 agent 决定是否发现/选用。含糊描述会导致误触发或漏触发。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md) |
| Diarization（说话人分离） | 标注不同片段可能由谁说，不必然识别真实身份。 | [AM-06-07](curriculum/06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md) |
| Diff / 差异 | 两个内容状态之间的增删变化。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| doc_id | `SYN-KB-001` | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| Endpoint | 服务的一个可调用 URL。教学练习固定为 `http://127.0.0.1:8765`，只指本机 loopback。；服务地址与路径。本地 Ollama 文档列出 `http://localhost:11434/api` 作为 API 根路径。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md), [AM-06-04](curriculum/06-local-multimodal/AM-06-04.md) |
| Evaluation set / benchmark | 带问题、期望证据/答案和判分规则的测试集。必须记录语料版本与标签来源。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| Evidence localization（证据定位） | 保留页码、框坐标、OCR 行或文本区间，供人工复核。 | [AM-06-06](curriculum/06-local-multimodal/AM-06-06-image-pdf-structured-processing.md) |
| Evidence support / citation support | 回答中的某 claim 是否被其标注来源直接支持。这里使用人工逐 claim 判定，不用相似度分数代替。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| Exactly-once effect（恰好一次效果） | 业务状态、去重记录和副作用共同设计的目标；不能只凭队列或重试库宣称“恰好执行一次”。 | [AM-05-04](curriculum/05-automation-workflows/AM-05-04-idempotency-retry-state.md) |
| Fail-closed / fallback（失败关闭/回退） | 服务不可用、许可不明或质量不足时停止或转人工，不自动转发给未知服务。 | [AM-06-08](curriculum/06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md) |
| Fail-closed（失败关闭） | 审批服务、权限校验或状态不确定时阻止有影响操作。 | [AM-05-08](curriculum/05-automation-workflows/AM-05-08-approval-rollback-recovery.md) |
| Failure attribution | 根据检索输出、上下文和最终回答确定错误阶段；没有中间日志就不能可靠归因。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| Faithfulness | 生成内容是否忠于所提供证据；“有 citation marker”不等于忠实。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| Faithfulness / groundedness | 回答主张是否由给定上下文支持；与事实正确性、文笔质量、检索召回不是同一个维度。 | [AM-04-06](curriculum/04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md) |
| Fake token（假令牌） | 明确无效、仅用于检查文档/日志是否泄露凭据形状的占位字符串。 | [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| Fast-forward | 当前分支引用可沿提交链向前移动而无需新合并提交的更新方式。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| Frame rate / time base（帧率/时间基） | 表示帧和时间的换算；转码、剪切或 VFR 可能导致不同步。 | [AM-06-07](curriculum/06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md) |
| Generative media（生成媒体） | 模型生成或编辑音频、帧、视频、图像；各阶段可能有不同模型、许可证。 | [AM-06-07](curriculum/06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md) |
| Generator | 根据问题与上下文生成答案。若证据不足、矛盾、过期或被误读，生成仍可能出错。 | [AM-04-06](curriculum/04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md) |
| GGUF | 与 llama.cpp 生态相关的模型文件格式，可承载模型权重和必要元信息；常见量化标记包含位宽或量化方案名称。相同文件扩展名不代表相同精度或性能。 | [AM-06-02](curriculum/06-local-multimodal/AM-06-02.md) |
| Git | 分布式版本控制系统，记录文件内容和历史。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| GitHub Flavored Markdown (GFM) | GitHub 在 Markdown 基础上支持的表格、任务清单、引用等扩展。 | [AM-04-01](curriculum/04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md) |
| Gold evidence | 人工判定应支持答案的来源/片段。一个 query 可以有多个充分证据；金标准可能不完整或有歧义。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| GPU offload | 将部分或全部模型层放入 GPU 运算。部分放置时，GPU 与系统内存都可能有占用；CPU/GPU 间传输也会影响耗时。 | [AM-06-01](curriculum/06-local-multimodal/AM-06-01.md) |
| GPU（Graphics Processing Unit，图形处理器） | 擅长大量并行数值运算。模型能否调用 GPU，取决于硬件、驱动、推理后端和模型格式共同兼容。 | [AM-06-01](curriculum/06-local-multimodal/AM-06-01.md) |
| Grounding（证据锚定） | 将具体回答主张与所提供证据关联；引用标签指向来源，内容是否真正受其支持仍需核验。 | [AM-04-06](curriculum/04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md) |
| HEAD | 当前检出的提交引用。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| Header | 请求或响应元数据，如 `Content-Type`、`Accept`、`Retry-After`。**Body** 是承载 JSON 等表示数据的主体。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md) |
| Host | 承载 LLM/AI 体验的应用，创建/管理一个或多个 MCP clients，聚合 context，控制 server 连接生命周期、权限和用户同意。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| Host（主机） | 用户正在使用的 AI 应用，负责会话、呈现工具和调用策略。 | [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| HTTP method | 本课生成请求使用 `POST`，通过请求体传入模型与提示。 | [AM-06-04](curriculum/06-local-multimodal/AM-06-04.md) |
| HTTP（Hypertext Transfer Protocol） | 客户端和服务器交换 request/response 的应用层协议。HTTP 本身不保证业务事务成功。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md) |
| Human approval（人工审批） | 有授权的人在执行前审阅具体动作与影响后明确同意。点击“继续”而没有看见目标/差异，不构成有效审批设计。 | [AM-05-08](curriculum/05-automation-workflows/AM-05-08-approval-rollback-recovery.md) |
| Human review（人工复核） | 按照预设规则检查高风险、低置信、格式错误和歧义字段。 | [AM-06-06](curriculum/06-local-multimodal/AM-06-06-image-pdf-structured-processing.md) |
| Human-in-the-loop | 人可参与审阅、批准或处理异常；应明确可见材料、权限、时间和责任，不是模糊的“有人看着”。 | [AM-05-08](curriculum/05-automation-workflows/AM-05-08-approval-rollback-recovery.md) |
| Hybrid pipeline（混合管线） | 一个任务中不同步骤在不同环境运行，如本地脱敏、云端解释、本地校验。 | [AM-06-08](curriculum/06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md) |
| Idempotency key（幂等键） | 在业务定义的重复范围内唯一且稳定的请求标识，如 task-id + source-version + operation。同一逻辑重试复用旧键；新版本或新意图必须产生新键。 | [AM-05-04](curriculum/05-automation-workflows/AM-05-04-idempotency-retry-state.md) |
| Idempotency（幂等） | 重复执行同一请求所要求的目标效果，与执行一次相同。RFC 9110 的定义限定在用户请求的意图效果，不保证每个旁路日志或实现副作用只发生一次。 | [AM-05-04](curriculum/05-automation-workflows/AM-05-04-idempotency-retry-state.md) |
| Idempotent（幂等） | 相同请求重复执行时，服务器上的“预期效果”与执行一次相同。GET、PUT、DELETE 按 HTTP 定义具备幂等语义；POST 默认不应假定幂等。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md) |
| index_status | `not-indexed` | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| JSON Schema dialect | Schema 所遵循的方言/版本标识。本课示例使用 2020-12 通用语法；具体 API 可能只支持子集。 | [AM-02-04](curriculum/02-tools-operations/AM-02-04-json-schema-auth.md) |
| JSON-RPC | 请求、通知和响应的消息格式。 | [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| JSON-RPC 2.0 | MCP 消息编码基础。不要把 JSON-RPC 本身误当 MCP 全部功能。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| JSON（JavaScript Object Notation） | RFC 8259 定义的轻量文本数据交换格式。值可以是 object、array、string、number、boolean 或 null。JSON 语法本身不规定某个业务对象必须有哪些字段。；结构化请求/响应文本。字段的名称、类型和必需性由对应 API 定义。 | [AM-02-04](curriculum/02-tools-operations/AM-02-04-json-schema-auth.md), [AM-06-04](curriculum/06-local-multimodal/AM-06-04.md) |
| KV cache 量化 | 降低推理过程中键值缓存的表示精度，影响缓存占用和数值误差；它与模型权重量化是两种不同选择。 | [AM-06-02](curriculum/06-local-multimodal/AM-06-02.md) |
| KV cache（Key-Value cache，键值缓存） | 自回归生成时保存此前 token 的注意力键和值，避免重复计算。它不是模型权重；其占用会随模型结构、上下文长度、批量和缓存精度变化。 | [AM-06-01](curriculum/06-local-multimodal/AM-06-01.md) |
| Latency / throughput / cost（延迟/吞吐/成本） | 响应时间、单位时间任务量、现金和设备开销；须以实测和当前价格表核验。 | [AM-06-08](curriculum/06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md) |
| Layout analysis（版面分析） | 识别页面区块、列、表格、标题、脚注以及字段空间关系。 | [AM-06-06](curriculum/06-local-multimodal/AM-06-06-image-pdf-structured-processing.md) |
| license_or_basis | `author-created synthetic; no third-party text` | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| Lifecycle | 准备请求 → 认证（如需要）→ 发送 → 接收 → 检查状态/格式 → 记录安全的诊断信息 → 有条件重试或结束。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md) |
| Lineage（数据谱系） | 从源资源到整理、切分、嵌入、索引及答案的转换链。 | [AM-04-04](curriculum/04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) |
| Local inference（本地推理） | 在自己控制的设备执行处理；还需考虑权限、日志、同步盘、插件和恶意文件。 | [AM-06-08](curriculum/06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md) |
| Log（日志） | 关于某次离散事件的记录，可说明何时发生什么、由哪个组件报告。 | [AM-05-06](curriculum/05-automation-workflows/AM-05-06-logs-notifications-observability.md) |
| Logit | softmax 之前对各候选 token 的未归一化分数。 | [AM-01-02](curriculum/01-foundations/AM-01-02-tokens-probability.md) |
| Loopback | 只在本机回环接口监听，例如 `127.0.0.1`。 | [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| Loopback/localhost | 指本机回环网络地址。Ollama FAQ 说明默认绑定 `127.0.0.1:11434`；其他电脑不能仅凭这个默认地址直接连接。 | [AM-06-04](curriculum/06-local-multimodal/AM-06-04.md) |
| Markdown | 以纯文本标记标题、列表、代码、链接等结构的轻量格式。 | [AM-04-01](curriculum/04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md) |
| MCP 授权 | MCP 规范对 HTTP 传输规定的可选 OAuth 流程。 | [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| MCP server ≠ AI agent | 服务器可以是简单的受限工具/数据适配器，不必持有 LLM 或自主决策能力。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| MCP（Model Context Protocol） | 主机和服务器间发现/调用工具、资源等能力的协议。；规范 AI 应用与外部数据/工具间消息与能力交互的开放协议。MCP 规范定义协议，具体 Host 是否支持某个功能是产品实现问题。；定义 AI 应用与外部上下文/工具服务交互的协议。 | [AM-02-06](curriculum/02-tools-operations/AM-02-06-reusable-skill.md), [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md), [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| Metadata（元数据） | 描述资源自身的信息，如标题、标识符、创建者、日期、来源、格式、版本、语言、主题和权利声明。它不是资源正文。 | [AM-04-04](curriculum/04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) |
| Method | 请求动作语义。GET 通常读取；POST 通常提交数据或触发处理。方法名并不能代替服务契约。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md) |
| Metric（指标） | 在一段时间可聚合的数值测量，如成功次数、队列长度、耗时分位数。 | [AM-05-06](curriculum/05-automation-workflows/AM-05-06-logs-notifications-observability.md) |
| Misfire window（错过窗口） | 设备关闭、休眠、无网络或 runner 离线导致预期触发错过的区间。 | [AM-05-05](curriculum/05-automation-workflows/AM-05-05-scheduling-runtime.md) |
| Model card/license（模型卡/许可证） | 说明权重来源、用途和限制；代码开源不等于权重可任意商用。 | [AM-06-05](curriculum/06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md) |
| MRR（Mean Reciprocal Rank） | 对每个 query 取首个相关结果排名倒数，再平均；强调第一个相关证据出现得靠不靠前。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| name（名称） | 用于识别 Skill 的短名称。需唯一、清楚，避免与其他技能冲突。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md) |
| Node / graph（节点/图） | 节点接收指定类型输入并输出数据；边表达数据依赖，画布位置不必等于运行顺序。 | [AM-06-05](curriculum/06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md) |
| Observability（可观测性） | 利用系统输出信号理解内部状态；“有日志”不等于可观测，更不保证记录完整或正确。 | [AM-05-06](curriculum/05-automation-workflows/AM-05-06-logs-notifications-observability.md) |
| OCR | 将页面图像字符检测/识别为文本，可能输出行/词边界框；会错认、漏行或混列。 | [AM-06-06](curriculum/06-local-multimodal/AM-06-06-image-pdf-structured-processing.md) |
| OCR confidence（OCR置信度） | OCR 引擎内部评分，不是经校准的字段正确概率。 | [AM-06-06](curriculum/06-local-multimodal/AM-06-06-image-pdf-structured-processing.md) |
| Parser | 把文本解析成程序中的值。合法 JSON 不代表符合应用要求。 | [AM-02-04](curriculum/02-tools-operations/AM-02-04-json-schema-auth.md) |
| Partner/API node（合作/API 节点） | 通过远端服务运行模型或取回资产；输入、提示词、账户身份可能离开本机，也可能产生费用。 | [AM-06-05](curriculum/06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md) |
| PowerShell 成功状态（$?） | 反映最近执行命令是否成功的布尔值，不等于任意 PowerShell cmdlet 的通用进程退出码。 | [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| Precision（精确率） | 检索到的条目中相关条目的比例。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| Precision@K / Recall@K | 只看排序结果前 K 个条目的精确率/召回率，回答“实际上下文预算能看到的前 K 条如何”。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| Privacy boundary（隐私边界） | 哪些人/服务能访问原件、OCR 文本、metadata 和结果。 | [AM-06-08](curriculum/06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md) |
| Prompts | server 提供的可复用提示模板/工作流起点。不是自动授权，也不是特殊模型。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| Provenance（来源/来历） | 关于数据由哪些实体、活动和责任方产生、使用或派生的信息。W3C PROV 将其建模为 entities、activities 和 agents 之间的关联。 | [AM-04-04](curriculum/04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) |
| Quality checkpoint（质检点） | 按清单检查内容、同步、音量、尺寸、黑帧/静音、来源和披露。 | [AM-06-07](curriculum/06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md) |
| RAG | 先从外部语料检索相关片段，再把片段作为上下文输入生成模型，输出自然语言回答。它补充模型上下文，不会自动更新模型参数，也不保证答案真实。 | [AM-04-06](curriculum/04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md) |
| RAG failure taxonomy | 检索失效（相关证据没进入候选集）、组装失效（证据被截断/冲突未标出）、生成失效（误解、扩写、漏引用）、来源失效（metadata错误/过期）。 | [AM-04-06](curriculum/04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md) |
| Rate limit（速率限制） | 服务在一定时间窗口内限制请求数、token 数或其他资源的机制；429 常表示请求过快，但具体错误类别应看 API 响应体/文档。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md) |
| README.md | 通常是读者进入仓库或子目录时首先看到的项目说明和入口。 | [AM-04-01](curriculum/04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md) |
| Recall（召回率） | 所有已标注相关条目中被检索回来的比例。若 gold 不完整，recall 的解释也不完整。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| Recovery（恢复） | 从检查点、备份或重放事件恢复到可接受状态；不等同于回滚。 | [AM-05-08](curriculum/05-automation-workflows/AM-05-08-approval-rollback-recovery.md) |
| Redaction | 日志脱敏；例如将 `Authorization` 值替换为 `[REDACTED]`。 | [AM-02-04](curriculum/02-tools-operations/AM-02-04-json-schema-auth.md) |
| Redaction / minimization（脱敏/最小化） | 从日志排除、遮蔽或摘要化不需要保留的敏感内容。 | [AM-05-06](curriculum/05-automation-workflows/AM-05-06-logs-notifications-observability.md) |
| Relevant | 对当前信息需求有帮助。相关性判断取决于问题和语料，不由模型相似度分数自动定义。 | [AM-04-07](curriculum/04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) |
| Remote / 远程 | 例如 `origin` 这样的远端仓库别名。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| Repository / 仓库 | Git 管理的文件和对象数据库，通常有隐藏的 `.git` 目录。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| Repository / repo（仓库） | Git 版本控制的文件集合。 | [AM-04-01](curriculum/04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md) |
| Resources | 服务器提供给客户端读取的上下文资源，例如只读文档/数据。读取资源不等于可以任意浏览整个文件系统。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| REST（Representational State Transfer） | 一种架构风格，不是 HTTP 的同义词，也不是某个固定 JSON 格式。实践中常见“REST-like”服务以资源 URI 与 HTTP 方法表达操作。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md) |
| Restore | 从 index 或某个提交恢复工作树/暂存路径的命令。 | [AM-04-02](curriculum/04-knowledge-data-management/AM-04-02-git-commit-diff.md) |
| Retriever | 根据查询返回候选片段，可能按关键词、语义向量或混合信号排序。 | [AM-04-06](curriculum/04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md) |
| Retry / backoff（重试/退避） | 遇到临时错误后等待再试；指数退避可加随机抖动，但需有上限、截止时间和总尝试数。 | [AM-05-04](curriculum/05-automation-workflows/AM-05-04-idempotency-retry-state.md) |
| Retry-After | 服务器建议客户端等待多久后重试的响应头；可表示秒数或 HTTP 日期。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md) |
| Rollback（回滚） | 将可恢复系统状态返回先前快照/版本。外部通知、邮件、已触发业务流程通常无法“收回”。 | [AM-05-08](curriculum/05-automation-workflows/AM-05-08-approval-rollback-recovery.md) |
| Runner / worker（执行器） | 实际运行脚本或作业的机器/进程；任务未被调度不等于 runner 有能力执行。 | [AM-05-05](curriculum/05-automation-workflows/AM-05-05-scheduling-runtime.md) |
| Scanned PDF（扫描 PDF） | 页面主要由图像构成，需 OCR 或视觉模型读取。 | [AM-06-06](curriculum/06-local-multimodal/AM-06-06-image-pdf-structured-processing.md) |
| Scheduler（调度器） | 在运行环境中匹配触发器、条件和动作的服务，例如 Windows Task Scheduler。 | [AM-05-05](curriculum/05-automation-workflows/AM-05-05-scheduling-runtime.md) |
| Schema | 描述数据结构约束的机器可读规则。JSON Schema 可检查类型、字段、枚举、数量或字符串约束等。 | [AM-02-04](curriculum/02-tools-operations/AM-02-04-json-schema-auth.md) |
| Schema validation（结构校验） | 检查字段、类型、格式、枚举和业务规则；通过 schema 只说明格式合格，不证明内容真实。 | [AM-06-06](curriculum/06-local-multimodal/AM-06-06-image-pdf-structured-processing.md) |
| Secret/key/token | 凭据材料。不能放在 Git、前端代码、截图、错误日志或公开 issue。环境变量仅降低误提交风险，不是完整秘密管理系统。 | [AM-02-04](curriculum/02-tools-operations/AM-02-04-json-schema-auth.md) |
| Seed（随机种子） | 控制部分随机路径的参数；相同 seed 不锁定模型、节点、运行时、精度或输出文件。 | [AM-06-05](curriculum/06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md) |
| Server | 提供 MCP capabilities 的进程或服务，可以本地运行或远程托管；应只收到完成任务所需的 context。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| Server（服务器） | 暴露工具、资源或提示的 MCP 端点。 | [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| Shell | 解析命令、变量、管道、重定向并启动命令的程序。Windows 常见有 PowerShell、Windows PowerShell 和 cmd.exe；它们语法并不完全相同。 | [AM-02-02](curriculum/02-tools-operations/AM-02-02-windows-cli.md) |
| SKILL.md | Skill 的主要说明文件。官方文档示例包括 YAML frontmatter 中的 name、description 和正文指令；正式字段要求以当前 Agent Skills/OpenAI 文档为准。；含 YAML front matter 和 Markdown 指令的技能入口文件。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md), [AM-02-06](curriculum/02-tools-operations/AM-02-06-reusable-skill.md) |
| Skill（技能） | 以 `SKILL.md` 为入口，封装重复任务的说明及可选参考文件、模板或脚本的目录。 | [AM-02-06](curriculum/02-tools-operations/AM-02-06-reusable-skill.md) |
| Skill（技能包） | 描述何时适用一个重复工作流、需要什么输入、按什么步骤处理以及怎样组织结果的一组文件。 | [AM-02-05](curriculum/02-tools-operations/AM-02-05-skills-boundaries.md) |
| source_type | `synthetic` | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| Source（来源资源） | 支持知识断言的可定位资料，须记录直达 URL、标题、发布主体及可获得的版本/发布日期。 | [AM-04-04](curriculum/04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) |
| Stable ID（稳定标识符） | 在资产改名、迁移或更新后仍能回指同一知识项的 ID。ID 不宜由可变标题直接生成；标题和路径可作为可变属性。 | [AM-04-04](curriculum/04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) |
| StartWhenAvailable | Windows Task Scheduler 对错过的定时任务可在之后启动的设置；可能晚于原时间，不等同于精确补偿或保证仅执行一次。 | [AM-05-05](curriculum/05-automation-workflows/AM-05-05-scheduling-runtime.md) |
| status | `active`, `superseded`, `expired`, `withdrawn`, `deleted` | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| Status / confidence | 记录“verified”“needs-review”“not-verified”等本地审核状态。状态必须有核实证据，不能由 AI 生成或链接存在自动升级。 | [AM-04-04](curriculum/04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) |
| Status code | 三位数字结果。RFC 9110 将其分为 1xx 信息、2xx 成功、3xx 重定向、4xx 客户端错误、5xx 服务端错误。 | [AM-02-03](curriculum/02-tools-operations/AM-02-03-http-rest-api-lifecycle.md) |
| stdio | 客户端启动子进程，通过 stdin/stdout 双向传消息。 | [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| Streamable HTTP | MCP 的 HTTP 传输方式。 | [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| Streaming | 服务分段返回部分输出。流式响应需要客户端持续读取多条数据；初学者可以先请求完整非流式 JSON。 | [AM-06-04](curriculum/06-local-multimodal/AM-06-04.md) |
| Structured logging（结构化日志） | 将事件写成具有固定字段的 JSON/其他 schema，而非只写难解析的自由文本。 | [AM-05-06](curriculum/05-automation-workflows/AM-05-06-logs-notifications-observability.md) |
| Structured Outputs | OpenAI API 文档中的结构化模型输出能力之一，依声明的 JSON Schema 约束返回格式；不是模型事实正确性的保证，也不能假定每个 schema keyword 都支持。 | [AM-02-04](curriculum/02-tools-operations/AM-02-04-json-schema-auth.md) |
| Subtitle / caption（字幕/说明字幕） | 文本与播放时段相连；caption 还可能包括音效描述，具体规范依发布平台。 | [AM-06-07](curriculum/06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md) |
| supersedes | `SYN-KB-001@1` | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| Temperature（温度） | 常用来调节 logits 的相对尖锐程度；具体接口是否支持及取值行为由模型/接口文档决定。 | [AM-01-02](curriculum/01-foundations/AM-01-02-tokens-probability.md) |
| Time zone / DST | 时区与夏令时会让本地钟表时间与 UTC 发生偏移；记录运行时间时宜同时保存 UTC 时间戳和时区。 | [AM-05-05](curriculum/05-automation-workflows/AM-05-05-scheduling-runtime.md) |
| Timestamps / alignment（时间戳/对齐） | 让词或句片段对应播放时间；文字正确不代表时码准确。 | [AM-06-07](curriculum/06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md) |
| title | `家庭实验室资料保留规则` | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| Token | 模型处理的离散单元，可能对应常见字符片段、标点、空格或字节层面的片段，不等同于一个汉字或一个英文词。 | [AM-01-02](curriculum/01-foundations/AM-01-02-tokens-probability.md) |
| Token ID | 词表中某 token 的整数索引。ID 是符号，不表示语义大小。 | [AM-01-02](curriculum/01-foundations/AM-01-02-tokens-probability.md) |
| Tokenizer（分词器） | 将输入文本编码成 token ID 序列、并把 ID 解码回文字的组件。不同模型可使用不同词表或编码。 | [AM-01-02](curriculum/01-foundations/AM-01-02-tokens-probability.md) |
| Tool annotations | 描述工具行为的可选元数据。客户端必须把注释视为不可信，除非来自可信 server；注释只是描述信息，本身不构成 server-side enforcement、权限校验或副作用防护。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| Tool（工具） | 带名称、说明和输入 schema，可被模型/客户端选择调用的操作。 | [AM-02-08](curriculum/02-tools-operations/AM-02-08-minimal-mcp-tool.md) |
| Tools | 可由模型建议调用、由 host/client 编排执行的动作，例如只读搜索或创建草稿。工具有输入 schema，副作用必须被识别，授权交互通常由 host 控制。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| Top-k | 返回排序靠前的 k 个候选。k 较小可能漏证据；k 较大可能引入噪声和上下文成本。 | [AM-04-05](curriculum/04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md) |
| Top-p / nucleus sampling | 一种基于累计概率截取候选集合的采样策略；不应和“输出格式约束”混为一谈。 | [AM-01-02](curriculum/01-foundations/AM-01-02-tokens-probability.md) |
| Trace（追踪） | 一个请求跨多个组件的路径，并用 span 表示各步骤及父子关系。 | [AM-05-06](curriculum/05-automation-workflows/AM-05-06-logs-notifications-observability.md) |
| Transport | 如何传送和分帧消息，不改变 MCP message semantics。指定 transport 有 `stdio` 与 `Streamable HTTP`。 | [AM-02-07](curriculum/02-tools-operations/AM-02-07-mcp-host-client-server.md) |
| Trigger（触发器） | 按时间、事件或登录等条件启动任务；触发时刻不等于任务完成时刻。 | [AM-05-05](curriculum/05-automation-workflows/AM-05-05-scheduling-runtime.md) |
| TTS（Text-to-Speech） | 文字转语音；模拟真实人物声音需授权和明确披露。 | [AM-06-07](curriculum/06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md) |
| Unknown outcome（结果未知） | 请求可能已生效、但调用方未收到确认。先按键/目标状态查询，再决定重试，不能盲目重复非幂等写入。 | [AM-05-04](curriculum/05-automation-workflows/AM-05-04-idempotency-retry-state.md) |
| valid_from, valid_to | `2026-06-01`, `null` | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| Validation | 以 schema 对实例做结构检查。验证通过只表示满足这些已写出的约束；没有写入 schema 的业务规则不会自动得到检查。 | [AM-02-04](curriculum/02-tools-operations/AM-02-04-json-schema-auth.md) |
| version | `2` | [AM-04-08](curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) |
| Version（版本） | 资源内容的明确修订标识；若来源没有版本号，应记录 `not-stated`，不能按访问日期自行推测版本。 | [AM-04-04](curriculum/04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) |
| Vision-language model（视觉语言模型，VLM） | 联合解释图像与文本，可抽取字段；结果需按原图/原文复核。 | [AM-06-06](curriculum/06-local-multimodal/AM-06-06-image-pdf-structured-processing.md) |
| VRAM（Video RAM，显存） | GPU 本地内存。Windows 任务管理器将专用 GPU 内存与共享 GPU 内存分开显示。共享 GPU 内存来自系统内存，不等于额外的板载显存。 | [AM-06-01](curriculum/06-local-multimodal/AM-06-01.md) |
| VRAM/offload（显存/卸载） | 推理中权重和中间张量占显卡显存；部分模式可将数据放到系统内存/磁盘，但性能和行为会变化。 | [AM-06-05](curriculum/06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md) |
| WakeToRun | 计划任务到点时尝试唤醒电脑的选项。受设备固件、电源状态和系统策略限制，不能保证每台机器都能唤醒。 | [AM-05-05](curriculum/05-automation-workflows/AM-05-05-scheduling-runtime.md) |
| Workflow JSON / API format | 可编辑画布和服务端执行格式可能不同，存下其中一种不保证另一种可直接运行。 | [AM-06-05](curriculum/06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md) |
| Workflow（工作流） | 节点及连接构成的可复用处理图。图文件本身不包含或保证模型、依赖和运行环境。 | [AM-06-05](curriculum/06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md) |
| Working directory（工作目录） | 脚本相对路径解析的起点。计划任务环境常不同于交互式终端，不能依赖当前目录或用户 profile。 | [AM-05-05](curriculum/05-automation-workflows/AM-05-05-scheduling-runtime.md) |

## 使用说明

- 查找英文缩写或中英同义词时，可用 GitHub 页面内查找；缩写通常与中文术语一起列在术语列中。
- 同一术语若在不同课程有不同适用边界，保留多门来源课程链接，不将局部解释泛化。
- 课程外部产品、模型、协议版本及价格按各课程核实日期复查；索引不延长来源时效。
