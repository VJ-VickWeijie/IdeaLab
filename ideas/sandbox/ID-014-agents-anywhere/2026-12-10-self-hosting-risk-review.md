# ID-014｜Agents Anywhere 自托管风险初查

- **日期：** 2026-12-10
- **状态：** 已查公开仓库与部署文档；未安装、未运行、未测流量，不是代码安全审计。
- **目标：** 从手机接手个人 Windows 上的 AI 任务。Windows 继续运行 Codex；用自托管 Web 地址，不使用项目提供的托管 Web 入口。

## 1. 研究：已确认与未验证

| 风险点 | 文档确认 | 试用前仍需验证 |
|---|---|---|
| Windows 权限 | 远程端可以查看会话、传文件及使用终端；操作受连接器所在工作机的权限约束。自托管不会自动缩小权限。 | 使用独立非管理员账号和无敏感资料的测试项目；检查实际可访问的目录，以及能否关闭不需要的终端、传档和预览能力。 |
| 会话和附件 | 会话内容、时间线和附件可能经过或留在服务端。v2 部署包含 PostgreSQL、Redis 与持久化附件目录。 | 核对实际落盘、保留及清理范围；不要将日志、附件或备份当成不含敏感内容。 |
| 外连与安装包 | 客户端支持填写自托管地址；README 说明部分版本的客户端更新会联系项目站点，并标示其列出的 Windows 安装包未签署。 | 核对拟安装版本的签名和来源；用合成会话区分模型服务流量和客户端的其他外连，不把自托管当成完全离线。 |
| 版本与身份验证 | 当前 Docker 主指南适用 v2；发布页有 v3 beta，与 v3 设计文档不能互相代替。 | 选同一条可核对的客户端／服务端版本线；验证未获授权装置无法访问，以及撤销后既有会话与重连均失效。不假定已实现或启用端到端加密。 |

## 2. 解决：先做私网小试验

Android 浏览器 → 私网 HTTPS 地址 → 自托管服务 → Windows 连接器与测试任务。第一轮不使用托管 Web，不开公网入站端口，不公开管理、终端或预览入口，不装 Android APK。只使用个人隔离测试环境和合成数据；不接企业资料或真实工作区。

通过条件：手机用流动数据经私网能查看并接手测试任务；未授权装置被拒绝；撤销后不能继续或重连；已识别预期外连和落盘位置。未通过前不迁移到 NAS，不扩大访问范围。后续验证结果按日期追加，保留初查记录。

**来源：** [项目 README 与自托管说明](https://github.com/anywhere-labs/Agents-Anywhere/blob/main/README.en.md) · [Docker 部署指南](https://github.com/anywhere-labs/Agents-Anywhere/tree/main/docker) · [发布记录](https://github.com/anywhere-labs/Agents-Anywhere/releases) · [v3 架构设计](https://github.com/anywhere-labs/Agents-Anywhere/blob/main/docs/v3/next-architecture-proposal.md)。

## 2026-12-10 补充：先验证私网，再安装远程工具

[官方 Tailscale Serve 文档](https://tailscale.com/docs/features/tailscale-serve)确认 Serve 只供私有网络内访问，Funnel 则公开到互联网。先不安装 Agents Anywhere：在测试机上分享一页不含资料的只读静态页面，用 Android 流动数据分别在获授权和未接入私网时访问。只在前者成功、后者失败，才开始验证应用权限与撤销。另可用一个假任务跑 [Codex 官方 Remote](https://developers.openai.com/training/walkthroughs/working-on-your-phone)作对照，不改路由器，也不搬上 NAS。以上为文档核对及试验设计，设备未实测。
