# AM-P08｜受控的个人 AI 工作系统原型

## 目标与范围
设计Windows PC、DXP4800 NAS、GitHub和AI客户端之间的权限、数据流及备份边界。交付为纸面架构和空白/合成模板，不是已安装、已连接或已运行的系统。

## 关联课程与输出
关联AM-08-01至AM-08-08。先修按课程目录对应课程核对，综合项目至少完成 AM-08-01–AM-08-06 的纸面设计；不要求先行设备操作。
- design/data-flow.md：架构、信任边界与数据流。
- templates/device-inventory.csv：精确型号/固件核对（不记录序列号）。
- templates/access-matrix.csv：身份、目录和动作。
- templates/network-allowlist.csv：方向、protocol、port、用途，未核实默认 deny。
- design/service-contract.md：MCP只读合同。
- design/workflow-runbook.md：合成资料流程。
- design/backup-recovery-plan.md、templates/failure-cards.md：恢复计划。
- templates/monitoring-signals.md：监控信号、阈值、责任人和告警处置的纸面设计。
- evidence/run-log.md、handoff.md：证据与交接。

## 平台与工具前提
Windows PC 版本、DXP4800 完整 SKU、UGOS 版本、MCP host/SDK 版本均未核实；设备字段只在未来获批后现场读取，不将示例菜单或默认端口视为本机事实。当前工具仅为 GitHub 仓库中的 Markdown/CSV 与静态设计模板；MCP SDK 未安装，服务未启动。未来平台验证前先确认版本与授权。

## 数据与安全边界
只用仓库的[SAP合成素材](../sap-abap-synthetic/README.md)与虚构输入，不连接SAP。精确DXP4800 SKU、UGOS版本、磁盘和家庭网络未核实；功能以具体设备和版本为准。默认仅本机/可信LAN，不开放公网，不用企业资料或凭据，不购买服务、不请求收费API、不访问生产、不部署。

## 纸面步骤
1. 模板复制到私人工作区；私人设备标识不提交公共仓库。
2. 记录完整型号/系统版本；未知就标not-verified。
3. 设计数据流、身份、最小权限、恢复暂存方案。
4. 对照验收标准静态复核；本PR不登录设备或运行服务。

## 验收与限制
数据来源、身份、权限、网络、停止点、恢复责任清楚；未验证事项明确；不得声称设备安全、备份可恢复或系统部署。当前无系统更改，未来实际配置需另行授权并先记录回退。