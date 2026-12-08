---
id: AM-08-04
title: GitHub 仓库与课程内容集成
module: "08"
lesson: "04"
prerequisites: [AM-04-01, AM-04-02, AM-07-03]
capability_tags: [SYS, KNOW, SAFE]
reading_minutes: 35
practice_minutes: 50
practice_environment: paper-design; future personal-Windows/trusted-LAN validation
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: "GitHub Pull Requests"
    url: https://docs.github.com/en/pull-requests/reference/pull-requests
    source_version: "动态GitHub Docs，not-stated"
    checked_on: 2026-12-08
    source_type: official
  - title: "Branch protection rules"
    url: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule
    source_version: "动态GitHub Docs，not-stated"
    checked_on: 2026-12-08
    source_type: official
---

# AM-08-04｜GitHub 仓库与课程内容集成

> 理论阅读约35分钟；个人实践约50分钟。能力：SYS, KNOW, SAFE。前置：[AM-04-01](../04-knowledge-data-management/AM-04-01-project-files-markdown-navigation.md), [AM-04-02](../04-knowledge-data-management/AM-04-02-git-commit-diff.md), [AM-07-03](../07-security-resource-management/AM-07-03-secrets-tokens-authentication.md)。

## 1. 学习目标与前置知识
通过分支/PR集成课程内容，维护相对链接、review与敏感信息证据。

## 2. 基本概念与专业术语
分支隔离改动，PR提供差异与评审，合并另需所有者决定。相对链接需目标确实存在于main或本PR。
缩写：NAS=网络附加存储；ACL=访问控制列表；LAN=局域网；MCP=Model Context Protocol；RPO/RTO=恢复点/恢复时间目标。

## 3. 底层运作原理
工作树的分支隔离改动，提交记录变更快照，PR 展示基线差异与评审讨论。相对 Markdown 链接按源文件目录解析；目标是否进入 main 决定读者能否打开。合并会改变 main，必须由有权者单独决定；PR 创建、链接检查或内容审查都不构成合并授权。

## 4. 主流工具及技术方案比较
网页差异适合协作但不证明本地渲染；自动secret scan受设置与模式支持限制，未告警不表示绝无秘密。
没有设备版本、账户配置和实测证据时不排名或推断运行能力。

## 5. 贴合学习者需求的应用案例
M08链接到main已有的SAP共享素材；不提交设备序列号、私人路径或凭据。
只使用公开仓库课程资料及人工虚构资料，不代表实际运行。

## 6. 公司阅读｜理论部分
先画数据流，再逐点核对操作者、身份、读写对象、网络去向、日志保留、审批和恢复。来源：[GitHub Pull Requests](https://docs.github.com/en/pull-requests/reference/pull-requests)；[Branch protection rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule)。产品文档不是本机配置证明。

## 7. 回家实践｜实操步骤

### 环境和安全边界
只使用合成样例与仓库纸面材料；本次不登录 NAS、路由器或云服务，不改网络/权限，不启动服务，不连接 SAP 或生产系统，不购买服务，不部署。设备级验证需另行批准并现场核对完整 SKU、系统版本和回退条件。本次实操状态保持 `not-run`。

### 操作步骤
1. 对合成 Markdown 样例列相对链接，按源文件目录手算目标路径。若误以仓库根为基准，重新解析。
2. 在纸面清单区分 base、head、diff、review、merge。若把内容 review 当 merge approval，撤回该字段并留所有者决定。
3. 静态核对 P08 互链目标，标记目标在 main 或随本 PR 新增。若目标不存在，记缺口，不伪造链接。
4. 保存带日期的核对记录，不创建提交、不推送、不合并。若记成 GitHub 已验证，改为 `not-run`。

### 清理与回退
本次没有设备或文件系统变更。若后续经单独批准实施，先留存原配置与回退步骤；遇到敏感数据、生产端点、公网暴露、未知权限或费用立即停止。

## 8. 常见错误及解决方案

- **PR 链接指向尚未合并的目标：** main 读者可能遇到 404；使用同 PR 内目标或写明合并依赖。
- **内容 review 被当作合并授权：** 保持 PR open，等待所有者明确决定。
- **相对链接基准错误：** 从源 Markdown 文件所在目录解析并记录目标路径。

## 9. 课后练习、参考答案与验收标准
记录一条入口→课程→项目相对链接及审阅依据。
<details><summary>展开参考答案</summary>
核路径/大小写/目标位置；PR open不等于已发布或接受。
</details>
最低验收：来源、权限、停止点、未知项清楚，仅用合成/公开资料，未执行项无通过声明。

## 10. 知识延伸及跨领域应用
M6统一检查全库导航。
M6统一复核全库跨模块导航。

## 11. 官方参考资料、版本及核实日期
- [GitHub Pull Requests](https://docs.github.com/en/pull-requests/reference/pull-requests) — 动态GitHub Docs，not-stated；核实日2026-12-08。
- [Branch protection rules](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule) — 动态GitHub Docs，not-stated；核实日2026-12-08。
动态资料在2027正式学习前重查；来源核查不是平台验证。

### 实验与证据记录
- 检查项：AM-08-04纸面练习
- 状态：not-run
- 日期：未运行；来源核实日2026-12-08
- 环境/版本：未执行；NAS完整型号/UGOS待现场核实
- 操作/命令：未执行
- 预期结果：见第9节
- 实际结果：未运行
- 证据位置与限制：仅课程设计，无PC/NAS/MCP/GitHub扫描/恢复/SAP实操证据
