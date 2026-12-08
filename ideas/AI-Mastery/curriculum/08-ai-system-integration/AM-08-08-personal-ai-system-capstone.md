---
id: AM-08-08
title: 综合项目：受控的个人 AI 工作系统
module: "08"
lesson: "08"
prerequisites: [AM-08-01, AM-08-02, AM-08-03, AM-08-04, AM-08-05, AM-08-06, AM-08-07]
capability_tags: [SYS, TASK, COLLAB, SAFE]
reading_minutes: 35
practice_minutes: 50
practice_environment: paper-design; future personal-Windows/trusted-LAN validation
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: "NIST SP 800-207"
    url: https://csrc.nist.gov/pubs/sp/800/207/final
    source_version: "2020"
    checked_on: 2026-12-08
    source_type: official
  - title: "UGOS Pro system update notes"
    url: https://support.ugnas.com/detail/article/en-US/915
    source_version: "固件V1.18.0.0083"
    checked_on: 2026-12-08
    source_type: official
  - title: "GitHub Pull Requests"
    url: https://docs.github.com/en/pull-requests/reference/pull-requests
    source_version: "动态GitHub Docs，not-stated"
    checked_on: 2026-12-08
    source_type: official
---

# AM-08-08｜综合项目：受控的个人 AI 工作系统

> 理论阅读约35分钟；个人实践约50分钟。能力：SYS, TASK, COLLAB, SAFE。前置：[AM-08-01](AM-08-01-architecture-trust-boundaries.md), [AM-08-02](AM-08-02-windows-pc-nas-roles.md), [AM-08-03](AM-08-03-network-identity-auth.md), [AM-08-04](AM-08-04-github-course-integration.md), [AM-08-05](AM-08-05-tool-service-mcp.md), [AM-08-06](AM-08-06-end-to-end-workflow.md), [AM-08-07](AM-08-07-monitoring-backup-recovery.md)。

## 1. 学习目标与前置知识
整合PC、DXP4800 NAS、GitHub、AI与人工审批，提交可审查纸面原型和恢复交接。

## 2. 基本概念与专业术语
纸面设计不是部署。验收关注来源、边界、可逆性、责任、证据和恢复方案。未知型号/系统/接口须列核验条件。
缩写：NAS=网络附加存储；ACL=访问控制列表；LAN=局域网；MCP=Model Context Protocol；RPO/RTO=恢复点/恢复时间目标。

## 3. 底层运作原理
综合设计将设备清单、数据流、身份与 allowlist、只读服务合同、GitHub 评审、监控、备份和恢复互相约束。无数据所有者、身份和目的的边不能进入 allowlist；无边界和错误状态的工具不能进入流程；无版本、人工审查和恢复点的交付不能验收。跨制品一致性比单份文件完整更重要。

## 4. 主流工具及技术方案比较
设备未知时纸面设计适合当前阶段；本机模拟可增加有限证据；实际NAS/MCP接入需要版本、身份、网络和回退授权。
没有设备版本、账户配置和实测证据时不排名或推断运行能力。

## 5. 贴合学习者需求的应用案例
对仓库SAP人工合成向量设计摘要流程。PC临时处理，NAS为备份候选，GitHub保存课程，AI仅处理少量合成文字；均未运行。
只使用公开仓库课程资料及人工虚构资料，不代表实际运行。

## 6. 公司阅读｜理论部分
先画数据流，再逐点核对操作者、身份、读写对象、网络去向、日志保留、审批和恢复。来源：[NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)；[UGOS Pro system update notes](https://support.ugnas.com/detail/article/en-US/915)；[GitHub Pull Requests](https://docs.github.com/en/pull-requests/reference/pull-requests)。产品文档不是本机配置证明。

## 7. 回家实践｜实操步骤

### 环境和安全边界
只使用合成样例与仓库纸面材料；本次不登录 NAS、路由器或云服务，不改网络/权限，不启动服务，不连接 SAP 或生产系统，不购买服务，不部署。设备级验证需另行批准并现场核对完整 SKU、系统版本和回退条件。本次实操状态保持 `not-run`。

### 操作步骤
1. 汇总课程 01–07 产物至 P08，核文件、负责人、状态和引用。缺失目标标缺口，不造链接；未知字段标 `not-verified`。
2. 对照数据流、身份矩阵和 allowlist 的目的、协议/端口、权限、日志与审批。未知端口保持 `deny-until-verified`；权限冲突按最小权限修为 deny。
3. 对一项虚构任务纸面推演输入、审阅、版本、监控告警和恢复验收。若步骤靠模型保证正确，补人工检查和可核证据。
4. 用验收表判定通过/未验证/未运行并附证据路径。无证据不得 PASS；设备部署、平台验证为 `not-run`。遇敏感/生产/费用/公网即暂停。

### 清理与回退
本次没有设备或文件系统变更。若后续经单独批准实施，先留存原配置与回退步骤；遇到敏感数据、生产端点、公网暴露、未知权限或费用立即停止。

## 8. 常见错误及解决方案

- **设计制品彼此冲突：** 对照数据流、身份矩阵和 allowlist，按最小权限修成 deny 并记录冲突。
- **静态审查被写成部署通过：** 将运行与平台核验分别标 `not-run` / `needs-platform-validation`。
- **无证据的 SKU/端口进入验收：** 清除猜测，标 `not-verified`，等现场资料和授权。

## 9. 课后练习、参考答案与验收标准
填完AM-P08文件，请审查者只读复述现状、限制、未决项和下一安全动作。
<details><summary>展开参考答案</summary>
说明仅设计；无NAS、MCP、恢复、SAP或部署证据。PR #41 已于 2026-12-08 合并（main merge commit `8df9ed47e44189c43a8b7ffc026e52ebc15f9ca8`）；课程与项目审查状态见 M4/M5 记录。实操仍为 not-run，不能推断部署通过。
</details>
最低验收：来源、权限、停止点、未知项清楚，仅用合成/公开资料，未执行项无通过声明。

## 10. 知识延伸及跨领域应用
M4八模块入main后启动M5独立审查；修复复验后才启动M6交付。
M6统一复核全库跨模块导航。

## 11. 官方参考资料、版本及核实日期
- [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) — 2020；核实日2026-12-08。
- [UGOS Pro system update notes](https://support.ugnas.com/detail/article/en-US/915) — 固件V1.18.0.0083；核实日2026-12-08。
- [GitHub Pull Requests](https://docs.github.com/en/pull-requests/reference/pull-requests) — 动态GitHub Docs，not-stated；核实日2026-12-08。
动态资料在2027正式学习前重查；来源核查不是平台验证。

### 实验与证据记录
- 检查项：AM-08-08纸面练习
- 状态：not-run
- 日期：未运行；来源核实日2026-12-08
- 环境/版本：未执行；NAS完整型号/UGOS待现场核实
- 操作/命令：未执行
- 预期结果：见第9节
- 实际结果：未运行
- 证据位置与限制：仅课程设计，无PC/NAS/MCP/GitHub扫描/恢复/SAP实操证据
