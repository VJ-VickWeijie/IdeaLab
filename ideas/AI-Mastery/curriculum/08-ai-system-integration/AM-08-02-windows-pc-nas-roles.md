---
id: AM-08-02
title: Windows PC 与 DXP4800 NAS 分工
module: "08"
lesson: "02"
prerequisites: [AM-04-02, AM-07-01, AM-07-02]
capability_tags: [SYS, SAFE]
reading_minutes: 35
practice_minutes: 50
practice_environment: paper-design; future personal-Windows/trusted-LAN validation
content_status: draft
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: "Microsoft SMB overview"
    url: https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview
    source_version: "动态Microsoft Learn，not-stated"
    checked_on: 2026-12-08
    source_type: official
  - title: "UGOS Pro July 2026 system update notes"
    url: https://support.ugnas.com/detail/article/en-US/915
    source_version: "固件V1.18.0.0083发行说明"
    checked_on: 2026-12-08
    source_type: official
---

# AM-08-02｜Windows PC 与 DXP4800 NAS 分工

> 理论阅读约35分钟；个人实践约50分钟。能力：SYS, SAFE。前置：AM-04-02, AM-07-01, AM-07-02。

## 1. 学习目标与前置知识
目录职责、文件服务角色、权限矩阵和设备核验清单。

## 2. 基本概念与专业术语
SMB客户端发起访问，服务端提供共享文件；NAS不自动等于隔离或备份，权限可能同时受共享ACL与文件ACL影响。完整SKU/UGOS版本需要现场只读核实。
缩写：NAS=网络附加存储；ACL=访问控制列表；LAN=局域网；MCP=Model Context Protocol；RPO/RTO=恢复点/恢复时间目标。

## 3. 底层运作原理
SMB客户端发起访问，服务端提供共享文件；NAS不自动等于隔离或备份，权限可能同时受共享ACL与文件ACL影响。完整SKU/UGOS版本需要现场只读核实。 逐阶段记录输入、身份校验、处理、输出、日志和失败方式。模型建议不自动授予系统权限。

## 4. 主流工具及技术方案比较
PC适合计算和临时工作；NAS可作集中存储但增加账号/网络风险；Git适合文本差异，不替代文件备份。
没有设备版本、账户配置和实测证据时不排名或推断运行能力。

## 5. 贴合学习者需求的应用案例
PC临时处理SYN-01；NAS作为经审核合成副本的备份候选；GitHub只管理课程文本。示例路径不是已创建目录。
只使用公开仓库课程资料及人工虚构资料，不代表实际运行。

## 6. 公司阅读｜理论部分
先画数据流，再逐点核对操作者、身份、读写对象、网络去向、日志保留、审批和恢复。来源：[Microsoft SMB overview](https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview)；[UGOS Pro July 2026 system update notes](https://support.ugnas.com/detail/article/en-US/915)。产品文档不是本机配置证明。

## 7. 回家实践｜实操步骤
### 环境和安全边界
本次只阅读公开文件和合成样例；不登录NAS或路由器、不改权限/网络、不连接SAP或生产、不启动MCP、不调用收费API、不部署。DXP4800完整SKU与UGOS未核实，操作需未来另行授权。实操保持not-run。
### 操作步骤
1. 记录机身完整型号、UGOS版本及日期；序列号留私人记录。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
2. 区分课程文本、合成输入、临时输出和备份目录。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
3. 为人/服务填写各目录读写角色。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
4. 未知项标not-verified并停止设备设置。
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
为库存模板和权限矩阵各填一行并分配唯一职责。
<details><summary>展开参考答案</summary>
PC计算；NAS备份候选；GitHub课程PR。未核实设备型号/系统与ACL，不建共享。
</details>
最低验收：来源、权限、停止点、未知项清楚，仅用合成/公开资料，未执行项无通过声明。

## 10. 知识延伸及跨领域应用
迁移设备时重新核对权限与功能，不能以系列产品页推定个体配置。
M6统一复核全库跨模块导航。

## 11. 官方参考资料、版本及核实日期
- [Microsoft SMB overview](https://learn.microsoft.com/en-us/windows-server/storage/file-server/file-server-smb-overview) — 动态Microsoft Learn，not-stated；核实日2026-12-08。
- [UGOS Pro July 2026 system update notes](https://support.ugnas.com/detail/article/en-US/915) — 固件V1.18.0.0083发行说明；核实日2026-12-08。
动态资料在2027正式学习前重查；来源核查不是平台验证。

### 实验与证据记录
- 检查项：AM-08-02纸面练习
- 状态：not-run
- 日期：未运行；来源核实日2026-12-08
- 环境/版本：未执行；NAS完整型号/UGOS待现场核实
- 操作/命令：未执行
- 预期结果：见第9节
- 实际结果：未运行
- 证据位置与限制：仅课程设计，无PC/NAS/MCP/GitHub扫描/恢复/SAP实操证据
