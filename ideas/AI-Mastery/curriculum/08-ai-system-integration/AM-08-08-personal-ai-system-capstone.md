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
content_status: draft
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

> 理论阅读约35分钟；个人实践约50分钟。能力：SYS, TASK, COLLAB, SAFE。前置：AM-08-01, AM-08-02, AM-08-03, AM-08-04, AM-08-05, AM-08-06, AM-08-07。

## 1. 学习目标与前置知识
整合PC、DXP4800 NAS、GitHub、AI与人工审批，提交可审查纸面原型和恢复交接。

## 2. 基本概念与专业术语
纸面设计不是部署。验收关注来源、边界、可逆性、责任、证据和恢复方案。未知型号/系统/接口须列核验条件。
缩写：NAS=网络附加存储；ACL=访问控制列表；LAN=局域网；MCP=Model Context Protocol；RPO/RTO=恢复点/恢复时间目标。

## 3. 底层运作原理
纸面设计不是部署。验收关注来源、边界、可逆性、责任、证据和恢复方案。未知型号/系统/接口须列核验条件。 逐阶段记录输入、身份校验、处理、输出、日志和失败方式。模型建议不自动授予系统权限。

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
本次只阅读公开文件和合成样例；不登录NAS或路由器、不改权限/网络、不连接SAP或生产、不启动MCP、不调用收费API、不部署。DXP4800完整SKU与UGOS未核实，操作需未来另行授权。实操保持not-run。
### 操作步骤
1. 填库存、数据流、权限/网络、只读服务合同和恢复计划。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
2. 核来源、身份、端口、公网阻断、错误处理和证据。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
3. SKU/固件/测试目录未知时停在纸面。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
4. 只有单独批准后才考虑本机模拟；敏感/生产/公网/费用即暂停。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
### 清理与回退
本次没有设备更改。未来获批前记录版本、备份和恢复步骤；发现敏感资料、凭据、公网或生产即停止。

## 8. 常见错误及解决方案
- 把规划箭头写作已连接 → 标planned/not-run。
- 把同步写作可恢复备份 → 计划隔离恢复并核内容。
- 把AI输出当权限/事实 → 服务端核身份、schema、资源，人工核引用。
- 把系列名当准确设备版本 → 现场核实；未知不配置。

## 9. 课后练习、参考答案与验收标准
填完AM-P08文件，请审查者只读复述现状、限制、未决项和下一安全动作。
<details><summary>展开参考答案</summary>
说明仅设计；无NAS、MCP、恢复、SAP或部署证据。PR待所有者审阅，合并需明确授权。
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
