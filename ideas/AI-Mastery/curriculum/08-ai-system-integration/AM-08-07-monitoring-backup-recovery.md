---
id: AM-08-07
title: 系统监控、备份与故障恢复
module: "08"
lesson: "07"
prerequisites: [AM-05-06, AM-05-08, AM-08-06]
capability_tags: [SYS, AUTO, SAFE]
reading_minutes: 35
practice_minutes: 50
practice_environment: paper-design; future personal-Windows/trusted-LAN validation
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: "CISA StopRansomware Guide"
    url: https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf
    source_version: "2023-10 revision"
    checked_on: 2026-12-08
    source_type: official
  - title: "UGREEN Back up & Restore"
    url: https://support.ugnas.com/detail/article/en-US/401
    source_version: "文档环境UGOS Pro 1.21.0.0133"
    checked_on: 2026-12-08
    source_type: official
---

# AM-08-07｜系统监控、备份与故障恢复

> 理论阅读约35分钟；个人实践约50分钟。能力：SYS, AUTO, SAFE。前置：[AM-05-06](../05-automation-workflows/AM-05-06-logs-notifications-observability.md), [AM-05-08](../05-automation-workflows/AM-05-08-approval-rollback-recovery.md), [AM-08-06](AM-08-06-end-to-end-workflow.md)。

## 1. 学习目标与前置知识
准备监控信号、备份职责、模拟故障与恢复验收模板，区分文件/系统设置/服务恢复。

## 2. 基本概念与专业术语
同步可能传播删除或损坏，版本备份应能取回先前版本。单台NAS不是离线副本；监控信号不证明内容正确。
缩写：NAS=网络附加存储；ACL=访问控制列表；LAN=局域网；MCP=Model Context Protocol；RPO/RTO=恢复点/恢复时间目标。

## 3. 底层运作原理
监控采集带时间戳的信号并按阈值/窗口形成事件，由责任人分级处置；信号缺失也需能告警。备份生成带版本副本，恢复从隔离暂存取回并校验清单与内容。同步不是备份，备份任务成功也不证明可恢复；演练应记录目标版本、耗时、完整性、责任人和失败处置。

## 4. 主流工具及技术方案比较
PC副本恢复快但同设备故障；NAS历史版本便利但有账户风险；离线/异地副本需求及费用未获批准。
没有设备版本、账户配置和实测证据时不排名或推断运行能力。

## 5. 贴合学习者需求的应用案例
假设课程模板误删，规划恢复至隔离目录并人工比对；未访问NAS。
只使用公开仓库课程资料及人工虚构资料，不代表实际运行。

## 6. 公司阅读｜理论部分
先画数据流，再逐点核对操作者、身份、读写对象、网络去向、日志保留、审批和恢复。来源：[CISA StopRansomware Guide](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf)；[UGREEN Back up & Restore](https://support.ugnas.com/detail/article/en-US/401)。产品文档不是本机配置证明。

## 7. 回家实践｜实操步骤

### 环境和安全边界
只使用合成样例与仓库纸面材料；本次不登录 NAS、路由器或云服务，不改网络/权限，不启动服务，不连接 SAP 或生产系统，不购买服务，不部署。设备级验证需另行批准并现场核对完整 SKU、系统版本和回退条件。本次实操状态保持 `not-run`。

### 操作步骤
1. 在 AM-P08 [`monitoring-signals.md`](../../projects/AM-P08-personal-ai-work-system/templates/monitoring-signals.md) 模板列信号、来源、周期、阈值/窗口、责任人、告警动作和隐私边界；覆盖最近备份成功时间、容量趋势、服务可用性、未确认告警时长。无数据源/阈值标 `not-verified`。
2. 推演“备份连续失败”“容量接近上限”“心跳缺失”，写触发条件、响应人、升级与需批准动作。若只写看日志，补责任人和决定，不连设备。
3. 用合成文件设计误删恢复演练：候选时间点、隔离暂存、清单校验、内容抽检、批准。RPO/RTO 留白待确定；若覆盖原件，改为隔离副本。
4. 仅记录演练证据字段，不删除/备份/还原；结果为 `not-run`。若写成通过，撤回并注明无实际证据。

### 清理与回退
本次没有设备或文件系统变更。若后续经单独批准实施，先留存原配置与回退步骤；遇到敏感数据、生产端点、公网暴露、未知权限或费用立即停止。

## 8. 常见错误及解决方案

- **备份任务成功就宣布可恢复：** 计划隔离恢复和内容核验；本项目没有实测，标 `not-run`。
- **监控项没有来源、阈值或责任人：** 无法响应；补采集源、窗口、负责人和升级动作，未知标 `not-verified`。
- **同步删除被当作历史版本：** 同步可能传播误删；设计独立版本副本并安排恢复核验。

## 9. 课后练习、参考答案与验收标准
写明发现、停止写入、版本选择、暂存、校验、审批。
<details><summary>展开参考答案</summary>
需核型号与版本；未演练就不能说恢复通过。
</details>
最低验收：来源、权限、停止点、未知项清楚，仅用合成/公开资料，未执行项无通过声明。

## 10. 知识延伸及跨领域应用
CISA建议定期测试备份。UGREEN界面/功能需按适用版本核验。
M6统一复核全库跨模块导航。

## 11. 官方参考资料、版本及核实日期
- [CISA StopRansomware Guide](https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf) — 2023-10 revision；核实日2026-12-08。
- [UGREEN Back up & Restore](https://support.ugnas.com/detail/article/en-US/401) — 文档环境UGOS Pro 1.21.0.0133；核实日2026-12-08。
动态资料在2027正式学习前重查；来源核查不是平台验证。

### 实验与证据记录
- 检查项：AM-08-07纸面练习
- 状态：not-run
- 日期：未运行；来源核实日2026-12-08
- 环境/版本：未执行；NAS完整型号/UGOS待现场核实
- 操作/命令：未执行
- 预期结果：见第9节
- 实际结果：未运行
- 证据位置与限制：仅课程设计，无PC/NAS/MCP/GitHub扫描/恢复/SAP实操证据
