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
content_status: draft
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

> 理论阅读约35分钟；个人实践约50分钟。能力：SYS, SAFE。前置：AM-02-04, AM-07-02, AM-07-03, AM-08-02。

## 1. 学习目标与前置知识
本机/可信LAN拓扑、服务allowlist、身份与关闭条件；公网默认关闭。

## 2. 基本概念与专业术语
认证确认访问者，授权限制动作。防火墙、加密、账户与共享ACL各有作用；端口必须按现场服务核实。
缩写：NAS=网络附加存储；ACL=访问控制列表；LAN=局域网；MCP=Model Context Protocol；RPO/RTO=恢复点/恢复时间目标。

## 3. 底层运作原理
认证确认访问者，授权限制动作。防火墙、加密、账户与共享ACL各有作用；端口必须按现场服务核实。 逐阶段记录输入、身份校验、处理、输出、日志和失败方式。模型建议不自动授予系统权限。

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
本次只阅读公开文件和合成样例；不登录NAS或路由器、不改权限/网络、不连接SAP或生产、不启动MCP、不调用收费API、不部署。DXP4800完整SKU与UGOS未核实，操作需未来另行授权。实操保持not-run。
### 操作步骤
1. 列源区、目的端、服务、方向、理由、身份和批准人。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
2. 未核实端口、UPnP、DDNS及公网入站标deny。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
3. 推演匿名、错ACL、凭据泄露的拒绝结果。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
4. 未来设置需单独批准；本次不登录路由器/NAS。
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
完成2条最小allowlist并写3条拒绝规则。
<details><summary>展开参考答案</summary>
只允许必要LAN流量、公网默认deny；未配置，状态proposed。
</details>
最低验收：来源、权限、停止点、未知项清楚，仅用合成/公开资料，未执行项无通过声明。

## 10. 知识延伸及跨领域应用
结合AM-07-01最小权限。Microsoft建议盘点SMB端点和方向、减少不必要访问。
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
