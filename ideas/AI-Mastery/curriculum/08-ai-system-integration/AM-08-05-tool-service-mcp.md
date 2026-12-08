---
id: AM-08-05
title: 工具服务化与 MCP 集成
module: "08"
lesson: "05"
prerequisites: [AM-02-08, AM-05-02, AM-08-03]
capability_tags: [SYS, TOOLS, EXT, SAFE]
reading_minutes: 35
practice_minutes: 50
practice_environment: paper-design; future personal-Windows/trusted-LAN validation
content_status: draft
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: "MCP specification 2026-07-28"
    url: https://blog.modelcontextprotocol.io/posts/2026-07-28/
    source_version: "官方规范公告"
    checked_on: 2026-12-08
    source_type: official
  - title: "MCP Python SDK"
    url: https://py.sdk.modelcontextprotocol.io/
    source_version: "动态SDK v2文档"
    checked_on: 2026-12-08
    source_type: official
---

# AM-08-05｜工具服务化与 MCP 集成

> 理论阅读约35分钟；个人实践约50分钟。能力：SYS, TOOLS, EXT, SAFE。前置：AM-02-08, AM-05-02, AM-08-03。

## 1. 学习目标与前置知识
设计本地只读合成工具接口、schema、授权、错误与关闭步骤；不启动服务。

## 2. 基本概念与专业术语
MCP定义host/client/server协议交互；Resources供读取上下文，Tools代表动作。host授权不能替代server对身份、参数、资源和副作用的校验。
缩写：NAS=网络附加存储；ACL=访问控制列表；LAN=局域网；MCP=Model Context Protocol；RPO/RTO=恢复点/恢复时间目标。

## 3. 底层运作原理
MCP定义host/client/server协议交互；Resources供读取上下文，Tools代表动作。host授权不能替代server对身份、参数、资源和副作用的校验。 逐阶段记录输入、身份校验、处理、输出、日志和失败方式。模型建议不自动授予系统权限。

## 4. 主流工具及技术方案比较
stdio适于本机宿主启动且网络暴露少；HTTP便于远程但需额外认证/网络设计。当前不装SDK、不监听端口。
没有设备版本、账户配置和实测证据时不排名或推断运行能力。

## 5. 贴合学习者需求的应用案例
只读取SYN-01合成fixture；不允许任意文件路径、SAP访问或写入。
只使用公开仓库课程资料及人工虚构资料，不代表实际运行。

## 6. 公司阅读｜理论部分
先画数据流，再逐点核对操作者、身份、读写对象、网络去向、日志保留、审批和恢复。来源：[MCP specification 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/)；[MCP Python SDK](https://py.sdk.modelcontextprotocol.io/)。产品文档不是本机配置证明。

## 7. 回家实践｜实操步骤
### 环境和安全边界
本次只阅读公开文件和合成样例；不登录NAS或路由器、不改权限/网络、不连接SAP或生产、不启动MCP、不调用收费API、不部署。DXP4800完整SKU与UGOS未核实，操作需未来另行授权。实操保持not-run。
### 操作步骤
1. 定义唯一get_synthetic_vector(id)，仅接受白名单ID。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
2. 写资源根、身份、字段限长、错误和日志规则。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
3. 推演正常、未知ID、无权、越界情况。
   - 预期：留下纸面记录，不产生系统副作用。
   - 失败/恢复：未知信息标not-verified，停止平台操作，保留设计稿。
4. 写停止和清理流程，禁止写工具、shell及外网。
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
交付只读schema和四个错误场景。
<details><summary>展开参考答案</summary>
未知ID=not_found、无权=forbidden、格式错=invalid_argument；服务not-run。
</details>
最低验收：来源、权限、停止点、未知项清楚，仅用合成/公开资料，未执行项无通过声明。

## 10. 知识延伸及跨领域应用
结合AM-07-01权限矩阵及AM-07-03凭据管理；协议/SDK到2027实践前重查。
M6统一复核全库跨模块导航。

## 11. 官方参考资料、版本及核实日期
- [MCP specification 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/) — 官方规范公告；核实日2026-12-08。
- [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/) — 动态SDK v2文档；核实日2026-12-08。
动态资料在2027正式学习前重查；来源核查不是平台验证。

### 实验与证据记录
- 检查项：AM-08-05纸面练习
- 状态：not-run
- 日期：未运行；来源核实日2026-12-08
- 环境/版本：未执行；NAS完整型号/UGOS待现场核实
- 操作/命令：未执行
- 预期结果：见第9节
- 实际结果：未运行
- 证据位置与限制：仅课程设计，无PC/NAS/MCP/GitHub扫描/恢复/SAP实操证据
