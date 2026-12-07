# AI Mastery V1.0｜AI 深度应用与能力进阶

## 项目状态

- **当前阶段：** M4 教材建设进行中；模块 01–06 的 48 课与 SAP 合成素材已合并。模块 07 的 8 课和 AM-P07 已在分支完成独立静态审查 PASS，等待 [PR #40](https://github.com/VJ-VickWeijie/IdeaLab/pull/40) 所有者审阅；未合并、未验收。可核验独立内容审查通过数为 56/64，已合并进入 main 为 48/64。此前 main 中的 56/64 记录缺少 M07 审查文件，现以分支审查报告补齐证据。实操状态仍按日志为 not-run / needs-platform-validation。
- **M2 验收：** [PR #30](https://github.com/VJ-VickWeijie/IdeaLab/pull/30) 已合并；独立复验 PASS，用户于 2026-12-07 批准 M2 验收并进入 M3。
- **M3 规划入口：** [实施规划](planning/M3_EXECUTION_PLAN.md)、[任务拆分](planning/M3_TASK_BREAKDOWN.md)、[验收清单](planning/M3_ACCEPTANCE.md)。
- **M3 所有者验收：** [PR #32](https://github.com/VJ-VickWeijie/IdeaLab/pull/32) 已合并，独立复验 PASS；用户已批准 M3 验收并进入 M4。
- **M4 已合并批次：** 模块 01/03（[PR #33](https://github.com/VJ-VickWeijie/IdeaLab/pull/33)、[PR #34](https://github.com/VJ-VickWeijie/IdeaLab/pull/34)）、SAP 素材（[PR #35](https://github.com/VJ-VickWeijie/IdeaLab/pull/35)）、模块 02/04/05/06（[PR #36](https://github.com/VJ-VickWeijie/IdeaLab/pull/36)、[PR #37](https://github.com/VJ-VickWeijie/IdeaLab/pull/37)、[PR #38](https://github.com/VJ-VickWeijie/IdeaLab/pull/38)、[PR #39](https://github.com/VJ-VickWeijie/IdeaLab/pull/39)）。
- **M0 基线：** [PR #29](https://github.com/VJ-VickWeijie/IdeaLab/pull/29) 于 2026-12-07 合并，merge commit `bd1ff353eb434d91fe8f3216b11954828470d89e`。
- **M1：** 四个真实独立角色已完成评审；项目所有者于 2026-12-07 明确批准 M1 结论并授权进入 M2。见[评审记录](reviews/M1_REVIEW.md)和[审批日志](decisions/APPROVALS.md)。
- **范围：** 8 个模块，每模块 8 课，共 64 课；以用户完整任务书为准。PR #29 的 64 课候选方案是历史规划输入，之后续版本固定范围。
- **学习时间：** 2026 年 12 月仅建设教材；2027 年正式开始个人学习。未设未经确认的每周/每月节奏。
- **数据边界：** SAP 案例只用人工合成数据和教学代码；不使用或上传真实企业数据/源码。不购买服务、不部署生产系统。

## 阅读入口

- [模块 01｜AI 基础与运作原理](curriculum/01-foundations/README.md)
- [模块 02｜工具与操作](curriculum/02-tools-operations/README.md)（[验收](planning/M4_M02_ACCEPTANCE.md)、[审查](reviews/M4-M02_REVIEW.md)）
- [模块 03｜任务与代理协作](curriculum/03-tasks-agents/README.md)
- [模块 04｜知识与数据管理](curriculum/04-knowledge-data-management/README.md)（[验收](planning/M4_M04_ACCEPTANCE.md)、[审查](reviews/M4-M04_REVIEW.md)）
- [模块 05｜自动化与工作流](curriculum/05-automation-workflows/README.md)（[验收](planning/M4_M05_ACCEPTANCE.md)、[审查](reviews/M4-M05_REVIEW.md)）
- [模块 06｜本地 AI 与多模态](curriculum/06-local-multimodal/README.md)（[验收](planning/M4_M06_ACCEPTANCE.md)、[审查](reviews/M4-M06_REVIEW.md)）
- [模块 07｜AI 安全与资源管理](curriculum/07-security-resource-management/README.md)（本批次草稿与独立复验记录，等待所有者审阅）
- [课程总目录、前置关系与验收证据](curriculum/COURSE_CATALOG.md)
- [逐课教材规范](curriculum/LESSON_STANDARD.md)
- [能力摸底追踪矩阵](curriculum/CAPABILITY_TRACEABILITY.md)
- [技术范围与官方来源核查规则](curriculum/TECHNICAL_SCOPE_AND_SOURCES.md)
- [模块项目与证据状态规范](projects/PROJECTS_AND_EVIDENCE.md)
- [目标仓库结构、2027 路线和提交策略](planning/REPOSITORY_LAYOUT_AND_RELEASES.md)
- [M2 阶段验收清单与结果](planning/M2_ACCEPTANCE.md)
- [M2 独立质量复验报告](reviews/M2_REVIEW.md)
- [M3 实施规划](planning/M3_EXECUTION_PLAN.md)
- [M3 工作拆分](planning/M3_TASK_BREAKDOWN.md)
- [64 课依赖图](planning/COURSE_DEPENDENCY_GRAPH.md)
- [M3 验收清单](planning/M3_ACCEPTANCE.md)
- [M3 独立质量复验](reviews/M3_REVIEW.md)
- [M4 模块 01 批次验收记录](planning/M4_M01_ACCEPTANCE.md)
- [M4 模块 01 独立审查](reviews/M4-M01_REVIEW.md)
- [跨窗口交接](handoff.md)
- [原始 PR #29 候选规划](2027-CURRICULUM-V0.1.md)

目录和课程文件的存在状态以 GitHub 中的实际文件为准。M4 正按模块编写完整教材并安排批次级独立审查；M5 仍将对全部模块开展独立审查、修复和复验。未执行的实验不得标记为通过。

## 协作与交接

采用 AI-Workflow V1.1，固定 SHA：`939ec44036d89cd91622ab96b938be9f02479026`。主要阶段转换按项目所有者批准记录执行；每课不单独等待用户审批，授权范围内由团队按模块推进。跨窗口接手时先重读 IdeaLab 根 `README.md`、`AGENTS.md`、本文件和锁定版工作流，再核对[进度](progress.md)、[审批](decisions/APPROVALS.md)及开放 PR。
