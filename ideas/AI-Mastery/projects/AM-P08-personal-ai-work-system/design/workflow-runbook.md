# 合成资料端到端流程设计（not-run）

|阶段|输入→输出|批准/检查|状态|
|---|---|---|---|
|来源|SYN-01→临时合成副本|确认仓库SHA/合成声明|not-run|
|推理|合成文本→候选摘要|核模型位置/日志|not-run|
|只读工具|`get_synthetic_vector(id=SYN-01)` → 该行六个原始字段（case_id 至 rationale）|只接受白名单SYN-01；未知ID为not_found，额外路径字段为invalid_argument|not-run|
|人工检查|候选+来源→修订|证据与脱敏|not-run|
|GitHub|课程文本→PR|链接/扫描状态|not-run|
|恢复|备份副本→暂存区|清单和内容核查|not-run|

来源不清、含凭据、请求外网/付费或涉及生产时停止。NAS、MCP和SAP均不连接。
