# 课程目录

本目录是 2027 AI Mastery 的课程入口。课程按原模块编号 `01`–`08` 保持稳定 ID，具体学习顺序按前置依赖安排，见[64 课目录](COURSE_CATALOG.md)。

## 八个模块

| 模块 | 课程范围 | 建设状态 |
|---|---|---|
| 01 AI 基础与运作原理 | 生成、Token、上下文、记忆、证据和模型选择 | M4 正文已进入 main；M5 PASS；M6交付已由PR #42合并 |
| 02 AI 工具与操作技术 | 工具调用、Windows CLI、API、认证、Skills 和 MCP | M4 正文已进入 main；M5 PASS；M6交付已由PR #42合并 |
| 03 AI 任务与代理协作 | 需求、任务书、验收、Work/Codex 和代理协作 | M4 正文已进入 main；M5 PASS；M6交付已由PR #42合并 |
| 04 AI 知识与数据管理 | Git、项目指令、元数据、检索、RAG 和更新 | M4 正文已进入 main；M5 PASS；M6交付已由PR #42合并 |
| 05 AI 自动化与工作流 | 触发器、脚本、状态、幂等、日志、回退 | M4 正文已进入 main；M5 PASS；M6交付已由PR #42合并 |
| 06 本地 AI 与多模态应用 | RTX 4060 8GB、本地推理、ComfyUI、图片/PDF/语音/视频 | M4 正文已进入 main；M5 PASS；M6交付已由PR #42合并 |
| 07 AI 安全与资源管理 | 最小权限、沙盒、密钥、注入、成本和风险验收 | M4 正文已进入 main；M5 PASS；M6交付已由PR #42合并 |
| 08 AI 系统整合与实战 | PC/NAS、网络、GitHub、服务化、端到端和恢复 | M4 正文已进入 main；M5 PASS；M6交付已由PR #42合并 |


## 全部 64 课直达

课程状态以主分支实际文件为准；先修顺序见[课程目录](COURSE_CATALOG.md)。

### 01｜01-foundations

- [AM-01-01｜语言模型与生成推理](01-foundations/AM-01-01-language-models.md)
- [AM-01-02｜Token、概率与输出约束](01-foundations/AM-01-02-tokens-probability.md)
- [AM-01-03｜上下文窗口、截断与注意力](01-foundations/AM-01-03-context-window-attention.md)
- [AM-01-04｜上下文压缩与长任务交接](01-foundations/AM-01-04-context-handoff.md)
- [AM-01-05｜会话记忆、项目指令与知识边界](01-foundations/AM-01-05-memory-project-instructions.md)
- [AM-01-06｜幻觉、证据与不确定性表达](01-foundations/AM-01-06-hallucination-evidence.md)
- [AM-01-07｜模型选择与任务匹配](01-foundations/AM-01-07-model-selection.md)
- [AM-01-08｜上下文组织对照实验](01-foundations/AM-01-08-context-organization-experiment.md)

### 02｜02-tools-operations

- [AM-02-01｜AI 工具调用与函数接口](02-tools-operations/AM-02-01-tool-calling.md)
- [AM-02-02｜Windows CLI 与终端操作](02-tools-operations/AM-02-02-windows-cli.md)
- [AM-02-03｜HTTP、REST 与 API 生命周期](02-tools-operations/AM-02-03-http-rest-api-lifecycle.md)
- [AM-02-04｜JSON、Schema 与认证](02-tools-operations/AM-02-04-json-schema-auth.md)
- [AM-02-05｜Skills 规范、发现与执行边界](02-tools-operations/AM-02-05-skills-boundaries.md)
- [AM-02-06｜构建可复用 Skill](02-tools-operations/AM-02-06-reusable-skill.md)
- [AM-02-07｜MCP 主机、客户端与服务器](02-tools-operations/AM-02-07-mcp-host-client-server.md)
- [AM-02-08｜最小 MCP 工具实验](02-tools-operations/AM-02-08-minimal-mcp-tool.md)

### 03｜03-tasks-agents

- [AM-03-01｜需求澄清与范围控制](03-tasks-agents/AM-03-01-requirements-clarification.md)
- [AM-03-02｜提示词结构与任务上下文](03-tasks-agents/AM-03-02-prompt-context.md)
- [AM-03-03｜任务书、工作包与交接](03-tasks-agents/AM-03-03-task-packages-handoff.md)
- [AM-03-04｜验收断言与证据设计](03-tasks-agents/AM-03-04-acceptance-evidence.md)
- [AM-03-05｜Work 与 Codex 的任务交接](03-tasks-agents/AM-03-05-work-codex-handoff.md)
- [AM-03-06｜真实子代理与角色模拟](03-tasks-agents/AM-03-06-subagents-role-simulation.md)
- [AM-03-07｜模型路由与多模型协作](03-tasks-agents/AM-03-07-model-routing.md)
- [AM-03-08｜失败、重试与任务恢复](03-tasks-agents/AM-03-08-retry-recovery.md)

### 04｜04-knowledge-data-management

- [AM-04-01｜项目文件组织与 Markdown 导航](04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md)
- [AM-04-02｜Git、提交与版本差异](04-knowledge-data-management/AM-04-02-git-commit-diff.md)
- [AM-04-03｜AGENTS 指令与规则优先级](04-knowledge-data-management/AM-04-03-agents-instructions-priority.md)
- [AM-04-04｜知识元数据、来源与版本](04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md)
- [AM-04-05｜检索、分块与嵌入](04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md)
- [AM-04-06｜RAG 流程与答案生成](04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md)
- [AM-04-07｜引用核查与检索评测](04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md)
- [AM-04-08｜知识库更新、过期与删除](04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md)

### 05｜05-automation-workflows

- [AM-05-01｜事件、条件与触发器](05-automation-workflows/AM-05-01-event-conditions-triggers.md)
- [AM-05-02｜本地脚本与可控工具](05-automation-workflows/AM-05-02-local-scripts-controlled-tools.md)
- [AM-05-03｜工作流编排与状态传递](05-automation-workflows/AM-05-03-workflow-orchestration-state.md)
- [AM-05-04｜幂等、重试与持久状态](05-automation-workflows/AM-05-04-idempotency-retry-state.md)
- [AM-05-05｜定时运行、休眠与运行环境](05-automation-workflows/AM-05-05-scheduling-runtime.md)
- [AM-05-06｜日志、通知与可观测性](05-automation-workflows/AM-05-06-logs-notifications-observability.md)
- [AM-05-07｜自动检查与回归验证](05-automation-workflows/AM-05-07-automated-checks-regression.md)
- [AM-05-08｜审批、回退与中断恢复](05-automation-workflows/AM-05-08-approval-rollback-recovery.md)

### 06｜06-local-multimodal

- [AM-06-01｜CPU、GPU、显存与本地推理资源](06-local-multimodal/AM-06-01.md)
- [AM-06-02｜量化、精度与模型占用](06-local-multimodal/AM-06-02.md)
- [AM-06-03｜本地文本模型选择与运行](06-local-multimodal/AM-06-03.md)
- [AM-06-04｜本地推理 API 与客户端](06-local-multimodal/AM-06-04.md)
- [AM-06-05｜ComfyUI 工作流、节点与资源管理](06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md)
- [AM-06-06｜图片与 PDF 的结构化处理](06-local-multimodal/AM-06-06-image-pdf-structured-processing.md)
- [AM-06-07｜语音、视频与生成媒体流程](06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md)
- [AM-06-08｜本地与云端混合多模态流程](06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md)

### 07｜07-security-resource-management

- [AM-07-01｜最小权限与能力清单](07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)
- [AM-07-02｜Windows 沙盒与安全实验区](07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md)
- [AM-07-03｜密钥、令牌与认证材料](07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)
- [AM-07-04｜提示注入与不可信内容防护](07-security-resource-management/AM-07-04-prompt-injection-untrusted-content.md)
- [AM-07-05｜企业数据边界与 SAP 合成案例](07-security-resource-management/AM-07-05-data-boundaries-sap-synthetic.md)
- [AM-07-06｜API、云端与本地资源成本](07-security-resource-management/AM-07-06-api-cloud-local-costs.md)
- [AM-07-07｜质量、速度与成本对照评测](07-security-resource-management/AM-07-07-quality-speed-cost-evaluation.md)
- [AM-07-08｜风险分级与发布验收](07-security-resource-management/AM-07-08-risk-grading-release-acceptance.md)

### 08｜08-ai-system-integration

- [AM-08-01｜AI 系统架构与信任边界](08-ai-system-integration/AM-08-01-architecture-trust-boundaries.md)
- [AM-08-02｜Windows PC 与 DXP4800 NAS 分工](08-ai-system-integration/AM-08-02-windows-pc-nas-roles.md)
- [AM-08-03｜网络、身份与服务认证](08-ai-system-integration/AM-08-03-network-identity-auth.md)
- [AM-08-04｜GitHub 仓库与课程内容集成](08-ai-system-integration/AM-08-04-github-course-integration.md)
- [AM-08-05｜工具服务化与 MCP 集成](08-ai-system-integration/AM-08-05-tool-service-mcp.md)
- [AM-08-06｜PC、NAS、GitHub 与 AI 端到端流程](08-ai-system-integration/AM-08-06-end-to-end-workflow.md)
- [AM-08-07｜系统监控、备份与故障恢复](08-ai-system-integration/AM-08-07-monitoring-backup-recovery.md)
- [AM-08-08｜综合项目：受控的个人 AI 工作系统](08-ai-system-integration/AM-08-08-personal-ai-system-capstone.md)

## 设计依据

- [64 课目录、学习目标、先修关系和验收证据](COURSE_CATALOG.md)
- [逐课教材规范](LESSON_STANDARD.md)
- [PR #29 能力摸底到课程追踪矩阵](CAPABILITY_TRACEABILITY.md)
- [技术范围、官方来源和版本核查规则](TECHNICAL_SCOPE_AND_SOURCES.md)
- [八个模块项目及证据状态规范](../projects/PROJECTS_AND_EVIDENCE.md)

M2 目录与依赖是已完成的设计基线；M4 的 64 篇正文及 8 个模块项目均已进入 main。M5 全库独立审查 PASS，缺陷已修复并复验关闭；M6跨模块导航与最终交付已由PR #42合并至main；个人正式学习计划于2027年开始。课程与实操证据状态分别维护，未运行的实验不标为通过。

## 64 篇课程直达

以下链接直接打开课程正文。正式个人学习仍计划于 2027 年开始，所有未执行实操保持 `not-run` 或 `needs-platform-validation`。

### 模块 01

- [AM-01-01｜语言模型与生成推理](01-foundations/AM-01-01-language-models.md)
- [AM-01-02｜Token、概率与输出约束](01-foundations/AM-01-02-tokens-probability.md)
- [AM-01-03｜上下文窗口、截断与注意力](01-foundations/AM-01-03-context-window-attention.md)
- [AM-01-04｜上下文压缩与长任务交接](01-foundations/AM-01-04-context-handoff.md)
- [AM-01-05｜会话记忆、项目指令与知识边界](01-foundations/AM-01-05-memory-project-instructions.md)
- [AM-01-06｜幻觉、证据与不确定性表达](01-foundations/AM-01-06-hallucination-evidence.md)
- [AM-01-07｜模型选择与任务匹配](01-foundations/AM-01-07-model-selection.md)
- [AM-01-08｜上下文组织对照实验](01-foundations/AM-01-08-context-organization-experiment.md)

### 模块 02

- [AM-02-01｜AI 工具调用与函数接口](02-tools-operations/AM-02-01-tool-calling.md)
- [AM-02-02｜Windows CLI 与终端操作](02-tools-operations/AM-02-02-windows-cli.md)
- [AM-02-03｜HTTP、REST 与 API 生命周期](02-tools-operations/AM-02-03-http-rest-api-lifecycle.md)
- [AM-02-04｜JSON、Schema 与认证](02-tools-operations/AM-02-04-json-schema-auth.md)
- [AM-02-05｜Skills 规范、发现与执行边界](02-tools-operations/AM-02-05-skills-boundaries.md)
- [AM-02-06｜构建可复用 Skill](02-tools-operations/AM-02-06-reusable-skill.md)
- [AM-02-07｜MCP 主机、客户端与服务器](02-tools-operations/AM-02-07-mcp-host-client-server.md)
- [AM-02-08｜最小 MCP 工具实验](02-tools-operations/AM-02-08-minimal-mcp-tool.md)

### 模块 03

- [AM-03-01｜需求澄清与范围控制](03-tasks-agents/AM-03-01-requirements-clarification.md)
- [AM-03-02｜提示词结构与任务上下文](03-tasks-agents/AM-03-02-prompt-context.md)
- [AM-03-03｜任务书、工作包与交接](03-tasks-agents/AM-03-03-task-packages-handoff.md)
- [AM-03-04｜验收断言与证据设计](03-tasks-agents/AM-03-04-acceptance-evidence.md)
- [AM-03-05｜Work 与 Codex 的任务交接](03-tasks-agents/AM-03-05-work-codex-handoff.md)
- [AM-03-06｜真实子代理与角色模拟](03-tasks-agents/AM-03-06-subagents-role-simulation.md)
- [AM-03-07｜模型路由与多模型协作](03-tasks-agents/AM-03-07-model-routing.md)
- [AM-03-08｜失败、重试与任务恢复](03-tasks-agents/AM-03-08-retry-recovery.md)

### 模块 04

- [AM-04-01｜项目文件组织与 Markdown 导航](04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md)
- [AM-04-02｜Git、提交与版本差异](04-knowledge-data-management/AM-04-02-git-commit-diff.md)
- [AM-04-03｜AGENTS 指令与规则优先级](04-knowledge-data-management/AM-04-03-agents-instructions-priority.md)
- [AM-04-04｜知识元数据、来源与版本](04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md)
- [AM-04-05｜检索、分块与嵌入](04-knowledge-data-management/AM-04-05-retrieval-chunking-embeddings.md)
- [AM-04-06｜RAG 流程与答案生成](04-knowledge-data-management/AM-04-06-rag-flow-answer-generation.md)
- [AM-04-07｜引用核查与检索评测](04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md)
- [AM-04-08｜知识库更新、过期与删除](04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md)

### 模块 05

- [AM-05-01｜事件、条件与触发器](05-automation-workflows/AM-05-01-event-conditions-triggers.md)
- [AM-05-02｜本地脚本与可控工具](05-automation-workflows/AM-05-02-local-scripts-controlled-tools.md)
- [AM-05-03｜工作流编排与状态传递](05-automation-workflows/AM-05-03-workflow-orchestration-state.md)
- [AM-05-04｜幂等、重试与持久状态](05-automation-workflows/AM-05-04-idempotency-retry-state.md)
- [AM-05-05｜定时运行、休眠与运行环境](05-automation-workflows/AM-05-05-scheduling-runtime.md)
- [AM-05-06｜日志、通知与可观测性](05-automation-workflows/AM-05-06-logs-notifications-observability.md)
- [AM-05-07｜自动检查与回归验证](05-automation-workflows/AM-05-07-automated-checks-regression.md)
- [AM-05-08｜审批、回退与中断恢复](05-automation-workflows/AM-05-08-approval-rollback-recovery.md)

### 模块 06

- [AM-06-01｜CPU、GPU、显存与本地推理资源](06-local-multimodal/AM-06-01.md)
- [AM-06-02｜量化、精度与模型占用](06-local-multimodal/AM-06-02.md)
- [AM-06-03｜本地文本模型选择与运行](06-local-multimodal/AM-06-03.md)
- [AM-06-04｜本地推理 API 与客户端](06-local-multimodal/AM-06-04.md)
- [AM-06-05｜ComfyUI 工作流、节点与资源管理](06-local-multimodal/AM-06-05-comfyui-workflows-nodes-resources.md)
- [AM-06-06｜图片与 PDF 的结构化处理](06-local-multimodal/AM-06-06-image-pdf-structured-processing.md)
- [AM-06-07｜语音、视频与生成媒体流程](06-local-multimodal/AM-06-07-speech-video-generative-media-workflows.md)
- [AM-06-08｜本地与云端混合多模态流程](06-local-multimodal/AM-06-08-local-cloud-hybrid-multimodal.md)

### 模块 07

- [AM-07-01｜最小权限与能力清单](07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)
- [AM-07-02｜Windows 沙盒与安全实验区](07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md)
- [AM-07-03｜密钥、令牌与认证材料](07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)
- [AM-07-04｜提示注入与不可信内容防护](07-security-resource-management/AM-07-04-prompt-injection-untrusted-content.md)
- [AM-07-05｜企业数据边界与 SAP 合成案例](07-security-resource-management/AM-07-05-data-boundaries-sap-synthetic.md)
- [AM-07-06｜API、云端与本地资源成本](07-security-resource-management/AM-07-06-api-cloud-local-costs.md)
- [AM-07-07｜质量、速度与成本对照评测](07-security-resource-management/AM-07-07-quality-speed-cost-evaluation.md)
- [AM-07-08｜风险分级与发布验收](07-security-resource-management/AM-07-08-risk-grading-release-acceptance.md)

### 模块 08

- [AM-08-01｜AI 系统架构与信任边界](08-ai-system-integration/AM-08-01-architecture-trust-boundaries.md)
- [AM-08-02｜Windows PC 与 DXP4800 NAS 分工](08-ai-system-integration/AM-08-02-windows-pc-nas-roles.md)
- [AM-08-03｜网络、身份与服务认证](08-ai-system-integration/AM-08-03-network-identity-auth.md)
- [AM-08-04｜GitHub 仓库与课程内容集成](08-ai-system-integration/AM-08-04-github-course-integration.md)
- [AM-08-05｜工具服务化与 MCP 集成](08-ai-system-integration/AM-08-05-tool-service-mcp.md)
- [AM-08-06｜PC、NAS、GitHub 与 AI 端到端流程](08-ai-system-integration/AM-08-06-end-to-end-workflow.md)
- [AM-08-07｜系统监控、备份与故障恢复](08-ai-system-integration/AM-08-07-monitoring-backup-recovery.md)
- [AM-08-08｜综合项目：受控的个人 AI 工作系统](08-ai-system-integration/AM-08-08-personal-ai-system-capstone.md)
