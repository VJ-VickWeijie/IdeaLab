# 数据流与信任边界（proposed）

~~~mermaid
flowchart LR
 U[用户/人工审核] --> PC[Windows PC 合成工作区]
 SAP[仓库 SAP 合成 fixture] -.只读计划.-> PC
 PC -.未配置 LAN SMB.-> NAS[DXP4800 NAS 备份候选]
 PC -->|用户PR| GH[IdeaLab GitHub]
 PC -.未启动.-> AI[本地AI候选]
 PC -.未启动.-> MCP[只读MCP草案]
 U -->|审阅/授权| GH
~~~

图仅为设计，不表示连接存在；虚线均是未验证提案。拒绝企业数据、生产系统、外部收费AI、公网NAS。

|ID|流向|最小权限|状态|
|---|---|---|---|
|F1|SAP合成fixture→PC|只读|not-run|
|F2|PC→本机模型|单次合成输入|not-run|
|F3|PC→NAS|LAN备份候选|needs-platform-validation|
|F4|PC→GitHub|课程文本PR|由用户发起|
|F5|MCP→fixture|白名单ID只读|not-run|
