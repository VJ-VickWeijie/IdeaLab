# OPS-02｜Docker镜像

> 前置：Linux基础、应用依赖与容器概念。目标：理解镜像层与构建上下文，编写可维护、可复现、最小权限的 Docker image，并排查构建和启动问题。本文示例未构建。

## Image与Container

Docker image 是包含应用及运行依赖的只读模板，通常由多层组成；container 是基于镜像运行的隔离进程及其可写层、网络和挂载。容器重建后可写层可能消失，因此持久数据应放到 volume 或外部存储，不把容器层当数据库备份。

Dockerfile 描述构建步骤。构建上下文是发送给 builder 的文件集合，可能包含仓库中未注意到的文件。使用 .dockerignore 排除 .git、虚拟环境、构建产物、秘密、测试大文件等，降低构建成本和意外泄露。

## Dockerfile常见指令

- FROM：选择基础镜像和平台/版本。
- WORKDIR：设置应用工作目录。
- COPY：从构建上下文复制文件；优先明确复制需要的文件。
- RUN：构建时执行安装/编译；会形成镜像层，减少不必要缓存失效。
- ENV：设置运行环境变量；不应用于写入秘密。
- USER：指定运行用户，服务通常使用非 root 用户。
- EXPOSE：文档化容器监听端口，不自动发布到宿主机。
- CMD/ENTRYPOINT：定义默认启动命令和参数。
- HEALTHCHECK：声明健康检查（若镜像/平台使用），需匹配应用真实健康语义。

构建时的依赖安装要锁定版本和校验来源；避免在镜像里保留包管理器缓存、编译工具和临时文件，除非运行所需。COPY 顺序应利于依赖缓存，但不能把缓存优化放在正确性/秘密保护之前。

## 多阶段构建与基础镜像

多阶段构建用一个阶段编译/准备产物，再将最小必要内容复制到运行阶段，可减少最终镜像中编译器和开发依赖。是否采用 distroless、slim 或完整基础镜像要评估运行库、排障能力、攻击面、证书和时区等需求。

使用明确版本或 digest 便于复现与审计；仅用 latest 会让重建行为随时变化。基础镜像需要安全更新和漏洞扫描策略。digest 固定可以复现内容，但仍需制定升级流程，避免长期停留在有漏洞版本。不同平台的 CPU architecture、libc 和 ABI 也可能影响兼容性。

## 构建上下文与缓存

构建上下文可能把意外文件上传给远程 builder 或 build service。使用最小构建目录及 .dockerignore。Dockerfile 修改或依赖文件变化会影响后续 layer cache；合理安排 COPY/RUN 次序可复用稳定依赖层。构建缓存不可作为唯一制品或秘密存储。

不要将凭证用 ARG/ENV 或复制进镜像，因为它们可能出现在 image history、layer、provenance 或镜像扫描结果中。需访问私有包时使用受支持的 BuildKit secret mount 或外部凭证机制，并保证秘密不留在最终层和日志中。

## Tag、digest与镜像供应链

Tag 是可变名称，可能指向不同镜像；digest 对应内容摘要，适合部署锁定。记录镜像来源、构建 SHA、基础镜像 digest、依赖清单、构建器版本和扫描结果。生产部署遵循可信 registry、最小拉取权限、签名/来源证明（若组织使用）、漏洞处理和回滚政策。

扫描结果不是绝对安全证明；还要检查依赖维护状态、许可证、镜像配置、运行权限、暴露端口和 secret 处理。只拉取可信 publisher 的镜像不代表无需验证。

## 示例Dockerfile

以下仅为格式示意，基础镜像、依赖命令和运行入口需按应用调整；未构建：

~~~dockerfile
FROM python:3.12-slim AS runtime
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY src/ ./src/
RUN useradd --system --uid 10001 appuser
USER 10001
CMD ["python", "-m", "src.server"]
~~~

这个示例为简化说明而省略了依赖锁定、构建阶段优化、漏洞扫描、目录权限校验和 health check；不能原样当作生产模板。

## 企业案例：FastAPI内部服务

团队为内部采购 API 制作镜像。构建只包含 pyproject/锁文件、src 和必要静态资源；.dockerignore 排除 .git、.venv、测试报告和 .env。构建从固定基础镜像版本开始，在 CI 中生成带 commit SHA 的标签并扫描漏洞。运行时以非 root 用户启动，只读根文件系统（若应用兼容），日志输出到标准输出；凭证由运行环境通过 secret 管理注入，不写入 image。

部署前测试目标 architecture、证书、健康检查和持久化目录权限。基于同一 commit 重建并比对 provenance，失败可回滚上一已批准 digest。示例未构建或部署该服务。

## 常见问题

- **COPY 找不到文件**：确认构建上下文路径与 Dockerfile 路径，检查 .dockerignore。
- **构建上下文过大**：排除 .git、依赖缓存、数据、虚拟环境和秘密；检查实际 context。
- **依赖安装慢/缓存失效**：让锁文件变更才重建依赖层，避免牺牲锁定和可复现性。
- **容器启动时报 exec format error**：检查目标 architecture、镜像平台和二进制 ABI。
- **容器内 Permission denied**：核对 USER、文件属主、volume UID/GID、挂载只读和安全策略。
- **镜像含秘密**：检查 Dockerfile、layer/history、构建日志、制品/provenance；若泄露需立即轮换凭证并按事件流程处理。
- **镜像过大**：检查基础镜像、多阶段构建、编译缓存、依赖和文件复制范围。

## 练习与参考答案

**练习：**开发人员在 Dockerfile 中用 ARG API_TOKEN 安装私有包，后续又删掉该 ARG。能否认为秘密已从镜像移除？

**参考答案：**不能。构建参数可能进入历史、日志、层或 provenance；删除后续 Dockerfile 行不会保证旧 layer 消失。立即撤销/轮换 token，检查镜像层、缓存、日志和 registry，按泄露事件流程处置。改用支持的 secret mount/安全凭证机制，确保秘密不写入输出层，并清理受影响的缓存和制品。验证构建脚本不会打印凭证。

## 验收标准

- 能区分镜像只读层、容器可写层和持久化卷。
- 理解构建上下文、.dockerignore、layer/cache 与多阶段构建。
- 生产镜像版本、架构、来源和 digest 可追踪并有升级扫描流程。
- 运行用户非 root、权限最小化；secret 不写入 ARG/ENV/layers。
- 能排查构建路径、权限、架构、依赖和镜像体积问题。
- 示例注明未构建，未宣称可直接生产使用。

## 参考资料

- Docker Docs, Building best practices：https://docs.docker.com/build/building/best-practices/
- Docker Docs, Dockerfile reference：https://docs.docker.com/reference/dockerfile/
- Docker Docs, Build secrets：https://docs.docker.com/build/building/secrets/
- Docker/BuildKit 行为和安全机制随版本变化；使用前核对当前官方文档及组织镜像供应链政策。
