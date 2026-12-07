# AI Mastery V1.0｜M3 实施规划验收

本验收决定 M3 规划是否完整，并建议是否授权进入 M4。M3 的 PASS 本身不允许开始课程正文、运行实验或项目实施。

| ID | 验收标准 | 证据 | 状态 |
|---|---|---|---|
| M3-01 | 64 篇课程均映射为唯一写作工作项，8 个模块各 8 篇 | [M3 工作拆分](M3_TASK_BREAKDOWN.md)、[M2 课程目录](../curriculum/COURSE_CATALOG.md) | PASS |
| M3-02 | 课程级依赖、共享依赖与模块 PR 依赖有区别，循环依赖有明确处理策略；依赖图在 M3 冻结 | [课程依赖图](COURSE_DEPENDENCY_GRAPH.md)、[M3 实施规划](M3_EXECUTION_PLAN.md) 第 4 节 | PASS |
| M3-03 | 8 个模块项目和 SAP 共用合成资产均有工作项、依赖和逐项验收 | [M3 工作拆分](M3_TASK_BREAKDOWN.md)、[项目证据规范](../projects/PROJECTS_AND_EVIDENCE.md) | PASS |
| M3-04 | 动态技术/来源、账户和设备核实任务已拆分；官方证据/版本规则明确 | [M3 实施规划](M3_EXECUTION_PLAN.md) 第 7 节、[技术矩阵](../curriculum/TECHNICAL_SCOPE_AND_SOURCES.md) | PASS |
| M3-05 | 团队职责、执行/审查独立性、模型/工具/环境、预算限制已规划 | [M3 实施规划](M3_EXECUTION_PLAN.md) 第 3、8 节、[M3 工作拆分](M3_TASK_BREAKDOWN.md) | PASS |
| M3-06 | 模块 PR 批次与课程/项目质量门明确，不要求逐课审批、不自动合并重要 PR | [M3 实施规划](M3_EXECUTION_PLAN.md) 第 4、5、10 节 | PASS |
| M3-07 | Windows/GPU/NAS/ComfyUI/SAP 的隐私、权限和实验状态边界明确 | [M3 实施规划](M3_EXECUTION_PLAN.md) 第 6–9 节 | PASS |
| M3-08 | IdeaLab V2.0 Direct 路由已核实；目录不迁移，历史授权/工作流锁定版保留 | [M3 实施规划](M3_EXECUTION_PLAN.md) 第 2 节、[项目审批记录](../decisions/APPROVALS.md) | PASS |
| M3-09 | 独立审查员直接复核 M3 计划，记录缺陷、修复和复验 | [M3 独立审查报告](../reviews/M3_REVIEW.md) | PASS |
| M3-10 | 工作状态、批准范围、M4 门禁和跨窗口下一步准确记录 | [项目入口](../README.md)、[进度](../progress.md)、[交接](../handoff.md) | PASS |

## M3 退出建议

**独立复验结论：PASS。** 详情见 [M3 独立质量复验](../reviews/M3_REVIEW.md)。工作拆分覆盖 64 个唯一课程任务、8 个模块项目和 SAP 共用资产；独立审查员逐项核对 64 课依赖边与 M2 目录一致，拓扑检查覆盖 64 课且无环。以上为规划质量结论，不表示课程正文或实验已执行。

**建议：** 可提交所有者决定是否接受 M3 计划并授权进入 M4；在明确批准前不开始批量教材或项目实施。

## M3 退出决定格式

结束复核后，将每项状态更新为 PASS/FAIL/HOLD，附独立审查结论、修复和剩余未知项。所有者明确批准 M3 计划并进入 M4 后，才可开展全量教材/项目正文；M4 批次可在批准范围内自主推进，不逐篇请示。PR 合并仍遵守明确授权要求。

