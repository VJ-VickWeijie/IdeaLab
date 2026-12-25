# OPS-07｜CI/CD

> 前置：Git协作、构建/测试、容器镜像、身份与密钥。目标：设计从代码提交到构建、验证、制品发布和部署的可追踪自动化流水线，限制凭证和部署权限。本文未配置 CI 系统。

## CI与CD的目标

Continuous Integration（CI）在代码变更时自动执行构建、测试、静态检查和制品生成；Continuous Delivery/Deployment（CD）将经过验证的制品交付或部署到环境。CI/CD 不只是“自动运行脚本”，还应保证来源可信、测试可复现、制品完整、权限受限、审批明确、发布可观测并支持回滚。

需要区分：
- **Continuous Delivery**：制品可随时发布，生产部署通常仍需批准。
- **Continuous Deployment**：符合规则的变更可自动进生产。
企业流程按风险和治理选择，不因工具允许自动部署就默认启用。

## 典型流水线阶段

1. 触发：PR、合并、标签、计划任务或受控手动触发。
2. 验证：格式、lint、静态分析、单元/集成/安全测试。
3. 构建：生成二进制、容器或包，固定依赖和工具版本。
4. 检查：漏洞/许可证、制品元数据、测试结果与策略门槛。
5. 发布：将不可变制品推至可信 registry/artifact store，并记录 digest 与源 commit。
6. 部署：按环境限制分阶段部署；执行健康检查、迁移和观测。
7. 验收/回滚：确认指标与业务 smoke test；异常时切回已验证制品或执行补偿。

同一制品应从测试晋级到预发布和生产，避免每个环境重新构建产生差异。部署记录关联源代码 SHA、制品 digest、配置/迁移版本、工作流运行、审批人和目标环境。

## 流水线定义与权限

YAML workflow 定义触发器、job、step、runner、依赖关系和权限。仔细审查触发条件，尤其 PR、fork、标签和手动输入。不要在不可信 PR 代码上暴露生产 secrets 或写权限；特权触发器（如从目标仓库上下文运行外部贡献内容）需专门威胁评估。

为工作流和 job 设置最小权限 token；只给需要的 contents/packages/deploy 等 scope。第三方 Actions/插件按来源审查并优先固定到完整 commit SHA；保持版本更新并有审计。Runner 使用隔离/短生命周期环境，清理 workspace/cache，避免不同信任级别任务共享残留凭证。

## Secrets与身份

不把长期生产凭证写入 workflow YAML、日志、镜像或 artifact。优先使用短期 OIDC/workload identity 与云端短时令牌，限制 repo、branch、environment、audience 和角色。若平台不支持，使用最小权限、可轮换 secret，并限制可读取的 job 和环境。

Secrets masking 不是防止泄露的充分措施：脚本可编码、截断、网络外传或打印 secret 派生值。对日志、测试输出和工具执行权限做限制；外部 PR job 不应读取部署秘密。凭证泄露按轮换/事件响应处理。

## 环境与审批

开发、测试、预发布和生产环境使用独立身份、资源与 secrets。生产部署可要求受保护分支、人工环境审批、变更窗口、合规检查或外部保护规则。审批绑定具体 commit 与制品，不能只批准一个可变 tag。部署后验证健康，审批失败或超时则不自动继续。

配置漂移和 secret 变更也会影响部署，需要有版本、审批与审计。流水线不得在权限失败时自动换成管理员凭证或跳过测试。

## 制品、供应链与可复现性

依赖锁文件和固定工具版本，减少浮动版本。构建产物使用不可变版本/ digest，记录来源、构建环境、依赖清单和 provenance/签名（如组织平台支持）。Artifact 保留期、访问权限和下载凭证纳入数据治理。镜像漏洞修复要重建并重新验证，而不是直接修改线上容器。

缓存仅作为性能优化，不可包含秘密或跨信任边界共享不可信内容。来自 fork/PR 的缓存可能被投毒，缓存 key 和写入权限应隔离。部署脚本与数据库 migration 也需审查和回滚/补偿方案。

## 案例：FastAPI服务发布

PR 流水线执行 lint、单元测试和构建；无生产权限的隔离 runner 生成容器并扫描。合并到受保护主分支后，发布不可变 digest。预发布部署使用只对该环境授权的身份，进行 schema smoke test 与健康检查。生产 workflow 仅允许受保护分支触发，使用短期云身份，环境审批绑定 commit/digest。部署失败则停止扩散并按回滚手册处理；成功后监控错误率和延迟。

该流程不在 CI 打印数据库密码，PR 检查不访问生产数据，镜像不是到生产前再临时重建。具体工具配置应按平台支持与企业安全要求验证。

## 常见故障

- **PR job 获取了生产 secret**：检查触发上下文、fork 策略、environment、job 权限和复用 workflow。
- **Actions/插件供应链风险**：审查来源/权限/版本，固定 SHA、更新依赖并扫描 workflow。
- **“测试通过”但部署错误**：核验部署使用的 artifact digest、环境配置、schema 和迁移版本。
- **跨环境行为不同**：比较配置版本和运行时依赖；同一制品晋级，避免现场重建。
- **流水线可重复触发部署**：部署需幂等/锁/并发控制，使用明确批准的 release ID。
- **构建缓存污染**：隔离信任级别，检查缓存写读者、key 和包含内容。
- **回滚失败**：确认上个制品、DB migration 兼容性、配置和数据补偿路径；演练回滚。
- **Runner 残留凭证**：使用 ephemeral runner，限制 workspace/cache，作业后销毁环境。

## 练习与参考答案

**练习：**一个工作流在任意 pull_request 上构建并运行脚本，同时 job 拥有生产部署 token。仓库设了 secret masking。是否安全？

**参考答案：**不安全。PR 代码可控制被执行脚本，可能读取或外传凭证；masking 只影响常见日志展示，不阻止网络外传。将测试 job 与部署 job 分离：PR 测试无生产权限；部署只由受保护分支/批准环境触发，使用短期、最小权限身份和固定制品。审查 trigger、token permissions、复用 workflows、runner 和缓存，轮换已暴露 token 并按事件流程评估。

## 验收标准

- CI 验证和 CD 部署阶段职责、触发条件及信任级别清楚。
- 不可信 PR/外部代码无法读取生产凭证或获得写权限。
- workflow/action 权限最小，第三方依赖经审查并可追踪。
- 使用同一不可变制品晋级，部署关联源 SHA、digest、环境和审批。
- secrets 有最小权限/短期凭证策略；日志、缓存、runner 有隔离。
- 生产有健康验证、并发控制、回滚/补偿和运行监控。
- 本文未实际运行流水线。

## 参考资料

- GitHub Docs, Secure use reference：https://docs.github.com/en/actions/reference/security/secure-use
- GitHub Docs, Deployment environments：https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments
- Docker Docs, Build attestations：https://docs.docker.com/build/metadata/attestations/
- CI平台、权限字段、OIDC与审批机制随版本变化；核对当前官方文档和组织供应链政策。
