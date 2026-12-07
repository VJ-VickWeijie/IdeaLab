# M4 模块 02 批次验收记录

**批次：** AM-02-01 至 AM-02-08、AM-P02  
**日期：** 2026-12-07（Asia/Shanghai）  
**阶段授权：** PR #32 合并后，项目所有者明确批准 M3 验收并进入 M4。  
**独立审查：** [M4-M02_REVIEW.md](../reviews/M4-M02_REVIEW.md)，由未参与本批写作的独立子代理上下文完成；结论 PASS。

## 验收结果

| 检查项 | 结果 | 证据/限制 |
|---|---|---|
| 课程覆盖 AM-02-01…AM-02-08 | PASS | 八篇正文与模块入口存在；ID、目标、先修、能力标签、练习证据逐课与 M2 目录核对 |
| 逐课教材结构和深度 | PASS | 每篇完整 front matter 与 11 节；覆盖术语、原理、技术比较、应用案例、公司理论阅读、回家实践、错误处置、练习答案/验收、知识迁移和官方来源 |
| 独立审查和缺陷关闭 | PASS | 独立审查发现 1 项 S2、3 项 S3，均修复并复验关闭；无未关闭 S1/S2/S3 |
| AM-P02 项目材料 | PASS（设计审查） | Skill、合成 fixture、本地 HTTP mock、MCP 工具契约样例、权限矩阵、操作设计、run-log 齐备；HTTP mock 是 M3 “本地模拟端点或 MCP 工具”选项之一 |
| 相对链接 | PASS（静态核对） | Module 02 与 P02 范围内 Markdown 相对链接均解析到现存文件 |
| 安全与数据边界 | PASS（内容审查） | 示例为人工合成；HTTP mock 约束 loopback 与只读 allowlist；不连企业/SAP、NAS、真实 API 或外部业务服务 |
| 内容状态 | 8 reviewed / 0 accepted | 独立审查缺陷关闭后课程标记为 `reviewed`；所有者对模块 PR 的接受尚未发生 |
| 实操状态 | 0 executed | CLI/API/Skill/MCP/HTTP mock 及账户 Host 连接均未运行；课程证据仍为 `not-run`，MCP schema/host 项按日志标为 `needs-platform-validation` |

## 缺陷记录

- AM-02-08 示例初审发现函数体缩进不一致（S2）；修复缩进并增加参数类型显式检查，独立静态复验关闭。
- AM-02-08 handler 初稿缺少显式字符串类型分支（S3）；增加 `isinstance` 与有界 `ValueError`，复验关闭。
- `uv init --bare` 默认 Python 下限与课中 3.11+ 基线不一致（S3）；加入 `--python 3.11` 并要求检查 `requires-python`，复验关闭。
- MCP SDK/Inspector 需要访问 PyPI/npm 包源但权限文字有歧义（S3）；说明只限个人环境依赖获取访问包源，受限网络必须停止且不得绕过，复验关闭。
- 曾提出需要提供实际 MCP server 的候选缺陷，经对照 M3 二选一条款撤回：P02 已有完整 loopback HTTP mock；MCP tool-contract 明确为独立静态样例。

本批次 PASS 表示模块内容达到提交 PR 条件，不表示任何代码、服务或客户端实验已运行；不等于所有者接受 PR，也不替代 M5 全库独立审查。
