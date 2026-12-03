# OPS-01～08｜独立审查首轮记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 仓库：VJ-VickWeijie/IdeaLab
- 工作分支：fde-kb-v1-stage2-review-20261203
- 审查基线：1bad3cf56fcdd886fa7958f0e660c7d541fc0da0
- 审查范围：Knowledge-Index 顺序中的 OPS-01～08，共 8 篇。
- 方法：学习者/编辑、资深 FDE/交付、AI/软件/安全三位审查者分别读取原文并提交独立意见；首轮完成前未相互查看结论。审查者只读，未修改文章或仓库文件，未运行任何命令、容器、CI 或基础设施。
- 标准：按仓库项目规范与 Blocker、Major、Minor、Suggestion 严重度执行。正文仍为 Draft，不代表 Owner Accepted。
- 统计：学习者和交付审查者各报告 OPS-03 一个 Minor；技术审查者把相同问题列为 Suggestion。主审核对 Docker 官方文档后采纳 Minor：示例使用 service_healthy 却未给依赖服务 healthcheck。其他文章三方均通过。

## 发现

### OPS-03｜Docker Compose｜Minor：service_healthy 缺少被检查的 healthcheck

- 文件：ideas/Position/FDE/knowledge/OPS/OPS-03.md
- 原文 blob：0247aecb737e41c837e34887a9c2b58e2e82c28d
- 位置：「示例拓扑」。api 使用 depends_on.db.condition: service_healthy；db 只定义 image、volume、network，没有 healthcheck。
- 独立结论：学习者/编辑、FDE/交付均评为 Minor；AI/软件/安全评为 Suggestion。意见差异保留。主审依官方规范将其定为 Minor，因为声明的 ready condition 缺少其必需检查条件；同时尊重文章明确注明“未运行”及省略生产健康/秘密配置，未把这些已声明省略项单独定为缺陷。
- 事实核验：Docker 官方 Compose 文档说明 Compose 等待 service_healthy 时，依赖服务必须用 healthcheck 定义 healthy 状态；官方示例同时配置数据库 healthcheck。[Control startup and shutdown order in Compose](https://docs.docker.com/compose/how-tos/startup-order/)、[Compose services reference](https://docs.docker.com/reference/compose-file/services/)。
- 影响：照抄示例无法按文中表达的方式等待 PostgreSQL 就绪，依赖启动语义示范不完整。
- 修复建议：给 db 增加适用于本文 postgres:17 示例的 healthcheck，并注明探针/连接参数须匹配实际数据库配置；保留“未运行”说明。另一可行方案是改为 service_started 并明确应用负责数据库 readiness/有限重试。
- 决定：修订并由非作者审查角色复验。示例不声称在本阶段实际运行。

## 逐篇独立结论

### OPS-01｜Linux基础

- 原文 blob：f2b953b0090973f9bf6bfd5fed22d4ada4668000
- 学习者/编辑：Pass。按发行版和运行形态组织排障；命令标只读并提示敏感输出脱敏，权限练习和验收对应。
- FDE/交付：Pass。强调先确认服务控制面，命令选项因发行版差异而核验。
- 技术/安全：Pass。涵盖目录遍历权限、ACL、安全模块与容器映射，不以过宽权限掩盖问题。
- 发现：无；无需修订。

### OPS-02｜Docker镜像

- 原文 blob：f67f2163f9f84f213599f68a090b2922c49b18fb
- 学习者/编辑：Pass。镜像层、容器写层、volume、构建上下文和供应链概念清楚；泄露凭证练习与验收对应。
- FDE/交付：Pass。覆盖镜像追踪、扫描、升级及回滚；示例标注未构建且非生产模板。
- 技术/安全：Pass。秘密不放 ARG/ENV 或镜像层，构建上下文用 .dockerignore 排除。
- 发现：无；无需修订。动态 BuildKit 行为按当前版本核对。

### OPS-03｜Docker Compose

- 原文 blob：0247aecb737e41c837e34887a9c2b58e2e82c28d
- 学习者/编辑：Minor，见上文。教学依赖 healthcheck 文档需补足。
- FDE/交付：Minor，见上文。readiness 与真实执行条件应匹配。
- 技术/安全：Suggestion。指出 service_healthy 与 db healthcheck 不匹配；另提示若要称为完整可运行实例，需配置 PostgreSQL 初始化凭证。主审将凭证视作当前已明确标注的秘密配置省略，不另立问题。
- 决定：补 healthcheck；复验后记录。应用级 readiness 仍需应用自行处理，depends_on 不能证明应用端到端就绪。

### OPS-04｜配置与密钥

- 原文 blob：af58d87f0562ceafd113e8de995b541c14b71024
- 学习者/编辑：Pass。以泄露影响而非文件格式区分配置和 secret；先撤销泄露密钥，再调查和清理。
- FDE/交付：Pass。涵盖最小权限、轮换、验证及 Compose 宿主文件权限。
- 技术/安全：Pass。未把环境变量或 Compose secrets 描述为自动安全存储。
- 发现：无；无需修订。

### OPS-05｜反向代理与TLS

- 原文 blob：8b2e54037ce03c6731d4f4373343c561518d4a2b
- 学习者/编辑：Pass。前后端信任边界及案例清楚。
- FDE/交付：Pass。可信代理覆盖转发头，避免后端绕行，处理 TLS 和非幂等重试边界。
- 技术/安全：Pass。区分边缘终止和代理到后端链路，覆盖 SSRF/超时等。
- 发现：无；无需修订。参数按网关/框架版本核对。

### OPS-06｜身份认证

- 原文 blob：fe9045e4400e8ba0ba35fcd799de74bc9ff6b471
- 学习者/编辑：Pass。认证、授权、OIDC 校验、token 生命周期和缓存撤权练习/验收匹配。
- FDE/交付：Pass。覆盖身份变更、RAG ACL 与 Agent Memory 撤权传播。
- 技术/安全：Pass。issuer、audience、签名、有效期、nonce/state 等边界与 OIDC 规范一致。
- 发现：无；无需修订。OIDC/IdP 参数依具体部署版本核对。

### OPS-07｜CI/CD

- 原文 blob：70ef121428bc1723f67437fd44a1a4b3d784eee8
- 学习者/编辑：Pass。不可信 PR 与生产凭证隔离，练习指出 secret masking 不等于阻止外传。
- FDE/交付：Pass。制品按不可变 digest 晋级，审批绑定 commit/digest，包含回滚和 runner 清理。
- 技术/安全：Pass。最小 Job Token 权限、固定 Action、短期 OIDC 凭证和 runner 隔离有说明。
- 发现：无；无需修订。GitHub Actions 字段与策略以当前官方文档为准。

### OPS-08｜日志与追踪

- 原文 blob：2040b4a17f5c458c1981926e2d36f3852571c712
- 学习者/编辑：Pass。信号职责、脱敏、采样、高基数与最小元数据练习/验收一致。
- FDE/交付：Pass。涵盖日志保留、权限、注入字符和跨服务排障。
- 技术/安全：Pass。外部 baggage 不作为身份/授权；低采样 trace 与安全审计日志分开。
- 发现：无；无需修订。

## 首轮统计

| 严重度 | 数量 |
|---|---:|
| Blocker | 0 |
| Major | 0 |
| Minor | 1 |
| Suggestion | 0 |

首轮 8/8 完成。OPS-03 待修订与复验；OPS-01、OPS-02、OPS-04～08 通过，无需修订。Owner Accepted 维持 0。


## 修订与复验记录（首轮之后追加）

### OPS-03｜Docker Compose 示例

- 首轮审查基线：`1bad3cf56fcdd886fa7958f0e660c7d541fc0da0`
- 修订提交：`92bd48a35b4f57586dc73a9720e817c79b30288a`，增加 PostgreSQL healthcheck、明确秘密来源省略并补充 Docker 官方来源。
- 后续稳健性修订提交：`ba59c1f7a4843023b85b6cb8505d54fd7edb6e06`，将 pg_isready 探针改为 `-h 127.0.0.1`，避免检查本地 Unix socket。
- 最终 blob SHA：`2671f5ebd4cac8561043c93f294f16c630573439`
- 每次提交后均从当前分支回读确认；未运行 Compose 示例。
- 首轮 Minor 已解决：示例现为 db 定义 healthcheck，与 api 的 `condition: service_healthy` 匹配；保留“未运行”及省略秘密来源说明。
- 复验时后续发现并修复的问题：最初探针不指定 host，可能在 Postgres 官方镜像使用仅 Unix socket 的初始化临时服务器期间报告 ready。最终探针显式指向 `127.0.0.1` TCP，避开该初始化 socket。技术与交付审查者重新读取最终 blob 均确认闭环，未发现新问题。
- 来源核验：[Docker Compose startup order](https://docs.docker.com/compose/how-tos/startup-order)、[PostgreSQL 17 pg_isready](https://www.postgresql.org/docs/17/app-pg-isready.html)、[PostgreSQL official image docs](https://github.com/docker-library/docs/blob/master/postgres/content.md)。
- 残余实施边界：探针只确认服务器接受连接，不验证应用凭证、schema 或迁移完成。自定义 POSTGRES_USER/POSTGRES_DB/端口需同步探针；应用就绪仍由应用重试、迁移检查或更高层 readiness 确认。本文明确要求按环境调整且未声称验证配置。

### 最终处置汇总

| 文章 | 首轮结论 | 是否修订 | 最终复验 | 未解决问题 |
|---|---|---:|---|---|
| OPS-01 | Pass | 否 | 不适用（无需修订） | 无 |
| OPS-02 | Pass | 否 | 不适用（无需修订） | 无 |
| OPS-03 | Minor（技术审查者列 Suggestion，分歧保留） | 是 | 通过，技术与交付角色复验 | 无；探针不能证明应用迁移/凭证 ready，按文中界限实施 |
| OPS-04 | Pass | 否 | 不适用（无需修订） | 无 |
| OPS-05 | Pass | 否 | 不适用（无需修订） | 无 |
| OPS-06 | Pass | 否 | 不适用（无需修订） | 无 |
| OPS-07 | Pass | 否 | 不适用（无需修订） | 无 |
| OPS-08 | Pass | 否 | 不适用（无需修订） | 无 |

本组独立审查完成 8/8。文章验收状态保持 Draft；Owner Accepted 原值保持 0。
