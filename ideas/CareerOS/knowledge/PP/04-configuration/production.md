# PP-08｜生产计划配置查看

> **当前正文状态（2026-12-02）**：教学正文已补齐并完成作者自检。流程状态仍为 Draft，等待集中多角色独立审查；下文待核项指 S/4HANA 2021 具体配置、技术对象、API、权限或客户系统验证边界，不表示正文缺失。部分早期状态和依赖说明记录先前稿件/证据门禁；如与当前文件是否存在冲突，以本说明及当期 HANDOFF 为准。


- 文章 ID：PP-08
- 正文状态：生产计划配置学习地图、只读观察、案例和作者自检已完成。流程状态：Draft，等待集中独立审查。
- 目标版本：SAP S/4HANA 2021 On-Premise；仅在必要处提及 ECC 差异
- 当前可写范围：三个固定版来源支持的局部示例——MRP Scheduling Margin Key、2021 FPS01 的组件装配动作处理器设置、2021 Change Record 与 Process Order 的官方索引摘录；另将一项动态更新到 S/4HANA 2021 SPS10（v11.0）的 Operations Guide 报表前提单独标注。
- 状态原因：业务配置目的、依赖和只读学习方法已在正文解释并完成作者自检；目标版订单类型、排程/确认、MRP 参数、IMG 路径及客户系统查看权限仍待直接证据，故保持 Draft 等待统一独立审查。
- 系统验证：SAP 系统未连接；没有执行配置或实机测试。

## 1. 本篇要学什么

原定范围要求把配置项、系统行为、只读查看入口、适用前提和反例连起来。固定版资料和一份标明为 2021 SPS10 的动态指南，只能回答若干具体问题，不能把它们合并成一个“适用于所有工厂和订单类型”的 PP 配置流程。

阅读本页时要区分：

- **配置（Customizing）**：下文仅在 SAP 2021 来源直接给出具体配置路径时记录。
- **主数据字段**：某个物料/工厂相关字段的规则，不代表所有物料或工厂都用相同值。
- **功能专属前提**：为某个 SAP 功能/动作处理器设置的路径，不自动成为一般生产订单设置建议。
- **访问与授权**：SAP 文档给出的配置路径不代表当前用户拥有访问权，也不证明该路径适合只读查看。

上述区分用于阅读来源，不能替代客户系统里的授权和配置核查。

## 2. 2021 目标版资料的局部示例（按来源版本区分）

### 2.1 Scheduling Margin Key：一个有明确版本差异的 MRP 字段

SAP《Simplification List for SAP S/4HANA 2021》说明，S/4HANA 中物料主数据字段 Scheduling Margin Key（MARC-FHORI）默认并非必填；若字段选择设置（文档标为事务码 OMSR）将其定义为必填，才成为必填。文档还说明，未指定该 key 时，生产前/后的 float 和 opening period 为零；其所述结果是计划订单的转换应每日进行。来源把该字段与 ECC 旧规则作了对比：ECC 在特定 MRP type 条件下要求填写，且该要求独立于 OMSR 定制设置。

这只是对目标版文档中特定字段规则的说明。它不证明某个客户的字段选择、MRP type、计划频率或实际订单转换结果；也不是建议在生产环境中修改字段或 OMSR。

### 2.2 组件装配动作处理器：SAP S/4HANA 2021 FPS01 的功能专属设置

《What's New in SAP S/4HANA 2021 FPS01》描述一个特定动作处理器 `CHECK_BEING_ASSEMBLD_BATCH_SN_WITH_ISSUED`，用于组件装配时校验组件数量、序列号和批次与同一订单组件已过账货物发出的数据。该 FPS01 功能的来源列出两处 Customizing 路径：

1. Production → Manufacturing for Production Engineering and Operations → Production Operations → Define Additional Parameters for Processing Shop Floor Orders；选择所需 plant 和 order type，并选择 No GI at Component Assembly。
2. Production → Shop Floor Control → Master Data → Order → Define Order-Type-Dependent Parameters for Production Orders；选择所需 plant 和 order type，在 Implementation 页签中选择 Documentation of Goods Movements 下的 Planned Goods Issue。

来源将这些选项作为“使用该动作处理器”的前提。不能据此推导所有生产订单都应启用这些选项，也不能把它写成一般的组件发料、确认或排程规则。它是 2021 FPS01 功能材料；部署和功能前提仍须在目标环境核对。

### 2.3 Change Record 与流程订单：仅限特定 2021 功能

SAP 官方检索索引中《Integration with SAP S/4HANA Change Record》页面锁定 SAP S/4HANA 2021（Oct 2021，2021.000），范围列出 BJ8 和 1NF，并将“Required Approval”设置与相应 Change Record/Process Order 功能关联。该 Help HTML 本次直接打开为 0 行，故此处只按官方索引摘录记录，不能声称已逐段复读完整页面。索引所列路径为 Production Planning for Process Industries → Process Order → Master Data → Order → Define Order-Type-Dependent Parameters for Process Orders；设置位于流程订单类型的 Recipe 区域。

这只记录该 Change Record/Process Order 功能页面索引所列的设置前提。它不说明一般离散生产订单的批准配置，也不能单靠该索引摘要确定审批人的权限、审批发生时点、状态变化或客户系统的自动处理行为。

### 2.4 动态更新到 SAP S/4HANA 2021 SPS10 的 Operations Guide：MRP Records 报表前提

SAP Help Portal 当前提供的《Operations Guide for SAP S/4HANA 2021》PDF 为动态更新文档 v11.0（2026-07-22），文档历史将 v11.0 对应到 SAP S/4HANA 2021 SPS10；指南也说明门户提供其最新版本。该版关于 `PPH_SETUP_MRPRECORDS` 的页面说明：要为工厂建立/处理该报表使用的 MRP records，工厂中的物料必须与 MRP 相关、维护物料主数据中的 MRP views，并设置合适的 MRP type。此处只引用动态 SPS10 指南中的报表前提；它不是冻结的 S/4HANA 2021 初版证据，不构成 MRP type 的完整定义或一般配置规则，也没有给出本篇所需的用户只读访问路径。

## 3. 证据范围核对矩阵

| 范围 | 当前引用来源实际支持的内容（版本见左列） | 不能据此推出 |
| --- | --- | --- |
| MARC-FHORI | S/4HANA 2021 中默认非必填；字段选择可使其必填；未指定时来源所述的 float/opening period 为零 | 客户字段选择、任意物料/工厂的值、客户计划频率或转换作业是否每日运行 |
| 2021 FPS01 组件装配动作处理器 | 使用指定动作处理器的两处配置路径、按 plant/order type 选行及指定选项 | 所有订单类型的通用设置；当前系统是否启用该功能；更改配置后的客户系统行为 |
| 2021 Change Record 与 Process Order | 指定 Change Record 功能的 Required Approval 配置位置与 Recipe 区域前提 | 通用流程订单审批模型、离散订单批准、审批人/角色、所有状态或自动化结果 |
| MRP Records 报表（动态 Operations Guide v11.0／2021 SPS10） | 该版指南列出的报表先决条件：相关物料、维护 MRP views、合适的 MRP type | S/4HANA 2021 初版的同一规则、MRP 全部字段、MRP 净需求计算、工厂组织结构或执行权限 |
| 只读查看与授权 | 本轮来源未建立目标系统里的受权只读事务/应用入口 | 不能把 Customizing 路径、事务码名称或文档可读性当成用户已获授权 |

## 4. 目标版本配置路径与字段仍待核实

以下内容没有取得足以支撑通用教学的 S/4HANA 2021 On-Premise 固定版直接证据，保持待核：

- 生产订单类型的通常配置项及其对订单创建、计划、释放、确认和结算的完整影响。
- 生产排程参数、确认参数、工厂日历/工作中心等主数据或配置如何共同决定日期与数量。
- 常见 MRP 参数的定义、相互作用、默认值、反例和版本条件。
- 工厂（plant）在生产组织和计划中的一般配置职责及其与公司代码、存储地点、MRP area 的组织关系。
- 上述设置在目标 SAP 系统中的只读查看入口，以及用户角色、授权对象、字段级限制。
- 对客户配置是否实际生效、功能是否启用、作业是否运行的确认。

PP-01、PP-04、PP-05、PP-06 正文均已存在并完成作者自检，等待集中独立审查；可以帮助理解业务依赖，但未审查内容不作为 S/4HANA 2021 配置路径、字段或系统行为的证据。

本轮还按官方 SAP 域名检索了 `version=2021.000` 的 production order type、production scheduling profile、confirmation parameters 与 MRP group/configuration 相关页面。没有找到可直接复读、能串联一般配置项、行为和适用条件的固定版 2021 On-Premise 页面。命中项中有当前 2025/2026 文档、旧 SAP ERP 文档、未锁定版本页面或单一功能索引摘录；均未被用作通用 2021 规则。SAP `FSD_OP2021_latest.pdf` 的搜索索引与 PDF 版本记录还出现 v9.0/SPS08 与此前直接读取的 v11.0/SPS10 差异，进一步说明该 `latest` URL 会变化；本篇不以它填补固定版配置缺口。

## 5. M3 来源台账的页码/主题错配

M3 的 PP-08 来源行将 SAP《Simplification List for SAP S/4HANA 2021》PDF 第 623 页描述为“MRP 相关生产版本迁移”。本轮直接检查 PDF 目录后，第 623 页列为“S4TWL - Browser-based Process Instruction-Sheets/Electronic Work Instructions”；该页码本身不能支持该描述。相邻的第 617 页为“S4TWL - Simplified Sourcing”，也不支持一般 PP 配置规则。故本篇不将上述旧行用作证据。

本轮已在共享来源台账与来源贴合度记录中更正 PDF 第 623 页的主题描述，并保留 M3 原有“未核验 / 暂缓核心”准入结论；没有修改 M3 控制矩阵或放宽门槛。PP-08 的产品事实按下列来源分别标注固定版直接资料、官方索引摘录或动态 SPS10 指南，不将它们混为一类。配置学习地图已给出概念覆盖；具体 IMG 路径、字段和目标客户配置仍待核实。

## 6. 离线学习方式

可选练习：把第 2 节四个示例分别标为“物料主数据字段”“功能专属 Customizing 前提”或“报表先决条件”，再用第 3 节核对矩阵写出每个例子不能推出的结论。无需连接 SAP，也不修改生产配置。

不要把本文中的路径复制到客户系统执行。当前页没有提供授权核验步骤，也没有做过真实系统访问。

## 7. 来源

1. SAP, [Simplification List for SAP S/4HANA 2021 — Initial Shipment, FPS01 & FPS02](https://help.sap.com/doc/f2591a6901344c97a5e2029cc8f3703e/2021/en-US/SIMPL_OP2021.pdf#page=152), Document Version 1.25, PDF page 152, “Scheduling Margin Key”. 2021 固定版来源；用途限于字段的目标版规则和 ECC 对比。PDF 目录中 PDF page 623 为 Browser-based Process Instruction-Sheets/Electronic Work Instructions。
2. SAP, [What's New in SAP S/4HANA 2021 FPS01](https://help.sap.com/doc/b870b6ebcd2e4b5890f16f4b06827064/2021.001/en-US/WN_OP2021_FPS01_EN.pdf), “Manage Action Settings”, PDF page 146（功能介绍）及 PDF page 147（Effects on Customizing），Valid as Of SAP S/4HANA 2021 FPS01。只用于该动作处理器的专属前提。
3. SAP Help Portal, [Integration with SAP S/4HANA Change Record](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e296651f454c4284ade361292c633d69/50eafcd7add0463a86ae7616718c5eba.html?version=2021.000), SAP S/4HANA 2021 (Oct 2021), version 2021.000；官方搜索索引摘录列出 BJ8/1NF 与该功能的 Required Approval 配置前提；canonical HTML 本轮直开 0 行，未声称通读全文。
4. SAP, [Operations Guide for SAP S/4HANA 2021](https://help.sap.com/doc/6c3b63ec437f421cbfd92d10131cd685/2021/en-US/OPS_OP2021.pdf), “Report for Processing MRP Records”, PDF p.23；所读 PDF 为动态 v11.0（2026-07-22），文档历史对应 S/4HANA 2021 SPS10，入口提供最新指南。只用于该动态版本的报表前提，不作为冻结初版资料。
5. CareerOS M3 的[逐篇准入分流](../../../plans/m3-item-readiness-triage-v0.3.md)、[逐篇范围、版本线索与依赖](../../../plans/detail-logistics-v0.3.md)、[PP-08 来源台账](../../../plans/evidence-logistics-m3.md)和[SD/PP 来源贴合度记录](../../../plans/sd-pp-source-fit-m3.md)作为范围与待核记录，不替代 SAP 产品证据。

## 配置如何改变生产业务

生产配置把企业制造策略落实为系统默认行为和控制条件。计划员维护需求计划规则与提前期，生产工程团队管理产品结构/工艺有效性，生产控制团队定义订单执行和确认方式，成本团队维护成本对象与结算规则。配置变化可能改变计划建议、工序日期、发料/收货、订单成本和库存；不能只看参数值而不理解业务影响。

本文已列有限版本证据的配置主题，可把它们放入“问题—配置概念—业务后果”框架：
- 计划边际/排程参数：可能影响计划日期缓冲，但精确用途和单位需以固定版定义核对。
- 组件装配动作处理：仅适用于其版本资料说明的专项场景，不能推广为所有组件行为。
- 工厂、计划范围、订单类型、生产版本、确认/结算参数：是检查主题，不是本篇已证实的完整 IMG 路径或规则。

**只读观察路径：** 先查 SAP Help 对应版本与变更记录，整理配置名称、业务目的、依赖和影响对象；在系统中由授权顾问通过显示模式核对，不点击保存/运输。IMG 路径、事务码、表名与字段若无直接目标版依据，标“待核实”而不猜测。

### 案例与练习

某工厂计划订单日期总比交期晚。分析顺序应先验证需求日期/供给，再查物料计划参数、工作日历、提前期和资源能力，最后确认是否存在订单或工艺约束。不可直接把“排程边际键”改短，因为这可能压缩计划缓冲并造成无法实现的承诺。

1. 配置改动前要记录什么？答：业务问题、当前基线、影响范围、依赖、测试结果、审批和回退方案。
2. 计划日期偏晚一定是配置问题吗？答：不一定，需求、主数据、库存、日历、容量、运行时点或错误数据均可能造成。
3. 为什么生产配置不应在生产环境试改？答：会影响全体工厂的计划/执行，且可能触发运输和业务数据后果。
4. 只读开发者能做什么？答：核对公开文档和授权显示数据、记录问题与证据，交配置所有者决定变更。

**ABAP 关联：** 若程序读取计划结果，需记录运行时点、范围、对象状态和配置前提；不能硬编码某工厂配置值，也不能把配置表查询结果替代业务 API 语义。

## 作者完整性自检补充
已补配置的业务职责、变化后果、只读核查流程、案例、练习答案和 ABAP 依赖；具体路径与字段仍保持证据边界。正文完整并自检，待统一独立审查，未获 Owner Accepted。


## 生产计划配置的学习地图与只读核查

生产计划不是一个开关，而是一组相互依赖的主数据、计划参数与订单执行控制。先从业务问题分类，避免只盯一个 IMG 节点：

| 配置/主数据主题 | 业务解决的问题 | 学习时应观察的证据 | 影响与常见风险 |
|---|---|---|---|
| MRP 类型、批量程序、重订货点/计划方式 | 物料何时纳入计划、以何种策略补货 | 物料工厂视图、MRP 控制参数、MD04 供需结果 | 错误策略造成过量、短缺或不计划 |
| MRP Controller、计划范围/工厂参数 | 哪个计划责任人/组织运行与分析 | 物料主数据、工厂参数、计划运行变式 | 责任错配、批量运行漏物料 |
| Procurement Type、特殊采购 | 供给由自制、外购还是特殊流程产生 | 物料工厂视图、采购/生产建议来源 | 采购与生产建议方向错误 |
| BOM、Routing、Production Version | 用哪些组件、工序和有效生产方法 | 生效日期、工厂、用途、生产版本关联 | BOM/Routing 不匹配、过期或选错版本 |
| Production Order Type、计划/调度参数 | 计划建议转换为哪类执行订单、默认怎样调度 | 订单类型配置、生产版本、排程结果 | 状态、编号、确认/结算规则不合业务 |
| Scheduling、Capacity、Confirmation | 何时执行、工作中心负荷及工时如何回报 | 工作中心能力、公式/排程参数、确认资料 | 产能不可行、工时/成本失真 |

只读权限下，学习者可以检查已授权的物料工厂视图、BOM/Routing/Work Center 显示、MD04、计划订单和生产订单显示；由配置顾问提供当前有效配置截图/导出和变更记录。配置路径必须根据 S/4HANA 2021 FPS 与项目定制的 IMG 确认，本文不猜测具体路径或字段名。比较“参数定义—主数据取值—计划结果—订单执行”四层证据，才能解释问题来源。

**案例：**某物料经 MRP 未生成采购建议。按顺序确认物料是否在计划范围、MRP 类型/采购类型是否合理、工厂与 MRP Controller 是否正确、是否已有供给覆盖需求、计划运行是否成功，再检查例外消息和有效期。只有在这些证据齐备后，才决定是主数据、配置、供需数据还是运行问题；不能先改订单类型。

**练习与答案：** ①为什么同一物料在两个工厂计划结果不同？答：工厂级主数据、库存/需求、采购类型、计划参数与来源可能不同，应逐层比较。②读者无 IMG 修改权限如何学习？答：通过显示主数据/结果、已批准配置文档和配置顾问解释，记录差异但不修改生产配置。③MD04 显示有建议是否代表真实产能已排定？答：不一定，计划建议与能力评估、生产订单调度和实际确认是不同阶段。
