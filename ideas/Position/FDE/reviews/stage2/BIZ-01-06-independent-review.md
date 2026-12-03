# BIZ-01～06｜第二组集中独立审查记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 仓库：VJ-VickWeijie/IdeaLab
- 原文审查提交：6626708227b2a73bebea7604656e0884296d2664
- 审查范围：Knowledge-Index 顺序 7–12，BIZ-01～BIZ-06
- 审查方式：三名独立 Codex 子代理，分别为学习者/编辑、资深 FDE/交付、AI/软件/安全。各审查者逐篇直接读取此提交下的原文，不先看其他审查者意见，未修改仓库、索引或报告。主代理只负责问题归并，不计入独立审查。
- 变化性资料核验：BIZ-02/03 引用的 OMG BPMN 2.0.2 与当前正式版本目录相符；BIZ-05 的 OMG DMN 当前正式版为 1.5（2024）；BIZ-06 Great Expectations 官方文档当前标示 1.25.0。BIZ-01～06 所引用 NIST AI RMF 页面截至审查日说明 AI RMF 1.0 正在修订。文章不是版本特定操作手册；版本注释作为追溯建议记录。没有在实际 SAP、客户系统或生产环境运行任何流程。

## 逐篇审查结果

### BIZ-01｜业务访谈（Discovery Interview）

- 路径：ideas/Position/FDE/knowledge/BIZ/BIZ-01.md
- 原文提交 SHA：6626708227b2a73bebea7604656e0884296d2664
- 原文 blob SHA：8b22d50f65bf66fbbbec97a8157560ee482ba990
- 独立结论：三位审查者认为访谈对象、证据区分、权限边界和合成案例总体清楚；无 Blocker/Major。
- 学习者/编辑发现：
  - **Minor｜练习未覆盖验收产物**。位置：“访谈产物与质量检查”“练习与参考答案”。验收要求可追溯事实、未决规则、权限限制、非 AI 备选、获准数据状态、访谈计划/纪要；唯一练习只要求十个问题与问题陈述。完成练习不能证明主要交付物会写。建议增加纪要/产物模板任务，并要求记录来源、时间、置信边界、审批状态与非 AI 方案。来源核验：不需要。
- 资深 FDE/交付与 AI/软件/安全审查者认为方法和权限边界无实质缺陷。
- **Suggestion｜NIST AI RMF 版本**：建议标明 AI RMF 1.0（2023）及审查日官方页面所述修订状态。[NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
- 处理决定：在原练习后增加简短访谈纪要/产物任务及参考答案，补齐资料来源和授权状态。

### BIZ-02｜As-Is 与 To-Be

- 路径：ideas/Position/FDE/knowledge/BIZ/BIZ-02.md
- 原文提交 SHA：6626708227b2a73bebea7604656e0884296d2664
- 原文 blob SHA：db660f2f5b52e0f441ac3aa30c6e99e07e2a4617
- 独立结论：业务现状证据、方案比较、异常降级和指标定义总体完整；无 Blocker/Major。
- 学习者/编辑发现：
  - **Minor｜练习没有要求复算指标或设计异常降级**。位置：“指标与验证设计”“练习与参考答案”。验收要求指标可复算、至少一条异常/人工降级路径和规则审批人；练习只比较三个 Gap 和非 AI 方案。建议增加一组起止时间/分母数据及权限拒绝或数据缺失场景，要求计算并给出人工路径。来源核验：不需要。
- 资深 FDE/交付与 AI/软件/安全审查者认为 As-Is/To-Be 闭环、数据样本限制及指标范围说明可用。
- **Suggestion｜标准版本**：标明 NIST AI RMF 1.0（2023）及当前修订状态；BPMN 引用标注 2.0.2。[OMG BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/)
- 处理决定：扩展练习，提供可复算数据并要求异常/人工降级设计；明确规则责任人。

### BIZ-03｜业务流程建模

- 路径：ideas/Position/FDE/knowledge/BIZ/BIZ-03.md
- 原文提交 SHA：6626708227b2a73bebea7604656e0884296d2664
- 原文 blob SHA：4bb012237219982b641d4e220862463745524099
- 独立结论：BPMN 顺序流/消息流、网关、异常和 AI 权限控制原则准确；审查者确认 OMG 当前正式列表仍列 BPMN 2.0.2。无 Blocker。
- 学习者/编辑发现：
  - **Major｜流程建模练习及答案未提供可检查的图**。位置：“学习目标与范围”“练习与参考答案”“验收标准”。核心验收要求流程图涵盖开始/结束、参与者、正常/异常路径、分支条件/默认处理，并用至少四个场景走图；练习虽要求建模退货异常，答案只有步骤文字，没有泳道、网关、图或场景预期。影响是学习者无法产出/自检核心流程建模能力。建议答案加入完整 Mermaid 示例图与四个走查场景及预期路径。
  - **Minor｜案例返工节点无后续路径**。位置：“合成案例：质量异常调查”流程图。措施获批？与复验通过？的否路径都指向“退回修改”，该节点没有出边。建议添加责任人修改后重新复核的路径，或标明流程外交接及终止状态。
- AI/软件/安全审查者未发现 BPMN 语义或 AI 流程风险错误；学习者审查问题属教学产出覆盖。资深交付审查者提出流程闭环 Minor，已单独保留。
- **Suggestion｜NIST AI RMF 版本**：标明 AI RMF 1.0（2023）及官方页面的修订状态。[NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
- 处理决定：补上可以复验的图、正常/异常分支及四场景走查；修复返工路径闭环。

### BIZ-04｜场景识别与筛选

- 路径：ideas/Position/FDE/knowledge/BIZ/BIZ-04.md
- 原文提交 SHA：6626708227b2a73bebea7604656e0884296d2664
- 原文 blob SHA：6ba9f53476bcf36da7c2986386a381cf89a0a96b
- 独立结论：硬门槛先于相对评分，且明确分数不是行业标准或风险批准机制；无 Blocker。
- 发现 1：
  - **严重度存在分歧：Minor（资深交付与 AI/软件/安全审查者）/ Major（学习者/编辑）｜示例分数与公式不符**。位置：“两阶段筛选法”。公式：S=0.3V+0.2D+0.2F+0.15A+0.1(6-R)+0.05(6-C)。按原表分项计算，三个场景应为 4.2、3.8、2.9，原表为 4.0、3.7、2.7。影响：所有示例值不可按公式复算；不过正确值仍保持同一排序，且公式已标明是教学示例，因此协调者判断最终影响为 **Minor**。保留学习者提出 Major 的原始判断。建议更正三个值并说明小数精度/舍入。
- 学习者/编辑另发现：
  - **Minor｜练习未要求完整执行两阶段筛选**。现有题没有要求三项场景逐项过硬门槛、填分项评分、明确权重、比较非 AI、填写试点指标/停止条件/人工兜底。建议新增完整筛选练习和试点卡。来源核验：不需要。
- 三名审查者均确认表格分数错误，按分项重算不依赖外部来源。
- **Suggestion｜NIST AI RMF 版本**：补充 AI RMF 1.0（2023）和审查日修订状态。[NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
- 处理决定：重算并修正三个分数；扩展练习覆盖硬门槛、权重、非 AI 方案、试点指标、停止与人工兜底。

### BIZ-05｜业务规则与例外

- 路径：ideas/Position/FDE/knowledge/BIZ/BIZ-05.md
- 原文提交 SHA：6626708227b2a73bebea7604656e0884296d2664
- 原文 blob SHA：f1bc1c2f25b78f55e8ae3c2ad09c6c99b508b9cd
- 独立结论：规则规格、版本、生效时间、审批、边界与例外、确定性计算/LLM 解释分层清楚；无 Blocker/Major/Minor。
- **Suggestion｜DMN 版次**：文章只链接 OMG DMN 入口。当前 OMG 正式版为 DMN 1.5（2024）；如读者要交换决策模型/使用相符工具，建议在实施前明确版本并核对工具支持。[OMG DMN 1.5](https://www.omg.org/spec/DMN/1.5/)
- **Suggestion｜NIST AI RMF 版本**：标明 1.0（2023）与官方页面当前修订状态。[NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
- 处理决定：把 DMN 1.5 和 NIST 版本/状态补充至参考资料，并保留针对实际工具核对的适用边界。

### BIZ-06｜数据可用性评估

- 路径：ideas/Position/FDE/knowledge/BIZ/BIZ-06.md
- 原文提交 SHA：6626708227b2a73bebea7604656e0884296d2664
- 原文 blob SHA：e1b8a4b8b3b1e168e28fe0c2675964cb88189207
- 独立结论：数据谱系、授权、缺失/陈旧/重复与人工降级整体完整；合成样例中的 110/120=91.7% 算术正确；无 Blocker/Major。
- 学习者/编辑与 AI/软件/安全审查者一致发现：
  - **Minor｜完整率公式混合完整性与有效性**。位置：“质量维度和测量”。原文以“满足有效性规则的非空记录数 / 应有记录数”作为完整率；同节又将完整性、有效性列为不同维度。该公式同时过滤缺失与无效值，不能区分两个问题。英国政府 Data Quality Framework 将 completeness 与 validity 分开描述。建议分别定义“非空覆盖率=非空应有值/应有值”和“有效率=通过规则的非空值/非空值”，并注明范围。[GOV.UK Data Quality Framework](https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework)
  - **Minor｜练习未覆盖主要验收工件**。现有练习要求对 120 条订单分析交期有效率、重复候选及更新时间未知；验收标准还要求数据目录/谱系、获批用途/责任人、缺失与零值区分、权限/故障覆盖、降级和阻塞状态。建议增加数据契约/问题清单，写明来源、用途、责任人与阻塞/降级方案。来源核验：不需要。
- 资深 FDE/交付审查者同意完整性口径问题；建议未来如增加可执行示例，应注明 Great Expectations 版本。官方文档在审查时显示 1.25.0。[Great Expectations docs](https://docs.greatexpectations.io/docs/home/)
- **Suggestion｜NIST 来源版次**：标明 AI RMF 1.0（2023）及当前修订状态，并注明 Privacy Framework 1.0；工具入口目前未绑定特定 GX 版本，不存在被本文宣称的具体工具能力。
- 处理决定：拆分完整性/有效性口径；扩展练习输出数据目录、质量问题责任和权限/故障降级；补充来源版次提示。

## 汇总与修订前状态

- Blocker：0。
- Major：1 项明确教学重大遗漏（BIZ-03 可交付流程图/走查练习）；BIZ-04 算术错误严重度存在 Major/Minor 分歧，协调者暂定 Minor，理由是修正后排名不变且示例明确为教学公式。
- Minor：7项主题（含 BIZ-04 的评分错误；该项的原始严重度意见保留）。
- Suggestion：6项主题，主要为标准版次与未来工具示例版本。
- 复验尚未开始。本报告先行提交，随后才开始修订；所有文章状态仍为 Draft，Owner Accepted 未改变。
- 未运行代码、BPMN 软件或 SAP 流程；未接触真实客户、生产系统或数据。
