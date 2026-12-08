# 只读工具/MCP合同草案

状态：proposed / not-run；未安装 SDK、启动进程或监听端口。

## 角色与传输
- Host：展示工具和参数，并按用户授权请求调用。
- Client：通过选定 transport 发送 MCP request。
- Server：验证请求并只读取白名单合成 fixture。
- 首版候选 stdio；HTTP 会引入网络与认证设计，本次不启用。
- 按 MCP 2026-07-28 stateless core，每个请求独立携带协议版本/client 元数据；不采用旧版 initialize/initialized 握手或 `Mcp-Session-Id`。stdio 进程生命周期由 host 管理，不等于协议 session。

## 唯一工具契约
工具：`get_synthetic_vector(id)`

输入：
- JSON object；必填 `id`，枚举仅 `SYN-01`；`additionalProperties=false)。
- 不接受任意路径、网址、shell 命令或其他文件标识。

输出：
- `id`：回显白名单 fixture ID。
- 输出字段：`case_id`、`material_code`、`amount_points`、`urgent_flag`、`expected_action`、`rationale`，值逐字段来自白名单行，不作改写。
- 来源：共享合成素材 `ideas/AI-Mastery/projects/sap-abap-synthetic/vectors.jsonl` 中匹配的 `case_id`。不返回其他行或外部数据。

错误：
- 未知 ID：`not_found`；无权限：`forbidden`；额外字段/无效输入：`invalid_argument`；读取异常：`unavailable`。
- 错误不回显绝对路径、凭据或主目录。
- 不支持写/删、shell、任意文件读取、外网及 SAP 访问。

Server 必须独立验证输入、身份和范围；MCP 响应不是安全测试。长时间/跨调用状态若未来需要，使用显式受控句柄并单独评审，不依赖传输 session。
