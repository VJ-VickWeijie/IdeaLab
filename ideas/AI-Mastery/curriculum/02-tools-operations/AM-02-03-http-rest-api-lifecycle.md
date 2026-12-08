---
id: AM-02-03
title: HTTP、REST 与 API 生命周期
module: "02"
lesson: "03"
prerequisites: [AM-02-02, AM-07-01]
capability_tags: [TOOLS, EXT, SAFE]
reading_minutes: 30
practice_minutes: 50
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: RFC 9110 — HTTP Semantics
    url: https://www.rfc-editor.org/rfc/rfc9110.html
    source_version: "RFC 9110, June 2022"
    checked_on: 2026-12-07
    source_type: official
  - title: OpenAI API rate limits
    url: https://developers.openai.com/api/docs/guides/rate-limits
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: OpenAI API overview
    url: https://developers.openai.com/api/reference/overview/
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
---

# AM-02-03｜HTTP、REST 与 API 生命周期

> 适用对象：需要理解应用如何安全调用服务的 AI 工具使用者　理论阅读：约 30 分钟　个人实操：约 50 分钟
> 能力映射：TOOLS、EXT、SAFE　前置课程：[AM-02-02](AM-02-02-windows-cli.md)、[AM-07-01](../07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)

## 1. 学习目标与前置知识

完成本课后，你应能：

1. 从 URL、method、headers、body 识别一次 HTTP request 的输入，并从 status、headers、body 解读 response。
2. 区分 GET 查询与 POST 提交的常见语义，解释 2xx、3xx、4xx、5xx 状态码类别以及常见代码。
3. 对 transient error 设计有上限、遵循 `Retry-After` 的重试策略，并说明为什么不能盲目重发非幂等 POST。
4. 使用 Windows 本机 mock endpoint 描述一次 GET 和一次 POST，不访问企业或公网端点。

前置课程为 [AM-02-02](AM-02-02-windows-cli.md)（CLI 与命令边界）和 [AM-07-01](../07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)（最小权限）。需要 Windows 10/11、PowerShell 5.1+ 或 PowerShell 7、Python 3（标准库即可）；不需 API 账号、密钥、安装依赖或公网连接。若不熟悉 HTTP，可先阅读第 2 节术语。

## 2. 基本概念与专业术语

- **HTTP（Hypertext Transfer Protocol）**：客户端和服务器交换 request/response 的应用层协议。HTTP 本身不保证业务事务成功。
- **API（Application Programming Interface）**：软件暴露给调用者的契约；HTTP API 以 URL、方法、请求/响应格式和错误约定表达契约。
- **REST（Representational State Transfer）**：一种架构风格，不是 HTTP 的同义词，也不是某个固定 JSON 格式。实践中常见“REST-like”服务以资源 URI 与 HTTP 方法表达操作。
- **Endpoint**：服务的一个可调用 URL。教学练习固定为 `http://127.0.0.1:8765`，只指本机 loopback。
- **Method**：请求动作语义。GET 通常读取；POST 通常提交数据或触发处理。方法名并不能代替服务契约。
- **Header**：请求或响应元数据，如 `Content-Type`、`Accept`、`Retry-After`。**Body** 是承载 JSON 等表示数据的主体。
- **Status code**：三位数字结果。RFC 9110 将其分为 1xx 信息、2xx 成功、3xx 重定向、4xx 客户端错误、5xx 服务端错误。
- **Idempotent（幂等）**：相同请求重复执行时，服务器上的“预期效果”与执行一次相同。GET、PUT、DELETE 按 HTTP 定义具备幂等语义；POST 默认不应假定幂等。
- **Rate limit（速率限制）**：服务在一定时间窗口内限制请求数、token 数或其他资源的机制；429 常表示请求过快，但具体错误类别应看 API 响应体/文档。
- **Retry-After**：服务器建议客户端等待多久后重试的响应头；可表示秒数或 HTTP 日期。
- **Lifecycle**：准备请求 → 认证（如需要）→ 发送 → 接收 → 检查状态/格式 → 记录安全的诊断信息 → 有条件重试或结束。

REST 约束与实际 HTTP 服务并非一回事。课程不要求把任意 JSON over HTTP 称为“严格 REST”。

## 3. 底层运作原理

### 一次请求的输入与输出

```text
调用者输入
  method + URL + headers + 可选 body + timeout
        ↓ DNS/TCP/TLS（本课 loopback mock 不出本机）
  服务端路由 → 校验 → 业务处理
        ↓
  status + response headers + 可选 body
        ↓
调用者检查状态、解析格式、做下一步或停止
```

从概念上看，客户端把 method、target URI、headers 和可选内容交给 HTTP 栈；服务器把请求路由到 handler，校验并执行后返回状态与表示。真实网络还包含 DNS、代理、TLS、超时、连接中断等层；loopback 练习只覆盖 HTTP request/response 和应用逻辑，不覆盖公网 TLS、企业代理或服务可用性。

状态码只表达协议层结果类别，不能单独证明业务效果。例如 POST 返回 202 可能表示已接受异步处理，不表示后续工作完成。客户端必须同时检查 response body 的结构及服务契约。

### 重试、重复提交与失败模式

常见失败分为：

1. **请求构造错误**：URL、JSON、Content-Type 不符，通常修正输入，不应原样重试。
2. **认证/授权拒绝**：401/403，先检查凭据及权限；不得用重试来猜测授权。
3. **限流**：429，查看响应体与 `Retry-After`；等待后有限重试或让调用者稍后再试。
4. **服务暂时不可用**：部分 5xx、连接中断或超时，是否重试取决于操作是否幂等及能否确认副作用。
5. **未知结果**：客户端超时可能发生在服务器已完成写入但响应未到达时。重复 POST 可能创建两次记录。

建议流程：对可重试错误采用指数退避（exponential backoff）并加入随机抖动（jitter），有总次数/总耗时上限；如果有有效 `Retry-After`，至少等到指定时间；对非幂等写操作使用服务支持的 idempotency key 或查询状态确认后再决定。RFC 9110 明确提醒，不应在没有额外保证时自动重试非幂等请求。错误类别、可重试性和额度规则由具体 API 契约决定，不能仅凭通用经验判断。

## 4. 主流工具及技术方案比较

| 方案 | 适用情况 | 优点 | 边界/成本 |
|---|---|---|---|
| 浏览器开发者工具 Network | 观察网页发出的请求 | 可看 method、headers、status、timing | 不适合保存可复现脚本；可能暴露 cookie/token，截图前须脱敏 |
| `curl.exe` | 手工调用 HTTP endpoint | 跨平台常见、可显示响应头 | Windows PowerShell 中 `curl` 可能是别名；用 `curl.exe` 避免歧义；转义 JSON 易错 |
| PowerShell `Invoke-RestMethod` | Windows 自动化或快速检查 | JSON 映射到对象、易与脚本衔接 | 不同 PowerShell 版本错误对象和参数细节可能不同；需显式处理异常与 timeout |
| Python 标准库 `http.server` + `urllib` | 离线学习或本地 mock | 不需第三方依赖，输入输出可控 | 仅教学服务器；非生产级，不提供生产鉴权、TLS、性能或加固 |
| SDK（如官方 API SDK） | 稳定的产品集成 | 封装重试、类型和 API 特定行为 | 依赖版本、默认重试及异常结构要核对；可能发出计费请求，学习练习不要连付费服务 |

本课选 Python 标准库服务配合 PowerShell 本地请求，因为便于限定到 `127.0.0.1` 且无需密钥。这个选择不代表生产部署建议。

## 5. 贴合学习者需求的应用案例

设想 IdeaLab 中有一份**人工合成**的 ABAP 教学检查结果：`{"sample":"MAT-DEMO-01","findings":2}`。本课的本地 mock 提供 `GET /items` 返回虚构条目，`POST /echo` 原样回显受限 JSON，用于理解请求契约。数据完全虚构，不使用 SAP、GitHub 仓库内容、公司端点或企业数据。此案例只演示传输和错误处理，不连接 ChatGPT、Codex、Work 或 OpenAI API。

将来若要把检查结果送入某个 AI API，应先分清 ChatGPT Plus 订阅与 API 服务/计费并不自动等价；endpoint、模型、权限、价格、计划资格和具体响应结构均属动态事实，须在使用时按官方账户和文档复核。本教材不保证任何当前模型名或账户资格。

## 6. 公司阅读｜理论部分

无需启动工具、登录个人账号或访问公司服务。读者可以用下面一组请求推演生命周期：

```http
GET /items HTTP/1.1
Host: 127.0.0.1:8765
Accept: application/json
```

预期服务返回 200 和 JSON 列表。随后提交：

```http
POST /echo HTTP/1.1
Host: 127.0.0.1:8765
Content-Type: application/json
Accept: application/json

{"sample":"MAT-DEMO-01","findings":2}
```

服务返回 201/200（由服务契约定义）只能说明 mock handler 接受了该请求；必须继续检查 JSON 可解析且字段符合预期。若返回 400，定位输入格式；404 检查 path；429 查看 `Retry-After`；5xx 判断安全重试条件。对 POST 若响应丢失，不能仅因“没有看到成功”便断定服务未执行。

**官方事实**：HTTP status code 以类别表达响应性质；幂等定义针对预期效果；OpenAI API 对多个维度实施 rate limits，并在官方文档中说明响应头/重试相关信息。**教学简化**：本课把请求/响应画成单往返，忽略连接复用、代理、TLS 细节。**不作推断**：本课 mock 的状态码设计不代表 OpenAI 或 SAP 的 API 契约。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows 10/11，PowerShell，Python 3；只使用标准库。
- 数据是虚构标签和数字；只绑定 `127.0.0.1`，不得改成 `0.0.0.0` 或路由器/NAS 地址。
- 不调用公网、不放置真实 token、不输入企业 URL；不安装依赖、不需要管理员权限。
- 下列步骤为**待学员执行的计划**，作者未运行。课程证据状态为 `not-run`。

### 操作步骤

1. 新建空目录并进入：

   ```powershell
   New-Item -ItemType Directory -Force "$env:TEMP\am-http-mock"
   Set-Location "$env:TEMP\am-http-mock"
   ```

   检查当前位置只在临时目录。若已有同名目录且含个人文件，停止并换新目录。

2. 在该目录创建 `server.py`，内容如下。此服务只在本机监听；没有登录系统、真实数据或生产级安全控制。

   ```python
   from http.server import BaseHTTPRequestHandler, HTTPServer
   import json

   class Handler(BaseHTTPRequestHandler):
       def send_json(self, status, value, extra=None):
           body = json.dumps(value).encode("utf-8")
           self.send_response(status)
           self.send_header("Content-Type", "application/json; charset=utf-8")
           self.send_header("Content-Length", str(len(body)))
           for key, val in (extra or {}).items():
               self.send_header(key, val)
           self.end_headers()
           self.wfile.write(body)

       def do_GET(self):
           if self.path == "/items":
               self.send_json(200, [{"id": "MAT-DEMO-01", "qty": 3}])
           else:
               self.send_json(404, {"error": "not_found"})

       def do_POST(self):
           if self.path != "/echo":
               self.send_json(404, {"error": "not_found"})
               return
           try:
               size = int(self.headers.get("Content-Length", "0"))
               payload = json.loads(self.rfile.read(size))
           except (ValueError, json.JSONDecodeError):
               self.send_json(400, {"error": "invalid_json"})
               return
           if not isinstance(payload, dict):
               self.send_json(400, {"error": "object_required"})
               return
           self.send_json(200, {"accepted": True, "echo": payload})

   print("Mock listening on http://127.0.0.1:8765; Ctrl+C to stop")
   HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
   ```

3. 在一个 PowerShell 窗口启动：`py -3 .\server.py`。预期打印本机地址且进程保持运行。若 `py` 不存在，检查 Python 安装；不要改用公网服务。若端口冲突，停止并选择其他本机端口，同时同步修改后续 URL。
4. 打开第二个 PowerShell 窗口，执行：

   ```powershell
   Invoke-RestMethod -Method Get -Uri 'http://127.0.0.1:8765/items'
   ```

   预期得到含 `MAT-DEMO-01` 的虚构列表。记录 method、URI、status（需要可用 `-SkipHttpErrorCheck` 的 PowerShell 版本或捕获异常检查错误响应）。不要粘贴本机可能含个人路径的完整日志到公开位置。
5. 提交 POST：

   ```powershell
   $body = @{ sample = 'MAT-DEMO-01'; findings = 2 } | ConvertTo-Json -Compress
   Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8765/echo' -ContentType 'application/json' -Body $body
   Remove-Variable body
   ```

   预期 response 的 `accepted` 为 true 且 `echo` 保留两个虚构字段。若 400，检查 JSON 和 Content-Type；不要把真实数据拿来“试一下”。
6. 比较错误路径：调用 `/missing`，预期 404。另用 POST `/echo` 且 body 为 `{oops`（可用 `-Body '{oops'`）得到 400。观察错误状态不等于网络请求未送达。
7. 在记录中画出“方法 + URL + headers/body → 服务路由/校验 → 状态 + body → 客户端决定”的流程；解释为何 POST 网络超时后不能默认无限重试。

### 清理与回退

在服务窗口按 `Ctrl+C` 结束；关闭临时 PowerShell 窗口。确认监听结束后，可删除 `$env:TEMP\am-http-mock` 下本次创建的文件。若要保留练习证据，仅保留虚构请求、状态码和流程图，不保留完整环境输出。

### 实验与证据记录

- **检查项：** 本地 mock GET/POST、404/400 及流程解释。
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** Windows/Python/PowerShell 由学习者执行时记录
- **操作或命令：** 第 7 节命令；作者未执行
- **预期结果：** GET 返回合成列表；POST 回显合成对象；无效路径/JSON 分别触发 404/400
- **实际结果：** 未运行
- **证据位置与限制：** 待学习者保存；本地 mock 不能证明真实 API、TLS、认证或生产环境行为

## 8. 常见错误及解决方案

- **把 200 当作业务正确 →** 200 只说明协议层成功响应 → 检查 body 是否可解析、字段及业务不变量 → 增加应用层校验 → 若服务没有契约，结果仍不能被解释为业务正确。
- **请求 POST 超时后立即重复 →** 首次操作可能已提交但响应丢失 → 查看是否有幂等键/状态查询能力 → 先查询状态或人工确认，再按契约处理 → 无法确认时停止自动重试。
- **收到 429 后高速循环 →** 没读 `Retry-After` 或没有退避上限 → 检查响应头、响应体和服务文档 → 按建议等待并限制总次数 → 额度已耗尽/账务类错误不能靠等待重试解决。
- **400/401/403 永久循环 →** 将输入或授权错误误判为暂时错误 → 分类检查 body 与调用身份 → 修复输入或权限；不要在日志里打印凭据 → 需管理员授权时走正式流程。
- **本机服务器对手机/LAN 不可达 →** 绑定 loopback 只允许本机 → 确认客户端也是同一台电脑 → 不为练习开放防火墙或公网端口 → 跨设备网络部署不属于本课验证范围。

## 9. 课后练习、参考答案与验收标准

### 练习

提交一页 `http-lifecycle-notes.md`，用本课 mock 的合成请求写清：

1. GET `/items` 与 POST `/echo` 的 method、输入及预期输出。
2. 404、400、429、503 分别代表什么类别；哪些先修请求、哪些可能在有条件时等待后重试。
3. 解释为何 POST 超时后可能出现“结果未知”，并给出一个幂等性保护方案。

### 参考答案

<details><summary>展开参考答案</summary>

- GET 请求读取虚构条目，body 通常为空，预期 200 与 JSON 数组；POST 将合成 JSON 对象提交到 `/echo`，本例预期 200 与 `accepted`/`echo` 对象。
- 400 是请求错误，应修正 JSON/契约；404 是目标路径不存在，应检查 URI；429 常见为限流，应查看 `Retry-After` 和具体服务说明；503 表示服务暂时不可用的可能性，但仍应确认操作语义和服务指引。
- GET 通常可重复读取；POST 通常不应盲目重复。可用服务提供的幂等键、读回状态、限制重试次数并做人工复核。没有服务支持的保护机制时不能承诺恰好执行一次。

</details>

**验收标准：** 记录包含两种请求各自 method/URI/输入/响应；正确区分状态码类别；明确提出 POST 重试风险及保护措施；所有数据均为虚构。仅有命令文本、未检查响应，或出现真实企业 endpoint/数据，不通过。课程目录要求的练习证据是本地 GET/POST 说明；执行证明须由学习者实际生成，本教材未执行。

## 10. 知识延伸及跨领域应用

下一步可学习 [AM-02-04](AM-02-04-json-schema-auth.md) 的 JSON Schema/认证，再进入 [AM-02-08](AM-02-08-minimal-mcp-tool.md) 的本地 MCP 最小实验。相同生命周期可迁移到 GitHub API、SAP 集成或 ComfyUI 本地 API：先用合成输入及 mock 描述契约，再在有授权环境中核实真实接口。迁移时重查版本、身份权限、幂等语义、额度和数据分类；本文的本地服务代码不能直接用于生产。

## 11. 官方参考资料、版本及核实日期

- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)：IETF 标准，RFC 9110（2022-06）；适用于 HTTP 核心语义与方法幂等性，非特定 Windows 实现；核实日期 2026-12-07。
- [OpenAI API rate limits](https://developers.openai.com/api/docs/guides/rate-limits)：OpenAI 官方 API 文档，版本 `not-stated`；适用于 OpenAI API 限流说明，不代表 ChatGPT Plus 额度或任何具体模型/计划资格；核实日期 2026-12-07。账户限额、价格及界面操作须使用时复核。
- [OpenAI API overview](https://developers.openai.com/api/reference/overview/)：OpenAI 官方 API reference，版本 `not-stated`；适用于 API 概念，不能替代当前 endpoint/model 的版本核查；核实日期 2026-12-07。

**待核实项：** Python 与 PowerShell 是学习者本机实际版本；第 7 节命令和 mock 尚未运行。真实 OpenAI API 额度、价格、模型/endpoint、服务错误类型和账号权限未在本课实测，正式使用前需复核对应官方页面及账户。
