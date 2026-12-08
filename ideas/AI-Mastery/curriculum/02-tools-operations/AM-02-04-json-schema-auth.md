---
id: AM-02-04
title: JSON、Schema 与认证
module: "02"
lesson: "04"
prerequisites: [AM-02-03, AM-07-03]
capability_tags: [TOOLS, SAFE, EXT]
reading_minutes: 35
practice_minutes: 55
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format
    url: https://www.rfc-editor.org/rfc/rfc8259.html
    source_version: "RFC 8259, December 2017"
    checked_on: 2026-12-07
    source_type: official
  - title: JSON Schema Specification
    url: https://json-schema.org/specification
    source_version: "2020-12（官网当前版本声明）"
    checked_on: 2026-12-07
    source_type: official
  - title: Structured model outputs
    url: https://developers.openai.com/api/docs/guides/structured-outputs
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: API keys and service accounts
    url: https://developers.openai.com/api/docs/guides/api-keys
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: RFC 6750 — OAuth 2.0 Bearer Token Usage
    url: https://www.rfc-editor.org/rfc/rfc6750.html
    source_version: "RFC 6750, October 2012"
    checked_on: 2026-12-07
    source_type: official
---

# AM-02-04｜JSON、Schema 与认证

> 适用对象：要让 AI 工具、脚本和 API 交换可检查数据的学习者　理论阅读：约 35 分钟　个人实操：约 55 分钟
> 能力映射：TOOLS、SAFE、EXT　前置课程：[AM-02-03](AM-02-03-http-rest-api-lifecycle.md)、[AM-07-03](../07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)

## 1. 学习目标与前置知识

完成本课后，你应能：

1. 识别合法 JSON 文本、解析后的值、JSON Schema 约束和业务规则之间的区别。
2. 编写并解释一个小型 Schema，检查必需字段、类型、枚举和额外属性。
3. 说明 Bearer token 如何随请求使用、为什么持有者凭据必须保密，以及 401/403 应如何区分排查。
4. 用虚构令牌和本机模拟接口验证成功、格式错误、缺少字段和认证拒绝；证据不含真实密钥。

先修 [AM-02-03](AM-02-03-http-rest-api-lifecycle.md)（HTTP 生命周期）和 [AM-07-03](../07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)（安全凭据/权限基础）。需要 Windows 10/11、PowerShell、Python 3 标准库；不需第三方 Schema 包、API 账号或真实 token。第 7 节步骤尚未运行。

## 2. 基本概念与专业术语

- **JSON（JavaScript Object Notation）**：RFC 8259 定义的轻量文本数据交换格式。值可以是 object、array、string、number、boolean 或 null。JSON 语法本身不规定某个业务对象必须有哪些字段。
- **Parser**：把文本解析成程序中的值。合法 JSON 不代表符合应用要求。
- **Schema**：描述数据结构约束的机器可读规则。JSON Schema 可检查类型、字段、枚举、数量或字符串约束等。
- **Validation**：以 schema 对实例做结构检查。验证通过只表示满足这些已写出的约束；没有写入 schema 的业务规则不会自动得到检查。
- **JSON Schema dialect**：Schema 所遵循的方言/版本标识。本课示例使用 2020-12 通用语法；具体 API 可能只支持子集。
- **Structured Outputs**：OpenAI API 文档中的结构化模型输出能力之一，依声明的 JSON Schema 约束返回格式；不是模型事实正确性的保证，也不能假定每个 schema keyword 都支持。
- **Authentication**：确认调用者身份；**Authorization**：决定该身份允许做什么。HTTP 401 通常与认证凭据有关，403 通常表示请求已理解但权限不足，具体服务也可能有自定义错误体。
- **Bearer token**：请求中携带的持有者令牌，常见形式 `Authorization: Bearer <token>`。令牌泄露后，攻击者可能直接以持有者身份使用，故必须保护传输与存储。
- **Secret/key/token**：凭据材料。不能放在 Git、前端代码、截图、错误日志或公开 issue。环境变量仅降低误提交风险，不是完整秘密管理系统。
- **Redaction**：日志脱敏；例如将 `Authorization` 值替换为 `[REDACTED]`。

重要边界：JSON ≠ Schema；语法合法 ≠ 结构正确；结构正确 ≠ 语义正确；格式受约束 ≠ 内容可信；认证成功 ≠ 获得所有操作权限。

## 3. 底层运作原理

### 从文本到可用对象

```text
UTF-8 JSON bytes
  → JSON parser（语法是否成立？）
  → JSON value（对象/数组/标量）
  → Schema validator（字段/类型/范围是否符合？）
  → 应用业务校验（状态/关系/权限/不变量）
  → 使用或拒绝
```

例如 `{"findings": "two"}` 是语法合法 JSON，但如果 schema 规定 `findings` 必须是非负整数，它应在结构校验时失败。即使 schema 允许 `findings: 2`，若业务规则要求 findings 不得超过 0，则仍要在业务层拒绝。

一个简化的 JSON Schema：

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "sample": { "type": "string", "minLength": 1 },
    "findings": { "type": "integer", "minimum": 0 }
  },
  "required": ["sample", "findings"],
  "additionalProperties": false
}
```

`$schema` 标注 dialect；`properties` 描述属性；`required` 列出必需属性；`additionalProperties: false` 拒绝未声明字段。字段没有同时列在 `required` 中时通常仍是可选的。

### 认证与请求处理

```text
调用端读取凭据 → 通过 TLS 发送 Authorization header
   → 服务校验令牌/有效期/受众/权限
   → 认证失败或授权不足：拒绝并返回错误
   → 成功：执行请求，仍需验证输入 schema 与业务权限
```

本课 mock 只在本机比较固定的**假值**，不加密也不模拟 OAuth 生命周期；绝不能把该示例当作真实认证实现。真实 Bearer token 需避免通过 URL query 传递，遵循目标 API 的认证文档；认证供应方负责签发/撤销，客户端应使用最小权限并设计轮换。OpenAI API key 的创建、项目/服务账号和权限管理以官方页面为准，ChatGPT Plus 不意味着 API key、额度或 API 计费已包含。

OpenAI Structured Outputs 能帮助保证符合支持范围内的 schema，但拒绝响应、不完整响应及业务正确性仍须单独处理。API 的 schema 子集、字段结构和模型能力会变，使用时逐项核实。

## 4. 主流工具及技术方案比较

| 方案 | 适用场景 | 优点 | 限制 |
|---|---|---|---|
| 手工 JSON + `ConvertFrom-Json` / Python `json` | 快速检查语法 | Windows/Python 常见环境即可用 | 默认不执行 JSON Schema 校验；错误信息依运行时版本 |
| JSON Schema validator | 稳定检查字段与类型契约 | 规则可复用、适合自动化 | 不检查未声明业务事实；须锁定 dialect 与库版本 |
| OpenAI Structured Outputs | 通过 OpenAI API 请求受约束的结构化输出 | 可减少输出格式漂移 | 是付费/额度相关 API 场景；支持 schema 子集；拒绝/截断/语义错误仍须处理；本课不调用 |
| 手写 parser/校验逻辑 | 固定极小数据结构或无依赖环境 | 不需依赖、可完全离线 | 规则增长后容易遗漏边界、重复造轮子；不能称为通用 schema validator |
| 环境变量、秘密管理器、短期凭据 | 存放密钥 | 环境变量避免直接写入源文件；专用秘密管理器支持权限/轮换审计 | 环境变量可能被子进程或诊断采集读取；秘密管理器依赖组织政策和服务 |

本练习用本地 Python mock 和 PowerShell JSON parser；mock 直接验证几个字段，并明确标注不是通用 JSON Schema 实现。若需要真实 Schema validator，应在独立练习中选官方或维护方项目，核对版本和依赖后再安装；本课不下载依赖。

## 5. 贴合学习者需求的应用案例

IdeaLab 的 SAP 教学包可把合成静态检查结果编码为 `{"sample":"MAT-DEMO-01","findings":2}`。Schema 限定字段、类型和额外键，避免下游脚本因格式漂移误读。若调用 API，密钥只能在个人测试环境通过批准的安全机制提供，不能嵌在仓库示例或工作区文件；本课以本地 mock 的 `fake-local-token-01` 演示 Authorization header，服务仅匹配该假字符串。它不是真实密钥，不需要也不可用于任何网络服务。

该流程适用于 Codex/CLI 生成结构化报告、GitHub issue 自动化的本地设计阶段、ComfyUI 元数据脚本等。送入第三方模型前还要做数据分类、去标识、权限及业务校验；SAP 真实代码/业务数据不得作为课堂输入。

## 6. 公司阅读｜理论部分

本节纯阅读即可。对如下输入做心算：

```json
{"sample":"MAT-DEMO-01","findings":2}
```

它是 JSON object，若满足本课 schema 的必填、类型和额外字段要求，则结构通过。以下值仍是语法合法 JSON，但不满足对应结构约束：

```json
{"sample":"MAT-DEMO-01","findings":"2"}
{"sample":"MAT-DEMO-01"}
{"sample":"MAT-DEMO-01","findings":2,"customer":"unknown"}
```

校验失败时程序应“拒绝并给出最小必要错误类别”，不要继续把未经校验对象交给有副作用的工具。安全日志只记 request ID、错误类别、时间和经过脱敏的必要上下文，不记录 token 或完整敏感 body。

读取 Bearer 流程图时注意，token 有效只回答“调用者凭证是否可接受”，服务还要检查 scope/资源权限、schema、业务规则。HTTP 401/403 是协议常见表达，服务可能返回额外错误 code。对模型输出也保持相同验证：输出受 schema 约束不代表来源可靠或业务结论真实。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows + PowerShell + Python 3 标准库，数据全为虚构；服务只绑定 `127.0.0.1`。
- 只使用字符串 `fake-local-token-01`，不得替换为个人/API/公司 token。
- 不连接公网、不安装包、不访问企业接口；以下步骤未由作者执行，状态 `not-run`。

### 操作步骤

1. 创建 `$env:TEMP\am-json-auth-mock` 临时目录。若目标已有练习以外内容，改用新目录。
2. 在目录中创建 `server.py`：

   ```python
   from http.server import BaseHTTPRequestHandler, HTTPServer
   import json

   FAKE = "fake-local-token-01"
   REQUIRED = {"sample": str, "findings": int}

   class Handler(BaseHTTPRequestHandler):
       def reply(self, code, value):
           raw = json.dumps(value).encode("utf-8")
           self.send_response(code)
           self.send_header("Content-Type", "application/json; charset=utf-8")
           self.send_header("Content-Length", str(len(raw)))
           self.end_headers()
           self.wfile.write(raw)

       def do_POST(self):
           if self.path != "/report":
               self.reply(404, {"error": "not_found"})
               return
           if self.headers.get("Authorization") != "Bearer " + FAKE:
               self.reply(401, {"error": "fake_token_rejected"})
               return
           try:
               size = int(self.headers.get("Content-Length", "0"))
               obj = json.loads(self.rfile.read(size))
           except (ValueError, json.JSONDecodeError):
               self.reply(400, {"error": "invalid_json"})
               return
           if not isinstance(obj, dict) or set(obj) != set(REQUIRED):
               self.reply(400, {"error": "shape_mismatch"})
               return
           if not isinstance(obj["sample"], str) or not isinstance(obj["findings"], int) or isinstance(obj["findings"], bool) or obj["findings"] < 0:
               self.reply(400, {"error": "type_or_range_mismatch"})
               return
           self.reply(200, {"accepted": True, "sample": obj["sample"]})

   print("Local-only mock on http://127.0.0.1:8766; Ctrl+C to stop")
   HTTPServer(("127.0.0.1", 8766), Handler).serve_forever()
   ```

   这是示范性的字段检查，不完整实现 JSON Schema。Python 中 `bool` 是 `int` 子类，故代码显式拒绝布尔值作为 `findings`。

3. 在终端启动服务：`py -3 .\server.py`。预期提示本机地址并等待请求。端口冲突时只改本机端口配置；不得开放局域网监听。
4. 在第二个窗口只设置假令牌：

   ```powershell
   $env:AM_FAKE_TOKEN = 'fake-local-token-01'
   $payload = @{ sample = 'MAT-DEMO-01'; findings = 2 } | ConvertTo-Json -Compress
   $headers = @{ Authorization = "Bearer $env:AM_FAKE_TOKEN" }
   Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8766/report' -Headers $headers -ContentType 'application/json' -Body $payload
   ```

   预期返回 `accepted: true`。这仅代表 mock 对该假值及输入作出响应，不构成认证安全验证。

5. 检查负例：

   - 改为 `$env:AM_FAKE_TOKEN='wrong-local-token'`，重新构造 headers 后请求，应收到 401；再恢复 fake 值。
   - 用 body `'{"sample":"MAT-DEMO-01","findings":"two"}'`，应收到 400。
   - 用 body `'{"sample":"MAT-DEMO-01","findings":2,"extra":true}'`，应收到 400。
   - 用无效 JSON `'{oops'`，应收到 400。

   若 PowerShell 将非 2xx 转成异常，使用 `try/catch` 捕获并仅查看 status/error 类别；不要打印 headers 中的 Authorization 值。不同 PowerShell 版本的异常属性可能不同，需记录实际版本，不能据此断言其他版本行为一致。

6. 将四个输入分别标为“JSON 解析”“结构/schema”“认证”“业务语义”哪一层拒绝，并说明结构正确仍需业务校验。练习产物不得包含真实凭据。

### 清理与回退

服务终端按 `Ctrl+C`；第二个窗口运行 `Remove-Item Env:AM_FAKE_TOKEN -ErrorAction SilentlyContinue`，再 `Remove-Variable payload,headers -ErrorAction SilentlyContinue`；退出窗口并删除本次临时目录。仅提交手工记录或经检查的脱敏截图，清除任何误输的真实秘密并立即按组织制度轮换。

### 实验与证据记录

- **检查项：** 本地 mock 的假 token、合法结构与三类格式错误。
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 学习者执行时记录 Windows、PowerShell、Python 版本
- **操作或命令：** 第 7 节 localhost 请求，作者未执行
- **预期结果：** 正确假值 + 合法 object 返回 200；假值错误返回 401；结构/JSON 错误返回 400
- **实际结果：** 未运行
- **证据位置与限制：** 待学习者记录；手写校验不等同于 JSON Schema 标准 validator，也不代表真实 OAuth/API 安全

## 8. 常见错误及解决方案

- **JSON 解析成功就直接执行 →** 把语法当成结构/业务保证 → 检查 schema 和业务规则是否分别存在 → 逐层拒绝错误输入 → 若规则未定义，停止并补契约。
- **忘记把字段加入 `required` →** schema 只声明 properties → 用缺字段样例验证 schema 设计 → 将真正必需字段列入 required → 业务必需性仍需业务负责人确认。
- **以为 `additionalProperties:false` 自动递归生效 →** 该约束只作用于所在 object 层级 → 逐层检查嵌套对象 schema → 为内层对象单独声明 → 复杂组合关键字要用兼容 validator 验证。
- **把 schema 通过当作事实正确 →** schema 只验证机器可判定约束 → 核实来源、单位、范围和业务规则 → 增加语义校验与人工复核 → 无来源的数据不能升级为可信事实。
- **把 token 写入脚本或日志 →** 为方便调试而硬编码/打印 → 搜索 `Authorization`、`Bearer`、key 前缀并检查 Git diff → 轮换已泄露凭据、改用适当安全注入、脱敏 → 真密钥发生泄漏时按供应商与组织事故流程处理。
- **认为环境变量等于秘密保险箱 →** 当前用户进程及子进程可能读取 → 限制进程权限、减少生命周期并避免输出 → 对长期/高权限秘密使用组织批准的 secret manager → 无法安全管理则不要进行真实 API 调用。

## 9. 课后练习、参考答案与验收标准

### 练习

基于第 3 节 schema，制作 4 行测试清单：合法对象、缺 `findings`、`findings` 为字符串、带额外 `extra` 字段。每行写期望解析结果、结构结果和拒绝原因。再画出“读假凭据→请求头→认证→schema→业务校验”的链路。不得将真实令牌写入产物。

### 参考答案

<details><summary>展开参考答案</summary>

| 输入 | JSON 语法 | 结构/schema 预期 |
|---|---|---|
| `{"sample":"MAT-DEMO-01","findings":2}` | 合法 | 通过 |
| `{"sample":"MAT-DEMO-01"}` | 合法 | 失败：必需字段缺失 |
| `{"sample":"MAT-DEMO-01","findings":"2"}` | 合法 | 失败：类型不符 |
| `{"sample":"MAT-DEMO-01","findings":2,"extra":true}` | 合法 | 失败：额外属性不允许 |

假 token 在 mock 的本地字符串比较中仅演示 header 传递；真实 bearer token 需要通过安全传输保护，服务还要校验其签发者、有效期、目标资源及授权范围（具体按提供方协议和实现）。

</details>

**验收标准：** 四个输入都能正确区分 JSON 语法与 schema 结果；说明 `required` 与 `additionalProperties` 的作用；明确结构有效不代表语义正确；练习截图/日志无真实凭据。只提交 schema 片段、不含用例及预期，或使用真实 API key，不通过。目录要求用假 token/mock 接口验证格式；实际执行证据由学员日后产生，本课没有运行证明。

## 10. 知识延伸及跨领域应用

下一步 AM-02-05/02-07 将结构化输入用于 Skills 与 MCP 工具边界；AM-05 的自动化课程可用 schema 在每个节点验证数据。GitHub Actions、ComfyUI、自建 Python API 和 SAP 合成检查器均可复用“解析→结构→语义→权限”分层。迁移前检查目标 validator/schema dialect、API 支持子集、令牌期限和权限模型；不得直接拿教学 token 逻辑上线。

## 11. 官方参考资料、版本及核实日期

- [RFC 8259 — JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html)：IETF，RFC 8259（2017-12）；适用 JSON 语法，不定义业务 schema；适用于跨平台数据交换；核实日期 2026-12-07。
- [JSON Schema Specification](https://json-schema.org/specification)：JSON Schema 官方规范站声明当前版本 2020-12，分 Core/Validation；适用于通用 schema 设计；具体校验器需确认 dialect 支持；核实日期 2026-12-07。
- [OpenAI Structured model outputs](https://developers.openai.com/api/docs/guides/structured-outputs)：OpenAI 官方 API 文档，页面未标注版本（`not-stated`）；适用于所述 OpenAI API structured output 能力，不代表任何 ChatGPT 计划资格；schema 子集、endpoint/模型和可用账户须动态复核；核实日期 2026-12-07。
- [OpenAI API keys and service accounts](https://developers.openai.com/api/docs/guides/api-keys)：OpenAI 官方文档，`not-stated`；适用于 OpenAI API credentials 管理说明；不是企业秘密管理政策；核实日期 2026-12-07。
- [RFC 6750 — OAuth 2.0 Bearer Token Usage](https://www.rfc-editor.org/rfc/rfc6750.html)：IETF，RFC 6750（2012-10）；解释 bearer token 持有者风险及 HTTP 使用，不替代具体服务的 OAuth 配置；适用平台：HTTP 客户端/资源服务器；核实日期 2026-12-07。

**待核实项：** 第 7 节 mock 未运行；PowerShell 对 HTTP 错误的异常字段随版本可能不同；本课没有安装通用 JSON Schema validator，故并未实际验证 schema 方言兼容。OpenAI 的实时 schema 子集、接口和账户权限将在真正调用前复核；本课未调用 API。
