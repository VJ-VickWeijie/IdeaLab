---
id: AM-08-03
title: 网络、身份与服务认证
module: "08"
lesson: "03"
prerequisites: [AM-02-04, AM-07-02, AM-07-03, AM-08-02]
capability_tags: [SYS, SAFE]
reading_minutes: 35
practice_minutes: 50
practice_environment: paper-design; future personal-Windows/trusted-LAN validation
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: "Secure SMB Traffic"
    url: https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-secure-traffic
    source_version: "动态Microsoft Learn，not-stated"
    checked_on: 2026-12-08
    source_type: official
  - title: "NIST SP 800-207"
    url: https://csrc.nist.gov/pubs/sp/800/207/final
    source_version: "2020"
    checked_on: 2026-12-08
    source_type: official
---

# AM-08-03｜网络、身份与服务认证

> 理论阅读约35分钟；个人实践约50分钟。能力：SYS, SAFE。前置：[AM-02-04](../02-tools-operations/AM-02-04-json-schema-auth.md), [AM-07-02](../07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md), [AM-07-03](../07-security-resource-management/AM-07-03-secrets-tokens-authentication.md), [AM-08-02](AM-08-02-windows-pc-nas-roles.md)。

## 1. 学习目标与前置知识
本机/可信LAN拓扑、服务allowlist、身份与关闭条件；公网默认关闭。

## 2. 基本概念与专业术语
认证确认访问者，授权限制动作。防火墙、加密、账户与共享ACL各有作用；端口必须按现场服务核实。
缩写：NAS=网络附加存储；ACL=访问控制列表；LAN=局域网；MCP=Model Context Protocol；RPO/RTO=恢复点/恢复时间目标。

## 3. 底层运作原理
流量从源区按路由到目的地址后经防火墙筛选；服务再用身份认证识别请求者、授权策略限制动作。传输加密不替代身份或最小权限。名称解析、端口监听、ACL、凭据和服务策略是不同故障层。端口必须按目标版本官方资料与现场配置核实，不能从默认值猜。

## 4. 主流工具及技术方案比较
loopback限于本机；可信LAN共享需身份和ACL；公网转发扩大攻击面且当前禁止。远程访问不在本批操作。
没有设备版本、账户配置和实测证据时不排名或推断运行能力。

## 5. 贴合学习者需求的应用案例
PC至NAS只设计LAN共享；本地模型只绑定loopback候选；internet至NAS一律deny。实际路由未读取。
只使用公开仓库课程资料及人工虚构资料，不代表实际运行。

## 6. 公司阅读｜理论部分
先画数据流，再逐点核对操作者、身份、读写对象、网络去向、日志保留、审批和恢复。来源：[Secure SMB Traffic](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-secure-traffic)；[NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final)。产品文档不是本机配置证明。

## 7. 回家实践｜实操步骤

### 环境和安全边界
只使用合成样例与仓库纸面材料；本次不登录 NAS、路由器或云服务，不改网络/权限，不启动服务，不连接 SAP 或生产系统，不购买服务，不部署。设备级验证需另行批准并现场核对完整 SKU、系统版本和回退条件。本次实操状态保持 `not-run`。

### 操作步骤
1. 在 `network-allowlist.csv` 为 PC、NAS、GitHub 和候选工具填写源、目的、方向、用途、身份与批准人。缺责任人时退回拓扑补齐。
2. protocol/port 仅填经官方文档与现场配置核实的值；未知写 `not-verified`，状态写 `deny-until-verified`。发现默认端口被复制则移除，不扫描设备。
3. 推演匿名用户、过期凭据、错误 ACL、未加密链路，写出拒绝预期、证据与责任人。若只写“失败”，补充故障层；不真实登录验证。
4. 检查公网、UPnP、DDNS、VPN 字段，批准前均 disabled/deny。若拓扑与 allowlist 冲突，按 deny 修订，不改路由器。

### 清理与回退
本次没有设备或文件系统变更。若后续经单独批准实施，先留存原配置与回退步骤；遇到敏感数据、生产端点、公网暴露、未知权限或费用立即停止。

## 8. 常见错误及解决方案

- **复制常见默认端口：** 端口可能随服务与版本改变；移除猜测值，标 `not-verified`、`deny-until-verified`。
- **认证成功就推断有读写权：** 认证不等于授权；分别检查共享和文件权限设计，真实验证留待获批隔离环境。
- **ping 成功就说服务开放：** ICMP可达不证明目标服务监听；不做端口扫描，区分网络层与服务层证据。

## 9. 课后练习、参考答案与验收标准
完成2条最小allowlist并写3条拒绝规则。
<details><summary>展开参考答案</summary>
只允许必要LAN流量、公网默认deny；未配置，状态proposed。
</details>
最低验收：来源、权限、停止点、未知项清楚，仅用合成/公开资料，未执行项无通过声明。

## 10. 知识延伸及跨领域应用
结合[AM-07-01](../07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)最小权限。Microsoft建议盘点SMB端点和方向、减少不必要访问。
M6统一复核全库跨模块导航。

## 11. 官方参考资料、版本及核实日期
- [Secure SMB Traffic](https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-secure-traffic) — 动态Microsoft Learn，not-stated；核实日2026-12-08。
- [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) — 2020；核实日2026-12-08。
动态资料在2027正式学习前重查；来源核查不是平台验证。

### 实验与证据记录
- 检查项：AM-08-03纸面练习
- 状态：not-run
- 日期：未运行；来源核实日2026-12-08
- 环境/版本：未执行；NAS完整型号/UGOS待现场核实
- 操作/命令：未执行
- 预期结果：见第9节
- 实际结果：未运行
- 证据位置与限制：仅课程设计，无PC/NAS/MCP/GitHub扫描/恢复/SAP实操证据
