# OPS-03｜Docker Compose

> 前置：Docker 镜像、端口/网络、volume 与基础 YAML。目标：用 Compose 描述并管理多容器应用的服务、网络、持久化和配置，理解依赖、健康、更新与安全边界。示例未运行；版本和平台差异需核验。

## Compose的作用

Docker Compose 通过一个 YAML 配置文件描述应用中的多个服务及其网络、存储和配置，并以项目为单位创建、启动、停止、查看和更新资源。它适合本地开发、测试、CI 和单机部署，也可在受控场景中运行生产服务；它本身不是完整的集群调度器、高可用平台或秘密管理策略。

典型应用由 API、数据库、后台 worker 和反向代理组成。Compose 帮助复现服务拓扑，但应用是否可用仍需应用健康检查、备份、监控、安全、更新与恢复方案。

## 核心对象

- **services**：容器化应用定义，指定 image 或 build、命令、环境、端口、网络、挂载、健康检查和资源限制。
- **networks**：服务间通信边界；每个 service 只加入所需网络。默认网络让同项目服务可用 service name 互相发现。
- **volumes**：Docker 管理的持久化数据存储；容器重建时数据可保留。备份/恢复需独立设计。
- **configs/secrets**：向特定服务提供配置或敏感值；不同部署平台对 secrets 实现与保护有差异。
- **profiles**：可选择性启动调试、迁移或管理类服务。
- **depends_on**：表达启动顺序/条件的部分依赖，不保证应用级就绪或事务完整。

## Compose文件设计

服务优先用已构建的固定 image；需在本地构建时显式声明 context、Dockerfile 和目标 stage。将 image 版本锁定到受控 tag/digest，并通过变更流程升级。不要使用 latest 作为生产基线。

端口映射区分容器内部端口与宿主机公开端口；没有必要就不发布数据库/管理端口到所有网卡。可绑定特定地址或只通过内部网络访问。volume 区分持久数据与只读配置挂载，保护宿主机敏感路径。

环境变量适合非敏感配置，但不宜承载生产秘密。Compose secrets 可按 service 授权挂载；文件来源和宿主机权限仍需治理，不能认为 YAML 中标记 secret 就自动加密所有环境。不要把密码写进仓库或镜像。

## 启动、就绪与依赖

Compose 启动服务不等于依赖已经可用。数据库可能进程已运行但尚未完成初始化；API 需使用健康检查或应用级重试。depends_on 的具体条件及行为受 Compose 版本影响，应阅读当前规范。应用仍需有连接池、超时和有限重试。

容器之间使用 service name 和容器端口通信，不应依赖固定容器 IP。容器重建后 IP 可能变化，service name 保持逻辑发现入口。外部客户端访问则通过显式发布端口、代理或负载入口。

## 数据持久化与运维

数据库数据应使用受控 named volume 或外部存储；容器写层不可视为备份。制定一致性备份、恢复验证、保留和异地存储方案。更新数据库 image 时需考虑数据格式迁移与回滚兼容，不能只执行 pull/up。

常用操作如 docker compose config 可校验/渲染配置，docker compose ps 查看状态，docker compose logs SERVICE 查看日志，docker compose up -d 启动或更新，docker compose down 停止项目。执行 down 时需确认是否会删除 volumes；生产操作应先检查当前 CLI 帮助、项目名、文件路径和备份状态。

## 安全配置

- 以非 root 用户运行应用；需 root 权限时限定能力，避免 privileged。
- 仅开放需要的端口；管理面和数据库不直接暴露公网。
- 限制 bind mount 的宿主机目录；不把 Docker socket 暴露给不可信容器。
- 使用只读根文件系统、cap_drop、no-new-privileges 等控制前先验证兼容性。
- secrets 按服务授权，限制宿主机文件权限，避免进入 Git、日志和 image。
- 配置镜像来源、版本、漏洞扫描、资源限制、重启策略和健康检查。
- compose 文件变更走代码审查；部署前使用 config 检查渲染结果及公开端口。
- 运维账号和 Docker daemon 权限应受控；能控制 Docker daemon 的用户通常拥有宿主机高权限。

## 示例拓扑

以下示意省略秘密来源、备份、资源限制和生产级健康配置；为演示 service_healthy 提供最小 PostgreSQL healthcheck。实际凭证、探针参数、端口和版本需按环境调整；未运行：

~~~yaml
services:
  api:
    image: example/api:1.2
    depends_on:
      db:
        condition: service_healthy
    networks: [app, data]
    ports:
      - "127.0.0.1:8080:8080"
  db:
    image: postgres:17
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -h 127.0.0.1 -U postgres -d postgres"]
      interval: 10s
      timeout: 5s
      retries: 5
      start_period: 10s
    volumes: [dbdata:/var/lib/postgresql/data]
    networks: [data]
volumes:
  dbdata: {}
networks:
  app: {}
  data:
    internal: true
~~~

## 案例：内部知识助手

API、worker、PostgreSQL 和反向代理使用 Compose 编排。DB 只加入内部 data network，不发布宿主机端口；API 通过 service name 访问 DB。数据库使用 named volume 并有单独备份作业；API/worker 仅挂载所需 secrets。代理公开 TLS 入口，API 管理端口绑定本机或仅内网。

升级 API image 可独立滚动容器，但 Compose 不提供通用的零停机部署保证；需通过反向代理、多实例设计、健康检查和回滚流程实现。数据库 schema 变化另有向前/回滚策略。此案例是结构蓝图。

## 常见故障

- **服务无法发现 DB**：检查是否在同一 network、连接 hostname 是否为 service name、端口和健康状态。
- **端口占用/无法访问**：检查宿主机监听、发布地址、防火墙、代理和容器内端口。
- **重建后数据丢失**：检查是否写在 container layer、volume 名称/项目名和挂载路径。
- **depends_on 后仍报连接失败**：配置 healthcheck、应用级有限重试，确认依赖真正 ready。
- **环境变量未生效**：检查 Compose 文件层合并、变量替换、容器内环境及应用读取方式，脱敏输出。
- **升级后配置不一致**：运行 config 查看最终渲染、确认多个文件/override 和部署的项目名。
- **down 后数据异常**：确认命令是否带删除 volumes 的选项，先核实备份和当前上下文再操作。
- **容器被攻破影响宿主机**：检查 privileged、Docker socket、bind mounts、capabilities、用户与网络权限。

## 练习与参考答案

**练习：**开发环境里数据库通过 ports 映射到所有网卡，数据库密码写在 compose.yaml。准备部署到共享 Linux 主机，应修改哪些内容？

**参考答案：**移除不必要的 DB 公网端口，令 DB 只加入内部网络；若运维确需访问，使用受控 VPN/跳板/隧道并限制来源。把密码从仓库与普通环境配置移除，采用受控 secret 注入及宿主机权限管理，若已提交则立即轮换并清理暴露范围。限制服务用户、网络和挂载，锁定镜像、配置备份/监控/健康检查，先渲染配置并在非生产环境验证。

## 验收标准

- 能说明 services、networks、volumes、configs/secrets 的职责。
- 端口、依赖就绪、服务发现和数据持久化理解正确。
- 生产配置不含明文密钥，不暴露不必要端口或 Docker socket。
- 有镜像锁定、健康检查、备份/恢复、日志和资源策略。
- 能检查多文件合并、项目名、volume 删除风险及更新/回滚。
- 未运行示例，未宣称生产拓扑已验证。

## 参考资料

- Docker Docs, Compose：https://docs.docker.com/compose/
- Docker Docs, Use Compose in production：https://docs.docker.com/compose/how-tos/production/
- Docker Docs, Control startup and shutdown order in Compose：https://docs.docker.com/compose/how-tos/startup-order/
- Docker Official Image for PostgreSQL：https://github.com/docker-library/docs/blob/master/postgres/content.md
- Docker Docs, Manage secrets securely in Docker Compose：https://docs.docker.com/compose/how-tos/use-secrets/
- Compose spec、CLI 与 secrets/healthcheck 行为依版本和部署平台而异；执行前核对官方文档和主机 Docker 权限策略。
