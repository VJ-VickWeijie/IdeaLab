# AI Mastery V1.0｜教材仓库结构与提交策略

本文件为 M2 的仓库导航和交付结构基线。目录服务于 2027 学习；2026 年 12 月只建设教材，不开始个人正式学习。先修设计见[64 课目录](../curriculum/COURSE_CATALOG.md)，逐课要求见[教材规范](../curriculum/LESSON_STANDARD.md)。

## 目标目录

```text
ideas/AI-Mastery/
├── README.md                         # 项目主页、阶段状态和阅读入口
├── decisions/
│   └── APPROVALS.md                  # M0–M6 授权、审批、提交 SHA 和范围记录
├── curriculum/
│   ├── README.md                     # 手机/桌面课程导航
│   ├── COURSE_CATALOG.md             # 64 课目标、先修、证据和能力映射
│   ├── LESSON_STANDARD.md            # 逐课十项标准与证据状态字段
│   ├── CAPABILITY_TRACEABILITY.md    # 摸底方向到课程/练习的映射
│   ├── TECHNICAL_SCOPE_AND_SOURCES.md# 动态技术与来源核查边界
│   ├── 01-foundations/               # M4 开始逐课创建实质教材
│   ├── 02-tools/
│   ├── 03-agents/
│   ├── 04-knowledge/
│   ├── 05-automation/
│   ├── 06-local-multimodal/
│   ├── 07-security-resources/
│   └── 08-integration/
├── projects/
│   ├── README.md
│   ├── PROJECTS_AND_EVIDENCE.md
│   ├── AM-P01-context-handoff/README.md
│   ├── AM-P02-safe-tooling/README.md
│   ├── AM-P03-agent-collaboration/README.md
│   ├── AM-P04-local-knowledge-base/README.md
│   ├── AM-P05-idempotent-workflow/README.md
│   ├── AM-P06-local-multimodal/README.md
│   ├── AM-P07-security-review/README.md
│   ├── AM-P08-home-system-prototype/README.md
│   └── sap-abap-synthetic/README.md    # 多课共用的虚构 ABAP 练习
├── capability-assessment.md           # 保留自述/非认证结论并追加学习证据
├── roadmap-2027.md                    # 依赖阶段与项目验收，不预设未确认周时长
├── glossary.md                        # 中英术语、课程 ID 和短定义
├── progress.md                        # 里程碑、课程和项目实际状态
├── quality/
│   └── audit-report.md                # M5 独立质量审查、缺陷与复验
├── reviews/
│   └── M1_REVIEW.md                   # 四角色独立评审与审批记录
└── handoff.md                         # 跨窗口接手说明及下一动作
```

目录中的未来文件路径是目标结构，不代表其已经存在或内容已经完成。M2 PR 只创建当前设计所需的实质文档和导航；课程正文、项目操作文件、能力报告、术语索引、完整路线图及 M5 审查在对应阶段建设，禁止用空占位文件充数。

## 学习路线骨架

2027 路线按任务依赖分为五个学习阶段；这是先后顺序，不是固定的月历或每周时长承诺：

1. **基础与任务组织：** AM-01 全部、AM-03 全部，完成上下文包和验收任务书。
2. **安全基础与工具操作：** AM-07-01；AM-02-02；AM-07-02；AM-02-03；AM-07-03；AM-02-04；AM-07-04/05；AM-02-01/05–08，完成受控 Skill/工具实验。
3. **知识与自动化：** AM-04 全部、AM-05 全部，完成可评测知识库和具备幂等/审批/恢复的本地流程。
4. **本地多模态与资源评测：** AM-06 全部、AM-07-06/07，实测才报告速度、显存、质量或成本。
5. **风险验收与系统整合：** AM-07-08、AM-08 全部，完成个人家庭实验原型和最终交接。

每阶段的正式学习日期和节奏由用户在 2027 年根据实际时间决定。所有需账号、设备、服务或 SAP 环境的步骤提前标注；无需环境的理论章节可在公司阅读。

## M4 按模块提交计划基线

在 M3 取得执行授权后，M4 按模块批次建设，不逐课请示。每批次以一组可审查的课程正文和对应项目材料为交付；M2 设计 PR 通过后再按实际 GitHub 分支规则创建各模块批次。

- 每课有稳定 AM ID 与文件名；一个模块批次只更新本模块教材和对应项目材料。
- 通用导航、进度和共享规范集中在整合批次更新，避免并行 PR 覆盖同一共享文件。
- 各批次记录内容状态、实验状态、来源和实际证据；未运行的实验一律如实标注。
- 完成八模块后统一做 M5 独立审查、缺陷修复和复验，再准备最终交付 PR。不得自动合并重要 PR。
- GitHub 主进度记录模块 PR 链接、当前 SHA、教材数量和阻塞项；跨会话交接文件同步更新。

具体模块拆分、依赖、资源和验收断言属于 M3 范围，不在 M2 冒充已授权执行计划。

