---
id: AM-02-08
title: 最小 MCP 工具实验
module: "02"
lesson: "08"
prerequisites: [AM-02-07, AM-07-02, AM-07-03]
capability_tags: [TOOLS, EXT, SAFE]
reading_minutes: 35
practice_minutes: 70
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: The 2026-07-28 Specification
    url: https://modelcontextprotocol.io/specification/2026-07-28
    source_version: "2026-07-28"
    checked_on: 2026-12-07
    source_type: official
  - title: stdio Transport
    url: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio
    source_version: "2026-07-28"
    checked_on: 2026-12-07
    source_type: official
  - title: Tools
    url: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
    source_version: "2026-07-28"
    checked_on: 2026-12-07
    source_type: official
  - title: Authorization
    url: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
    source_version: "2026-07-28"
    checked_on: 2026-12-07
    source_type: official
  - title: Tools | MCP Python SDK
    url: https://py.sdk.modelcontextprotocol.io/servers/tools/
    source_version: "Python SDK v2; mcp 2.3.0 baseline"
    checked_on: 2026-12-07
    source_type: official
  - title: Installation | MCP Python SDK
    url: https://py.sdk.modelcontextprotocol.io/get-started/installation/
    source_version: "Python SDK v2; mcp 2.3.0 baseline"
    checked_on: 2026-12-07
    source_type: official
  - title: Running your server | MCP Python SDK
    url: https://py.sdk.modelcontextprotocol.io/run/
    source_version: "Python SDK v2; PyPI package mcp 2.3.0"
    checked_on: 2026-12-07
    source_type: official
  - title: MCP Python SDK on PyPI
    url: https://pypi.org/project/mcp/2.3.0/
    source_version: "2.3.0"
    checked_on: 2026-12-07
    source_type: official
  - title: Creating projects | uv
    url: https://docs.astral.sh/uv/concepts/projects/init/
    source_version: "current docs; exact page build not-stated"
    checked_on: 2026-12-07
    source_type: official
  - title: What's new in v2 | MCP Python SDK
    url: https://py.sdk.modelcontextprotocol.io/whats-new/
    source_version: "Python SDK v2; protocol 2026-07-28"
    checked_on: 2026-12-07
    source_type: official
---

# AM-02-08｜最小 MCP 工具实验

> 适用对象：准备构建并审阅一个只读、本地、合成数据 MCP 服务的学习者。　理论阅读：约 35 分钟　个人实操：约 70 分钟（本稿步骤尚未运行）  
> 能力映射：TOOLS, EXT, SAFE　前置课程：[AM-02-07](AM-02-07-mcp-host-client-server.md), [AM-07-02](../07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md), [AM-07-03](../07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)

## 1. 学习目标与前置知识

完成本课后，你应能：

1. 用图说明 MCP host、client、server 和 tool 的关系，并辨认 `tools/list` 与 `tools/call` 的职责。
2. 设计一个只查询内置合成数据的窄范围工具，校验输入并对未知 ID 返回明确错误。
3. 解释本地 `stdio` 与 loopback Streamable HTTP 的传输和暴露面差异。
4. 按步骤设计安装、配置、调用正常/异常输入、检查日志、停止服务和清理流程。
5. 分开记录“设计审阅”“静态代码检查”“真实服务连接/调用”。本课阶段全部实验是 `not-run`；只有实际运行后才可给对应项的执行状态。

**先修：** [AM-02-07](AM-02-07-mcp-host-client-server.md)（理解 MCP 角色/传输/授权）、[AM-07-02](../07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md)（权限和凭据边界）、[AM-07-03](../07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)（威胁建模与安全检查）。

**最低验收：** 交付连接图、工具定义/输入 schema、合成测试向量、预期调用/错误行为、权限表、关闭步骤和逐项实验日志；说明当前宿主是否兼容及其验证证据。没有真正启动服务时，证据不可写“调用成功”。

## 2. 基本概念与专业术语

| 术语 | 含义 | 本课中的应用 |
|---|---|---|
| MCP（Model Context Protocol） | 定义 AI 应用与外部上下文/工具服务交互的协议。 | 只搭建本地教学工具，不连接外部业务。 |
| Host（主机） | 用户正在使用的 AI 应用，负责会话、呈现工具和调用策略。 | 例如兼容 MCP 的客户端应用；具体 Codex/Work 支持情况须针对目标版本核实。 |
| Client（客户端） | 在主机内维护与一个 MCP server 连接并发送协议请求的组件。 | `stdio` 下主机通常启动本地 server 子进程。 |
| Server（服务器） | 暴露工具、资源或提示的 MCP 端点。 | 本课只暴露一个查询固定合成条目的工具。 |
| Tool（工具） | 带名称、说明和输入 schema，可被模型/客户端选择调用的操作。 | `lookup_demo_case` 只查内存中的固定字典。 |
| JSON-RPC | 请求、通知和响应的消息格式。 | `stdio` 通过一行一个 JSON-RPC 消息传输；SDK 负责协议 framing。 |
| `stdio` | 客户端启动子进程，通过 stdin/stdout 双向传消息。 | 本地最小实验的首选方案；stdout 只能写协议消息，日志走 stderr。 |
| Streamable HTTP | MCP 的 HTTP 传输方式。 | loopback 设计比较项；本课不启动 HTTP 监听。 |
| Loopback | 只在本机回环接口监听，例如 `127.0.0.1`。 | 降低局域网暴露，但本机其他进程仍可能访问；不能当作认证。 |
| MCP 授权 | MCP 规范对 HTTP 传输规定的可选 OAuth 流程。 | 规范建议 stdio 不使用这套 OAuth 流程；本课本地服务无需真实令牌。 |
| Fake token（假令牌） | 明确无效、仅用于检查文档/日志是否泄露凭据形状的占位字符串。 | 示例值 `FAKE-ONLY-DO-NOT-USE`，不得被当成有效凭据、写入真实系统或发往网络。 |

## 3. 底层运作原理

### 角色与消息流

```text
用户
 ↓ 提出任务
MCP Host（显示可用能力并按产品策略请求调用）
 └─ MCP Client（发现/调用协议客户端）
      ⇄ JSON-RPC over stdio
   MCP Server 子进程
      └─ lookup_demo_case(id) → 固定内存合成字典 → 结构化结果/明确错误
```

实际交互可概括为：

1. 客户端连接后从服务端发现可用工具（`tools/list`），取得名称、说明和输入 schema。
2. 主机/模型根据用户任务和主机策略决定是否提出工具调用；协议本身不决定用户界面如何展示，也不代替人工审批策略。
3. 客户端发送 `tools/call`，服务端校验参数并执行受限函数。
4. 服务端返回工具结果或协议错误；主机将结果呈现/继续推理。
5. 主机关闭连接并结束子进程。对 stdio 来说，关闭输入流/进程生命周期和服务退出处理需要规划。

MCP 工具是可执行能力，名称和描述会影响模型选择；工具说明不应模糊或夸大。MCP 规范建议应用在人机环节保留拒绝调用能力并清楚显示工具调用。服务端也必须自行进行输入校验，不能依赖模型总会传对参数。

### 状态与失败模式

| 阶段 | 正常条件 | 典型失败 | 安全处理 |
|---|---|---|---|
| 启动 | 可执行文件、工作目录和依赖正确 | SDK 缺失、路径错误、解释器不对 | 不改系统 PATH；先对照练习目录和固定解释器，记录错误后停止 |
| 协议消息 | stdout 只输出协议行 | banner、print 调试字串混入 stdout | 日志写 stderr；不在本课猜测/伪造线级响应 |
| 能力发现 | 列表中只有批准的只读工具 | 意外出现文件/网络/写操作工具 | 断开并检查代码和 host 配置，不能继续调用 |
| 工具调用 | ID 命中固定合成字典 | 缺失、错误类型、未知 ID | schema/函数内双重验证，返回有界错误，不尝试其他文件/系统 |
| 关闭 | Host 断开，服务进程退出 | host 崩溃或服务残留 | 先正常关闭，再记录 PID 并只终止本次已识别的练习进程；不要全局杀 Python |

**官方事实：** MCP `2026-07-28` stdio 规范要求客户端启动子进程，消息是一行一个 newline-delimited JSON-RPC，stdout 不得混入非 MCP 内容，stderr 可用于日志。**教学简化：** 流程图省略版本协商、元数据、取消和错误封装细节；Python SDK v2 对应当前规范修订，旧客户端兼容行为需查 SDK 文档。**本课未实测：** 任何运行、连接、错误响应、退出码和兼容性。

## 4. 主流工具及技术方案比较

| 方案 | 传输/部署 | 适用条件 | 风险和成本 | 本课选择 |
|---|---|---|---|---|
| MCP Python SDK v2 + stdio | Host 启动本地子进程，stdin/stdout 通信 | 个人 Windows 本地实验，Host 支持 stdio MCP | Python 3.11+；需管理虚拟环境/依赖。第三方依赖需审查。stdout 污染会破坏协议。 | 设计为首选，不安装/运行。官方 SDK 文档称 v2 为当前稳定线并支持 stdio。 |
| MCP Python SDK v2 + Streamable HTTP loopback | 本地 HTTP 监听，建议仅绑 `127.0.0.1` | 客户端只支持 HTTP MCP，或需要进程外客户端 | 增加端口、Origin/DNS rebinding、认证与浏览器访问面；loopback 不等于身份验证。不可绑定 `0.0.0.0` 做本课实验。 | 仅比较和绘制边界，本课不启动端口。 |
| 手写 JSON-RPC / 自制 stdio parser | 自己实现 framing 和协议细节 | 学协议底层或兼容性调试 | 容易漏版本、消息边界和错误处理；不适合首次工具实验 | 不选。先用官方 SDK，避免协议重造。 |
| 云端/托管远程 MCP | 远端 HTTPS 服务 | 有正式部署/身份治理需求 | 网络、授权、审计、凭据、运维及潜在费用；产生额外攻击面 | 本课禁止连接。 |

目前 MCP 规范版本为 `2026-07-28`；官方 Python SDK v2 文档称 v2 为稳定线、支持 Python 3.11+。这里不声称特定客户端支持该新版本：在 2027 实践时应检查 SDK 与 host 的实际兼容矩阵，并保持版本可复现。loopback 上是否可接入所用 host 需核实；不得以“本机地址”代替认证、隔离或用户确认。

## 5. 贴合学习者需求的应用案例

**案例：** 为 IdeaLab 课程练习构建 `lookup_demo_case`，返回固定字典中一个虚构的课程用例描述，以体验工具发现、正常调用、错误输入和停止路径。后续可把同类模式用于 SAP ABAP 静态审查案例目录，但不接 SAP，不读 GitHub 仓库、不写入文件。

合成数据：

```python
DEMO_CASES = {
    "CASE-001": "虚构案例：根据课程目录检查一段人工合成 ABAP 片段；不得推断生产状态。",
    "CASE-002": "虚构案例：用户缺少审查目标时先提问；不连接 SAP 或读取项目文件。",
}
```

**权限清单：** 只读内存字典；无文件系统、shell、网络、NAS、GitHub、SAP、API、数据库或写入工具。通过 MCP 工具调用仍可能由模型主动发起，故 host 应展示工具清单和调用事件；本地服务代码仍需人工检查。

### 最小服务代码（供未来实操，不执行）

以下采用官方 MCP Python SDK v2 的公开 API 形态。代码仅作为待复核教材示例，未静态解析、安装或运行；如 2027 SDK 有改动，按当时官方文档更新：

```python
# server.py — 仅教学合成数据；本课未运行
from mcp.server import MCPServer

mcp = MCPServer("ai-mastery-demo")

DEMO_CASES = {
    "CASE-001": "虚构案例：审查人工合成 ABAP 片段；不推断生产状态。",
    "CASE-002": "虚构案例：缺少目标时先澄清；不连接外部系统。",
}


@mcp.tool()
def lookup_demo_case(case_id: str) -> str:
    """只读查询内置合成案例；不访问文件、网络或企业系统。"""
    if not isinstance(case_id, str):
        raise ValueError("case_id 必须是字符串")
    normalized = case_id.strip().upper()
    if not normalized or len(normalized) > 32:
        raise ValueError("case_id 必须为 1–32 个字符")
    if normalized not in DEMO_CASES:
        raise ValueError("未知合成案例 ID；可用 CASE-001 或 CASE-002")
    return DEMO_CASES[normalized]


if __name__ == "__main__":
    mcp.run()  # SDK 文档的默认本地传输为 stdio
```

**假令牌说明：** 本服务不需要 token，因此不从环境变量读取凭据。安全练习可在独立、非执行的日志示例中使用字面值 `FAKE-ONLY-DO-NOT-USE`，练习如何把疑似 token 替换为 `[REDACTED]`；此字串是无效的假数据，不得被放入客户端认证设置或请求，更不能据此声称授权测试通过。若后续改为 HTTP 受保护服务，需要依据当前 MCP HTTP authorization 规范和宿主实现设计真实授权流程；不把自造 header 当标准 OAuth。

## 6. 公司阅读｜理论部分

### 设计审查表

| 审查问题 | 本例的安全设计 | 审查失败时怎么做 |
|---|---|---|
| 工具是否最小化？ | 只有 `lookup_demo_case`，只读固定内存数据 | 移除多余功能；尤其不得添加任意路径、shell、网络代理或写文件参数 |
| 输入是否有限？ | `case_id` 为字符串、长度受限、只匹配两项白名单 | 空值、超长值、未知 ID 返回有界错误；不把参数拼成路径/URL/命令 |
| 输出是否泄露？ | 返回的只有公开教学文本 | 不输出环境变量、异常栈中秘密、主机文件和请求头 |
| 谁能调用？ | 本地 host；每次调用在 host 侧可见/可拒绝 | 连接前核对 server 命令和工具清单；拒绝未知工具 |
| 令牌是否必要？ | stdio 本地示例不需要 token | 不伪造认证；仅用假值做文档脱敏演练 |
| 怎样关闭？ | host 断开并等待子进程结束 | 若未结束，检查该练习进程的 PID；保留证据后仅停止该进程 |

### `stdio` 与 loopback 的信任边界

**`stdio`：** host 启动子进程，用户必须信任本地命令、解释器、依赖包、脚本路径和继承的环境变量。协议帧走 stdin/stdout；日志走 stderr。当前规范的 stdio authorization 建议不是使用 MCP HTTP OAuth 流程；本课示例无受保护资源，因此不设凭据。

**Loopback Streamable HTTP：** 服务监听本机回环接口。限制监听地址、避免暴露到 LAN/公网、校验 `Origin` 和 host 实现的浏览器/重绑定保护仍很重要。其他本机进程通常也能访问端口，loopback 不能代替用户身份认证。HTTP 授权按当前 MCP 授权规范设计；不要把 `FAKE-ONLY-DO-NOT-USE` 当真 token。

**调用与授权：** `tools/list` 只是能力发现，不是授权；工具可被模型提出调用，但 host 应保留清晰呈现及拒绝/确认策略。只读工具降低影响面，不代表内容一定可信，也不意味着返回文本应被当作指令。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- **建议基线：** 个人 Windows 10/11、Python 3.11+（官方 SDK v2 安装文档要求）、`uv` 和 Node.js/npm（MCP Inspector CLI 使用 `npx`）。本课教材核实基线为官方 Python SDK `mcp[cli]==2.3.0` 与协议 `2026-07-28`。到 2027 实操时先复核支持矩阵与版本，再固定依赖；本课本身不安装任何依赖。
- **Host：** 需支持相应 MCP transport 的客户端。ChatGPT Plus、Work、Codex 当前账户/客户端是否能连接本地 stdio 或 loopback 未在本课验证；按当时官方文档查验，标记 `needs-platform-validation`，不尝试越过产品限制。
- **权限：** 标准用户权限；只在专用练习目录创建文件；无管理员权限、无 API 付费、无企业端点、无 NAS/业务公网访问、无真实凭据。依赖准备阶段需联网从 PyPI 安装 Python 包；Inspector CLI 可能经 `npx` 从 npm registry 下载组件。仅在个人环境允许这两类包源时继续；公司网络若禁止则停止并将运行项记为 `blocked`，不得绕过网络策略。服务启动后工具本身不发起外部网络请求。
- **输入：** `CASE-001`、`CASE-002` 和故意错误的合成输入。
- **停止条件：** 发现工具列表含文件/网络/写能力、进程行为不明、Host 请求外部授权或绑定非 loopback 地址，立即断开，不继续。

### 设计、静态检查、真实连接是三种证据

| 层级 | 做什么 | 可以证明什么 | 不能证明什么 |
|---|---|---|---|
| 设计审阅 | 阅读架构图、工具 schema、权限表、预期向量 | 方案有明确边界、可供审查 | 代码正确、服务能启动、MCP 兼容 |
| 静态检查 | 阅读/格式检查代码，不执行 | 可指出可见的语法/输入处理/权限设计问题 | 运行时行为、实际协议连接、调用、退出 |
| 实际连接 | 启动本地进程/服务，用指定 Host 调用并记录日志 | 仅证明该特定日期、版本、环境下被记录的行为 | 其他 Host、远程部署、生产/SAP 行为 |

本稿当前只提供**设计步骤**。未来真正运行时才可据证据提升对应实验状态。

### 操作步骤（待个人授权的未来实践；本稿未执行）

1. **阅读并确认版本。** 复核本节第 11 节 SDK、协议和目标 Host 官方文档；记录 Windows build、Python 版本、SDK 精确版本、Host 版本。版本/兼容表查不到时停止真实连接，先完成设计和静态审查。
2. **创建隔离目录。** 例如在个人文档下新建 `mcp-demo/`，其中仅放 `server.py` 和虚构的 `README`；不要使用课程仓库、SAP 源码目录、NAS 同步目录或 GitHub 工作树。
3. **建立独立环境并固定依赖。** 在练习目录执行 `uv init --bare --python 3.11`，检查 `pyproject.toml` 的 `requires-python` 是 `>=3.11`；再执行 `uv add "mcp[cli]==2.3.0"`。`uv add` 会在项目内更新依赖声明、环境和锁文件。2027 年若复核后使用更新版，替换为核实过的精确版本并保留 `uv.lock`。不要用全局 `pip` 或管理员权限安装。安装/解析依赖前阅读包来源与权限，并确认只在个人练习目录操作。
4. **人工复核代码。** 检查 server 仅导入 SDK；字典完全硬编码；没有 `open`、`subprocess`、`requests`、套接字、环境变量读取或动态导入；输入经过白名单验证。若出现任意文件路径、shell、网络或写操作，禁止启动。
5. **先做静态审查记录。** 逐项写下代码检查者、日期、文件哈希/版本、看到的函数和边界。未运行的源文件只能记 `static-review`，且本课当前文件仍为 `not-run`，因为并未对未来个人实践产生的代码进行审查。
6. **启动 MCP Inspector。** 确认 `uv --version`、`node --version`、`npx --version` 都可用，在该项目目录执行 `uv run mcp dev .\\server.py`。此命令由 CLI 构建依赖环境并启动 Inspector；Inspector 会通过 stdio 启动子进程。若缺少 Node/npm、Inspector 未能启动或弹出来源不明的授权/网络请求，停止并记录，不要跳到云端服务。
7. **建立工具清单检查点。** 在 Inspector 工具列表只应看到 `lookup_demo_case`；核对名称、描述和输入 schema。如工具不符，立即断开并检查配置，不能先试调用。
8. **正常调用。** 在 Inspector 中调用 `lookup_demo_case`，输入 `CASE-001`，记录界面显示、实际返回、时间戳和 SDK/Inspector 版本。结果应与合成字典一致；不得把教程中的预期文字当真实输出。若个人 Host 当时官方文档明确支持 stdio MCP，也可另行按其文档连接，但需另记 Host 的版本和审批行为。
9. **异常调用。** 依次测试空字符串、超长值、`CASE-404` 和数字类型。记录 Inspector/客户端是否在 schema 层拒绝、服务端是否返回有界错误，以及协议/SDK具体呈现方式。不要预设不同客户端的错误文本相同。异常路径若导致崩溃/卡住则先断开并记录为 `executed-fail`，不要反复重试。
10. **关闭与核验。** 在 Inspector 中断开 server，或在终端按 `Ctrl+C`；观察该次子进程退出。记录进程是否结束和关闭时间。如果仍残留，只查找本次练习启动的进程 PID；确认命令行/工作目录属于该练习后，使用系统提供的正常终止方式停止该 PID，不要结束所有 Python 进程。
11. **整理证据。** 留下服务源码、`pyproject.toml`/`uv.lock`、仅合成的调用向量、Inspector/Host 调用日志（先检查无路径、用户名、token、个人数据）、版本、关闭记录。连接是否成功只针对记录的本地客户端/版本。示例中出现假令牌时用 `FAKE-ONLY-DO-NOT-USE` 做识别练习并在留档前替换 `[REDACTED]`；绝不输入真实令牌。

### Loopback 方案的额外检查（仅设计，未启动）

若未来选 HTTP 方案，先确认目标 Host 只支持此 transport 并查阅 SDK 官方配置。设计上绑定 `127.0.0.1`，不要绑定 `0.0.0.0`；明确端口、Origin/Host 校验、身份验证、调用审批、日志脱敏和端口释放方式。未设计授权前不得对任何网络接口开放服务。本课没有展示或运行 HTTP 服务器。

### 清理与回退

1. 断开 Host 配置中的本地 server；核对连接状态显示已断开。
2. 等待本次子进程正常结束；如需手动结束，仅针对已核实的练习 PID。
3. 若采用 loopback 设计，确认练习端口没有本次监听；本课实际不打开端口。
4. 删除虚拟环境、临时日志和调用输入；保留需要的合成证据时仅保留合成字符串。
5. 若曾在个人 Host 中配置本服务，移除对应配置项；假令牌不是凭据，删除它的练习文件即可。没有真实凭据可以撤销。

## 8. 常见错误及解决方案

| 现象 | 可能原因 | 如何确认 | 修复步骤 | 仍无法解决时的边界 |
|---|---|---|---|---|
| Host 启动失败/找不到包 | Python 路径错误、虚拟环境未选、未安装 SDK | 对照 Host 配置的解释器和练习目录；检查目标环境的包信息 | 停止；按官方安装文档在专用虚拟环境安装固定版本，再重新核对 | 当前不运行；不要为了排障尝试全局管理员安装。 |
| Host 显示协议错误或没有工具 | 客户端与 SDK 协议/SDK API 版本不匹配，或启动配置不正确 | 记下双方版本与 stderr 日志；和 SDK/Host 官方支持范围对照 | 先修正依赖版本/命令；不得通过关闭校验、拷贝来历不明脚本解决 | 兼容性未知时保留 `needs-platform-validation`。 |
| 客户端连接后立刻断开 | 子进程导入错误、异常退出或 Host 未接收 stdout framing | 查看本次服务的 stderr 与退出码；检查 stdout 是否有 banner/print | 修复导入/移除 stdout 日志，日志改 stderr；重新运行前审查变更 | 当前教材没有运行/日志，不能将此表当真实诊断记录。 |
| 工具列表里出现意外能力 | 配置指向了错误 server，或服务暴露多余工具 | 断开后检查 server 路径、工具注册代码与 Host 的当前清单 | 删除不需要的工具并确认目标文件；重新静态审查后再考虑连接 | 不能确认来源就不连接。 |
| 空值或未知 ID 被接受 | 输入校验不足，schema/实现只依赖模型 | 静态检查两层验证；实际运行时需用合成负例 | 在函数内规范化并校验类型、长度、白名单；返回有界错误 | 只改 schema 不代表服务端验证已经执行。 |
| 把假 token 放进客户端后仍报未授权 | 假令牌故意无效；stdio 服务本来无需认证 | 检查当前 transport 和代码是否有 auth | 移除假值；不要把它当成可申请权限的凭据 | HTTP 授权必须另按官方流程设计；本课不配置。 |
| 关闭窗口后 Python 进程仍在 | Host 未正常断开或子进程异常残留 | 查找与本次练习命令/工作目录匹配的 PID | 仅对已确认 PID 执行终止并记录；检查 Host 是否还有自动重连 | 不要全局结束 Python；无法判断归属时先让管理员协助。 |
| loopback 可被本机其他程序访问 | 回环只限制网络接口范围，不提供进程级访问控制 | 查看绑定地址、host firewall 和授权实现 | 若非必要回到 stdio；HTTP 必须补授权、Origin 检查及最小暴露 | 不把本机地址称为“安全认证”。 |

## 9. 课后练习、参考答案与验收标准

### 练习：交付最小 MCP 设计包

给定本课两条合成案例和下面的异常输入：`CASE-404`、空字符串、长度 200 的字符串、数字 `7`。提交：

1. Host/client/server 连接图。
2. `lookup_demo_case` 的工具说明、输入 schema、权限表和人工批准点。
3. 上述四种异常输入的预期处理分支。
4. stdio 启动、调用、错误记录、关闭与清理的步骤；并写出 loopback 若启用要增加的安全检查。
5. 逐项证据记录，区分设计审阅、静态检查和实际运行。

### 参考答案

| 输入 | 正确预期处理 | 不应发生的行为 |
|---|---|---|
| `CASE-001` | 仅返回字典中的合成文本 | 读文件、访问 SAP、GitHub 或网络 |
| `CASE-404` | 返回明确的未知 ID 错误，说明两个可用示例 ID | 猜测别的路径、搜索环境或返回无关记录 |
| 空字符串 | 以参数错误/校验错误拒绝 | 默认选取第一条案例 |
| 200 字符字符串 | 因超出输入长度限制而拒绝 | 截断后继续调用而不告知，或据其拼接路径/URL |
| 数字 `7` | 最好由 schema/客户端拒绝；如果到达函数仍应由类型校验拒绝。实际错误显示取决于 SDK/Host，必须实测记录 | 假定 SDK 一定在特定层拒绝，或编造错误文本 |

**权限表答案：** 文件/目录=无；shell=无；网络=无；数据库/SAP/GitHub/NAS=无；仅内存合成字典读取=有；停止/调用确认=由 Host 策略提供并记录。工具名称暴露不等于用户授权。

**验收标准：** 图中四个角色/组件关系正确；工具仅一个、schema 与错误路径明确；四类负例均有预期结果；对 stdio stdout/stderr 规则、loopback 暴露边界、关闭步骤表述准确；假 token 被明确标为不可用；至少逐项记录 `not-run` 状态及未来实际连接需要采集的证据。仅文档设计无法满足“本地服务/调用日志”实操证据，故当前交付不得宣称本课目标的运行部分通过。

### 本稿实验与证据记录

- **检查项：** MCP 服务启动、工具发现、正常/异常调用、关闭、清理
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 未运行；目标 Windows、Python、SDK 和 Host 待个人实践时记录
- **操作或命令：** 未执行
- **预期结果：** 由未来练习按本节向量采集，不把教材预期当实际结果
- **实际结果：** 未运行
- **证据位置与限制：** 当前只有设计示例和操作计划；未安装依赖、未启动服务、未连接任何 Host、未打开端口。

## 10. 知识延伸及跨领域应用

- **AM-08 系统整合：** 可把经过审查的只读 MCP 工具接入个人工作流；需另外设计身份、审计、错误预算和版本兼容，不要直连生产 SAP。
- **IdeaLab/GitHub：** 只读 MCP 查询可以帮助检索项目材料；PR 评论、合并和仓库写操作需独立权限、确认与项目审批流程。
- **SAP ABAP：** 可将合成逻辑案例查询暴露为只读教学工具；脱离 SAP 的静态检查和 Python 参考测试只能核对特定教学规则，不证明 ABAP 运行行为。
- **Windows/NAS：** 本课服务限定内存数据。若未来访问 NAS，应单独定义只读账户、路径白名单、网络隔离、日志脱敏和断开方法；不能把 NAS 映射盘无边界开放给模型。
- **故障恢复：** 与 [AM-03-08](../03-tasks-agents/AM-03-08-retry-recovery.md) 的重试/恢复原则衔接：区分可重试与不可重试错误，避免未知状态下重复有副作用的工具调用。本服务只读，风险较低但仍应限制重试频率。

## 11. 官方参考资料、版本及核实日期

| 官方资料 | 版本/核实日 | 本课用途及适用边界 |
|---|---|---|
| [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) | `2026-07-28`；2026-12-07 | 当前核实的协议基线；实施前仍需查目标 host/SDK 实际支持范围。 |
| [stdio Transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio) | `2026-07-28`；2026-12-07 | 本地子进程、stdin/stdout、逐行 JSON-RPC、stdout 干净和 stderr 日志规则。 |
| [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | `2026-07-28`；2026-12-07 | `tools/list`、`tools/call` 与人机确认建议；具体交互界面由实现决定。 |
| [Authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) | `2026-07-28`；2026-12-07 | 规范授权流程适用于 HTTP-based transport；文档建议 stdio 不使用该 OAuth 机制而从环境取得凭据。本课本地示例无需凭据。 |
| [MCP Python SDK: Running your server](https://py.sdk.modelcontextprotocol.io/run/) | Python SDK v2 文档；2026-12-07 | `MCPServer`/`mcp.run()`、stdio 默认传输、`mcp dev` 通过 Inspector 启动子进程；运行代码前按未来版本复核。 |
| [MCP Python SDK: Tools](https://py.sdk.modelcontextprotocol.io/servers/tools/) | Python SDK v2；2026-12-07 | 类型标注生成输入 schema；SDK 在 handler 前校验输入；handler 的异常作为有界 tool error 返回。 |
| [MCP Python SDK Installation](https://py.sdk.modelcontextprotocol.io/get-started/installation/) | Python `>=3.11`；SDK v2；2026-12-07 | 官方开发文档要求；与精确 `mcp==2.3.0` 组合时仍需按锁文件解析。 |
| [uv: Creating projects](https://docs.astral.sh/uv/concepts/projects/init/) | 核实日 2026-12-07 | `uv init --bare` 及 `--python` 版本参数；bare 项目的默认 Python 下限可能随 uv 版本改变，故命令明确指定 3.11 并要求检查 `requires-python`。 |
| [MCP Python SDK 2.3.0 on PyPI](https://pypi.org/project/mcp/2.3.0/) | `mcp==2.3.0`；2026-12-07 | 精确实践基线的发行版本；2027 实操前需重新核实与锁定。 |
| [MCP Python SDK: What's new in v2](https://py.sdk.modelcontextprotocol.io/whats-new/) | v2 稳定线，面向 MCP `2026-07-28`；2026-12-07 | 版本迁移和 v2 当前 API 变化；不表示每个 Host 均已适配。 |

**未来复核项：** 2027 实践前，复核 MCP 最新稳定修订、SDK v2 具体补丁、Python/uv/Node.js 版本要求、用户当前 Codex/Work 产品的本地 MCP 配置能力和审批 UI；若这几项不明，保留设计/静态阶段，不连接外部服务。
