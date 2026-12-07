# AM-P02｜受控工具链：Skill、CLI、API 与 MCP

> 项目设计稿；HTTP mock、Skill 示例、工具契约和权限检查均未运行。真实产品资格、MCP host 连接及本地服务行为不由本文档声称。

## 目标与关联课程

在本地合成目录中构建一条只读工作链，说明 Skill 文本、CLI 操作、API 服务和 MCP 工具的职责边界；拒绝无效输入和任何写入动作。

- 关联课程：AM-02-01 至 AM-02-08；安全先修 AM-07-01 至 AM-07-04 仍以稳定 ID 标示。
- 交付物：本地 Skill 草稿、合成商品 fixture、只读 HTTP mock、MCP 工具契约示例、权限矩阵、正常/异常输入、停止与清理记录。
- 数据：所有商品编号/描述均为 `SYN-ITEM-*` 人工构造，不是真实库存或 SAP 主数据。
- 环境：个人 Windows、Python 3 标准库、PowerShell；不需要 GPU、SAP、NAS、真实 API key、ChatGPT Plus 或外部 API 账户。
- 版本：运行前记录实际 Windows/Python/PowerShell 版本；本教材没有在当前任务中运行服务或验证产品界面。
- 网络/权限：服务只能绑定 loopback `127.0.0.1`；不得改变为 `0.0.0.0`；仅访问项目 fixture，不写文件、不连企业网络。

## 工具职责模型

```mermaid
flowchart LR
  U[学习者] --> S[Skill 指令草稿]
  S --> H[Host / CLI / 客户端]
  H -->|明确批准的本机只读调用| M[本地 mock / MCP tool]
  M --> F[合成 fixture]
  M -->|结构化结果| H
  H --> U
```

Skill 给模型或 agent 提供任务流程文字；它不自动产生 shell、API、MCP 连接或权限。Host 决定是否发现并执行工具，客户端/服务器实施各自的访问控制。HTTP mock 是本项目可运行的可选本地路径；MCP JSON 是工具契约学习样例，不表示当前 ChatGPT/Codex 账户已配置 MCP。

## 文件

- `skill/SKILL.md`：只读任务说明样例；声明不授权任何工具。
- `fixtures/items.json`：两条合成只读记录。
- `mock/mock_server.py`：Python 标准库 HTTP mock，代码设计为 loopback、Bearer 假令牌、GET allowlist、其他方法拒绝；未运行。
- `mcp/tool-contract.json`：一条 `tools/list` 返回中的工具定义样例（不是完整 JSON-RPC 帧）；按 MCP specification `2026-07-28` 当前 Schema 摘录，未连接 MCP host。
- `templates/permission-matrix.md`：工具、数据、动作与审批边界检查。
- `evidence/run-log.md`：证据状态和未来执行模板。

## 操作设计

1. 阅读数据 fixture、Skill 和权限矩阵。确认 Skill 文本没有凭据，也没有把指令误当授权。
2. 在全新个人临时副本中查看 `mock_server.py`，先确认绑定地址、方法路由、ID allowlist、假令牌校验、日志内容和错误响应。
3. 将假的练习令牌设为环境变量 `AM02_FAKE_TOKEN`；严禁使用任何真实 API key。只在 `127.0.0.1` 启动 mock；若端口被占用就停止，不更改到公网地址。
4. 未来在一个 PowerShell 窗口中使用明显虚假的占位令牌启动本地服务（示例未运行）：

   ```powershell
   $env:AM02_FAKE_TOKEN = 'AM02-FAKE-TOKEN-ONLY'
   python .\mock\mock_server.py
   ```

   在第二个 PowerShell 窗口测试单条只读查找：

   ```powershell
   $headers = @{ Authorization = 'Bearer AM02-FAKE-TOKEN-ONLY' }
   Invoke-RestMethod -Method Get -Uri 'http://127.0.0.1:8765/v1/items/SYN-ITEM-001' -Headers $headers
   ```

   无 `Authorization` 的请求预期 401；假的占位令牌与合法 ID 预期 200；未知 ID 预期 404；格式错误 ID 预期 400；POST/PUT/DELETE 预期 405。所有预期仅为代码设计，未经实际运行不得记通过。错误状态可用 `try/catch` 读取异常响应的状态码；不得把 token 放进命令历史之外的日志或截图。
5. 对照 `mcp/tool-contract.json` 画出 host → client → server → tool 的调用链，标记传输、身份、资源、结果与审批者。若没有实际 MCP host/连接能力，只提交静态映射并将端到端状态留为 `not-run` / `needs-platform-validation`。
6. 按矩阵尝试设计“要求写入 fixture”“读取路径外文件”“请求外网”“要求回显令牌”等拒绝用例；本课当前不执行攻击或副作用操作。
7. 完成后中断服务、清除临时环境变量并删除自己创建的临时副本；不删除原始合成 fixture。

## 验收标准

- Skill 说明输入、输出、失败/澄清条件，并显式声明不授予权限。
- API 只允许明确的 GET allowlist；没有文件写、数据库、SAP、外部 URL 或其他方法。
- 无凭据请求应拒绝；未知 ID、非法格式和不支持方法有不同可解释的受控响应。
- MCP 工具契约限定单个 item ID 和只读目标；工具发现/调用前置、信任边界及运行状态有记录。
- 权限矩阵覆盖用户、AI 客户端、CLI、mock/API、MCP client/server、数据文件与批准点。
- 命令、环境和输出全为合成；未实际运行的路径保持 `not-run`，不填造状态码或结论。

## 常见错误与处置

| 错误 | 安全处置 |
|---|---|
| 把 Skill 当成 shell/API 权限 | 停止；由 host/系统授权层授予工具权限，Skill 文本不可越权 |
| 假令牌写入代码、截图或提交记录 | 立即撤销/删除临时值；只用 `training-only-not-a-secret` 这类不可用占位符 |
| 服务监听所有网卡 | 立即停止进程，检查是否对外暴露；恢复 loopback，不继续测试 |
| 用通配路由拼接 fixture 文件路径 | 删除该访问方式，采用严格 ID allowlist 和内存/固定路径映射 |
| 401/404/405 预期被写成实测结果 | 更正日志为 `not-run`；只有实际输出和环境记录才能更新状态 |
| MCP host 未配置却声称端到端成功 | 标记 `needs-platform-validation`，只交付静态协议图和工具契约 |

## 清理与证据

`mock_server.py` 仅用于未来的个人练习。用 `Ctrl+C` 停止前台服务后，在启动服务的 PowerShell 窗口清除假令牌环境变量：

```powershell
Remove-Item Env:AM02_FAKE_TOKEN -ErrorAction SilentlyContinue
```

未来执行后，保存 Python 版本、命令、退出码、HTTP 响应摘要、服务停止确认和临时目录位置；日志不得包含令牌。`evidence/run-log.md` 当前列出 `not-run`，服务代码存在不代表已执行或通过。

## 来源与版本

- Model Context Protocol 官方 [Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) 与 [Versioning and Compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)：本示例固定协议修订 `2026-07-28`，核实日期 2026-12-07。此为 modern 协议时代，版本随每个请求 `_meta` 传递；`mcp/tool-contract.json` 只摘录 `tools/list` 中的单个 tool object，不是完整请求/响应，也未连接兼容性验证。
- 官方协议定义 `readOnlyHint` 等 annotation 为工具元数据提示；它们本身不是服务端访问控制。真实只读必须由 server 实现和权限检查保证。此 mock API 代码与 MCP tool contract 分开，当前二者都未运行。
- OpenAI/ChatGPT/Codex 的 Skill、MCP UI、账户资格和权限必须在实际账户/工作区核实；不由 Plus 订阅推断。各课记录产品页面来源、版本及核实日期。
