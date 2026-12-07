# 技术范围、版本核查与实验安全基线

**M2 核对日期：2026-12-07。** 本表用于分配课程研究，不替代 64 篇教材的逐课官方来源核实。操作路径、版本、账号资格、额度、价格和硬件兼容性可能变化；教材作者在正文完成及正式学习前各复核一次。若官方资料未公布版本，记录 `not-stated`，不推测。

| 领域 | 教材研究边界 | 定稿前重新核查 | 建议官方来源 |
|---|---|---|---|
| Skills | 文件结构、触发条件、脚本/资源、与 MCP 工具权限的边界 | ChatGPT/Codex/Work 当前能否使用、安装/分享/同步路径和可用范围；不得从 Plus 推断某功能已启用 | [OpenAI Skills 概念](https://developers.openai.com/plugins/concepts/skills)、[ChatGPT Skills 帮助](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Windows CLI / Codex CLI | PowerShell 命令、参数、工作目录、退出码、管道、Git 工作区、审批和沙盒 | Codex CLI 安装、版本、参数、Windows/WSL 支持、批准模式和产品限制 | [Codex 与 ChatGPT 计划](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)、Microsoft [PowerShell 文档](https://learn.microsoft.com/powershell/) |
| API / HTTP / Function Calling | HTTP、认证、状态码、重试、请求/响应、流式处理、工具调用循环 | endpoint、模型名、SDK、JSON schema、限流、弃用日期；新示例使用核实日仍受支持的 API | [OpenAI API overview](https://developers.openai.com/api/reference/overview/)、[Function calling](https://developers.openai.com/api/docs/guides/function-calling)、[Responses API migration](https://developers.openai.com/api/docs/guides/migrate-to-responses) |
| JSON / 认证 / 密钥 | JSON Schema、Bearer token、最小权限、环境变量、轮换和日志脱敏 | 请求格式、密钥权限、token 生命周期、环境变量命令及账号策略 | [API keys](https://developers.openai.com/api/docs/guides/api-keys)、[Production best practices](https://developers.openai.com/api/docs/guides/production-best-practices) |
| Work / Codex 交接 | 研究、协调、代码任务、执行证据、跨产品交接；真实子代理与模拟角色的区别 | 产品 UI/build、Windows 支持、本地/云端限制、审批、独立代理和计划额度 | [Codex 计划指南](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)；产品行为另以相关官方帮助页为准 |
| MCP | Host/client/server、tools/resources/prompts、能力协商、传输、认证和服务信任 | 固定 MCP 规范版本、SDK 版本、传输选项、安全要求及目标客户端的实际支持 | [MCP 官方规范](https://modelcontextprotocol.io/specification/2026-07-28)、[规范变更记录](https://modelcontextprotocol.io/specification/draft/changelog)、[Python SDK](https://py.sdk.modelcontextprotocol.io/) |
| 上下文、检索与 RAG | Token 测量、截断、摘要、来源追踪、检索/生成失败区分 | 模型上下文限制、分词器、嵌入模型、API/索引版本；不预设最佳 chunk size | 相关模型/嵌入 API 官方文档和本地评测集；每篇课列具体来源 |
| 自动化 | 事件、触发器、状态、幂等、日志、重试、审批、回滚 | ChatGPT Scheduled Tasks、Codex automations 当前资格、频率限制、连接器权限和工作区政策 | [Scheduled tasks 帮助](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt)、[GitHub Actions 安全指南](https://docs.github.com/en/actions/reference/security/secure-use) |
| 安全 | 最小权限、沙盒、提示注入、密钥、恶意内容、人工审批、停止和回退 | 产品当前 sandbox/approval 行为、MCP/API/Actions 安全规定、审计日志和权限模型 | [GitHub Actions 安全指南](https://docs.github.com/en/actions/reference/security/secure-use)；MCP 安全章节；各产品官方安全说明 |
| RTX 4060 8GB | 显存/RAM、量化、GPU offload、上下文/KV cache、速度/质量测量 | 实际驱动、CUDA/PyTorch、模型/量化文件、推理后端兼容性 | [NVIDIA RTX 4060 specs](https://www.nvidia.com/en-eu/geforce/graphics-cards/40-series/rtx-4060-4060ti/)、[llama.cpp quantization](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md) |
| DXP4800 NAS | 存储/计算分工、权限、备份、恢复、LAN 网络边界；不得将 RAID 当作备份 | 实际设备 SKU（DXP4800/Plus/Pro/GT）、UGOS 版本、Docker、网卡、磁盘布局和远程访问配置 | [UGREEN DXP 系列选型](https://ai-eu.ugreen.com/blogs/buying-guide/how-to-choose-nas-storage-for-home)；对应型号官方手册 |
| ComfyUI | 节点图、工作流依赖、模型许可、资源测量和第三方节点风险 | 当前安装渠道、commit/build、Python/PyTorch/CUDA、GPU 后端和节点兼容性 | [ComfyUI 安装说明](https://github.com/Comfy-Org/ComfyUI/blob/master/docs/installation.md) |
| SAP ABAP / abaplint | 合成 ABAP 源码静态检查、独立纯逻辑参考测试与 SAP 环境执行证据分层 | 目标 ABAP release、abaplint 版本/规则、ABAP Unit/test doubles/ATC 的系统版本适用性 | [abaplint](https://abaplint.org/)、[abaplint getting started](https://github.com/abaplint/abaplint/blob/main/docs/getting_started.md)、[SAP ABAP Unit dependencies](https://help.sap.com/docs/ABAP_PLATFORM_NEW/c238d694b825421f940829321ffa326a/04a2d0fc9cd940db8aedf3fa29e5f07e.html)、[SAP test seams](https://help.sap.com/docs/abap-cloud/abap-keyword/test-seam) |

## 通用资料字段

每课官方资料记录：页面标题、直达 URL、发布者、产品/协议/SDK/硬件版本、页面发布日期或 revision（若有）、核实日期、操作系统/平台、未核实点。来源没有明确写版本时保留原文并注明没有标注。付费价格只在确有必要的课中记录，必须带官方价格页和查询日期；不购买服务做验证。

## 动态能力与练习边界

- 界面按钮、计划资格、调用额度、定时任务功能、模型可用名、API/SDK 操作、MCP 客户端支持、UGOS 选项等属于易变事实，不能从旧截图或他人账户推断。
- 产品概念、协议文档和实际可用能力分别记录；文档支持不等于此用户账户/设备支持。
- 所有 API 示例用占位符和假密钥；不把真实 key 写入 Git、屏幕输出或日志。
- 外部写入、定时触发和自动通知默认关闭；先在本地模拟环境做 dry-run，并清楚展示审批点。
- NAS 示例默认私有局域网；管理界面、MCP 服务和文件共享不开放公网。
- SAP 样例只用人工虚构数据；静态与参考测试不能标成 SAP 运行时验证。

