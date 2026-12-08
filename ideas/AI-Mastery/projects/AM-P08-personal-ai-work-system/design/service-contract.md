# 只读工具/MCP合同草案

状态proposed/not-run；未安装SDK、启动进程或监听端口。
- Host：显示工具/参数并执行批准。
- Client：连接指定服务。
- Server：仅按白名单fixture ID返回合成内容。
- 首版候选stdio；HTTP带来额外网络与认证设计，此次不启用。

唯一工具：get_synthetic_vector(id)，仅接受白名单ID并返回一条记录。
- 未知ID：not_found；无权限：forbidden；无效输入：invalid_argument；读取异常：unavailable。
- 错误不回显绝对路径、凭据或主目录。
- 禁止写/删、shell、任意文件读取、外网及SAP访问。

服务端需独立验证输入、身份、范围；协议响应不是安全测试。
