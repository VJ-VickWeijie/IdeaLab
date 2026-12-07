# M2 专业设计阶段验收清单

本清单用于决定是否完成 M2 并建议进入 M3；它不是教材内容验收，也不代表执行授权。

| ID | M2 验收条件 | 证据要求 |
|---|---|---|
| M2-01 | 课程 ID 为 64 个且完整覆盖 `AM-01-01`–`AM-08-08`，各模块恰有 8 课 | 课程目录清点；无缺号、重复 ID 或错模块 |
| M2-02 | 每课都给出标题、可观察目标、先修、学习产物/验收证据和能力映射 | `curriculum/COURSE_CATALOG.md` |
| M2-03 | 先修 ID 均存在，依赖图无环 | 清点/依赖检查记录；人工复核跨模块路径 |
| M2-04 | 模板覆盖原任务书十项标准，并分开公司理论阅读和回家实践 | `curriculum/LESSON_STANDARD.md` 的逐项对照表 |
| M2-05 | 课程练习映射能力摸底且保留“自述、非认证”性质 | `curriculum/CAPABILITY_TRACEABILITY.md` |
| M2-06 | 8 个模块项目各有交付物、通过标准、数据声明、安全边界和证据状态 | `projects/PROJECTS_AND_EVIDENCE.md` |
| M2-07 | SAP ABAP 静态检查、参考逻辑和 SAP 环境验证的证据边界无混淆 | 教材规范、项目规范及官方来源表 |
| M2-08 | Skills/CLI/API/MCP、自动化、安全、本地硬件、NAS、ComfyUI 等易变事实有版本复核策略 | `curriculum/TECHNICAL_SCOPE_AND_SOURCES.md`；每课正文后续逐项核查 |
| M2-09 | 仓库结构涵盖能力报告、2027 路线图、课程导航、进度、术语表、质量报告和交接 | `planning/REPOSITORY_LAYOUT_AND_RELEASES.md` |
| M2-10 | README/审批日志准确反映 PR #29 合并、M1 批准和 M2 状态 | 项目 README、`decisions/APPROVALS.md`、`progress.md`、M1 评审记录 |
| M2-11 | 所有文本均区分规划、静态审阅、实际运行和平台待验证；未运行项目没有通过声明 | 文本审阅；状态字段规范 |
| M2-12 | 独立质量审查员直接检查 M2 草案，并给出缺陷、修复和复核结论 | 与本阶段执行者分离的审查意见及复验记录 |

## M2 验收结果

**原 M2 验收建议：PASS。** 独立复验记录见 [M2 质量报告](../reviews/M2_REVIEW.md)。课程数量与依赖另经静态清点：64 个唯一 ID、每模块 8 课、缺失先修 0、依赖环 0。上述检查不代表课程正文或任何实验已经完成/运行。

**后续决定记录：** 用户确认 PR #30 已合并，并于 2026-12-07 明确批准 M2 验收并进入 M3。该批准只授权 M3 规划；见[审批日志](../decisions/APPROVALS.md)。

| ID 范围 | 结论 | 证据 |
|---|---|---|
| M2-01、M2-03 | PASS | [64 课目录](../curriculum/COURSE_CATALOG.md)；独立复核与静态清点见 [M2 质量报告](../reviews/M2_REVIEW.md) |
| M2-02、M2-04、M2-05 | PASS | [课程目录](../curriculum/COURSE_CATALOG.md)、[教材规范](../curriculum/LESSON_STANDARD.md)、[能力追踪](../curriculum/CAPABILITY_TRACEABILITY.md) |
| M2-06、M2-07 | PASS | [模块项目与证据标准](../projects/PROJECTS_AND_EVIDENCE.md)、[教材规范](../curriculum/LESSON_STANDARD.md) |
| M2-08 | PASS | [技术范围与来源核查策略](../curriculum/TECHNICAL_SCOPE_AND_SOURCES.md)；逐课来源核实仍属于 M4 内容工作 |
| M2-09 | PASS | [仓库布局与发布计划](REPOSITORY_LAYOUT_AND_RELEASES.md) |
| M2-10 | PASS | [项目入口](../README.md)、[审批日志](../decisions/APPROVALS.md)、[进度](../progress.md)、[M1 报告](../reviews/M1_REVIEW.md) |
| M2-11 | PASS | [教材规范](../curriculum/LESSON_STANDARD.md)、[项目证据标准](../projects/PROJECTS_AND_EVIDENCE.md)；无未运行实验通过声明 |
| M2-12 | PASS | [M2 独立质量复验报告](../reviews/M2_REVIEW.md) |

## M2 退出决定格式

M2 退出报告需列各项 pass/fail/hold、直接证据链接、修复记录和剩余未验证事实。建议进入 M3 不等于自动开始 M3；项目所有者需明确批准 M3。M2 未通过时在本阶段内修复并复查。

