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
content_status: reviewed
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

> 理论阅读约35分钟；个人实践约50分钟。能力：SYS, SAFE。前置：[AM-04-02](../04-knowledge-data-management/AM-04-02-git-commit-diff.md), [AM-07-01](../07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md), [AM-07-02](../07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md)。

## 1. 学习目标与前置知识
目录职责、文件服务角色、权限矩阵和设备核验清单。

## 2. 基本概念与专业术语
SMB客户端发起访问，服务端提供共享文件；NAS不自动等于隔离或备份，权限可能同时受共享ACL与文件ACL影响。完整SKU/UGOS版本需要现场只读核实。
缩写：NAS=网络附加存储；ACL=访问控制列表；LAN=局域网；MCP=Model Context Protocol；RPO/RTO=恢复点/恢复时间目标。

## 3. 底层运作原理
Windows 客户端按本机凭据和网络名称请求 SMB 共享；NAS 先验证账户，再由共享权限与文件系统 ACL 共同裁决读写。PC 负责交互和本地开发，NAS 负责受控文件服务及版本化副本，两者的管理员权限、缓存与恢复职责应分开。访问失败可发生在名称解析、网络、认证、共享 ACL 或文件 ACL 任一层；只看“能看到共享”不能证明可写或可恢复。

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
只使用合成样例与仓库纸面材料；本次不登录 NAS、路由器或云服务，不改网络/权限，不启动服务，不连接 SAP 或生产系统，不购买服务，不部署。设备级验证需另行批准并现场核对完整 SKU、系统版本和回退条件。本次实操状态保持 `not-run`。

### 操作步骤
1. 在 AM-P08 设备清单填写 PC、DXP4800 的已知字段，完整 SKU、UGOS 版本留空并标 `not-verified`。若把系列名误写成 SKU，改为待核验，不登录设备。
2. 为 PC 与 NAS 分配编辑、归档、备份职责并画复制方向。若同步方向双向或责任人为空，标记冲突并保持数据流 disabled。
3. 将 SMB 决策拆为名称解析→网络→认证→共享权限→文件 ACL，逐层列未来证据。缺任一层则标 unknown，不尝试连接来猜。
4. 写未来只读验证计划和批准前提。若含权限修改、公网或凭据输入，删除动作退回纸面。

### 清理与回退
本次没有设备或文件系统变更。若后续经单独批准实施，先留存原配置与回退步骤；遇到敏感数据、生产端点、公网暴露、未知权限或费用立即停止。

## 8. 常见错误及解决方案

- **共享可见但打开被拒：** 可能是文件 ACL 与共享 ACL 的权限交集不含读取；按身份、共享 ACL、文件 ACL 分层核对，未经批准不改权限。
- **把同步当备份：** 同步可能传播覆盖/删除；补独立版本副本与恢复验收计划，当前标 `not-run`。
- **用系列名推定设置菜单：** SKU/UGOS 未核实；删除未经证实的路径并标 `needs-platform-validation`。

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
