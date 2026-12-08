---
id: AM-04-04
title: 知识元数据、来源与版本
module: "04"
lesson: "04"
prerequisites: [AM-04-01, AM-04-02]
capability_tags: [KNOW]
reading_minutes: 30
practice_minutes: 45
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: DCMI Metadata Terms
    url: https://www.dublincore.org/specifications/dublin-core/dcmi-terms/
    source_version: "Date Issued 2020-01-20; current page indicates Latest Version link"
    checked_on: 2026-12-07
    source_type: official
  - title: PROV-DM: The PROV Data Model
    url: https://www.w3.org/TR/prov-dm/
    source_version: "W3C Recommendation, 2013-04-30"
    checked_on: 2026-12-07
    source_type: official
  - title: PROV-Overview
    url: https://www.w3.org/TR/prov-overview/
    source_version: "W3C Working Group Note, 2013-04-30"
    checked_on: 2026-12-07
    source_type: official
---

# AM-04-04｜知识元数据、来源与版本

> 适用对象：维护个人知识库、课程资料和 AI 检索语料的学习者　理论阅读：约 30 分钟　个人实操：约 45 分钟
> 能力映射：KNOW　前置课程：[AM-04-01](AM-04-01-project-files-markdown-navigation.md)、[AM-04-02](AM-04-02-git-commit-diff.md)

## 1. 学习目标与前置知识

完成本课后，你应能为一个公开来源或合成知识条目建立稳定 ID；写出来源、版本、创建/复核日期、适用范围和状态；区分资料日期、知识版本与本地文件修改时间；并能指出来源未经核实时不能标为“已核实”。

先修 [AM-04-01](AM-04-01-project-files-markdown-navigation.md)、[AM-04-02](AM-04-02-git-commit-diff.md)。理论阅读需要 Windows、文本编辑器和 GitHub Markdown 阅读能力；无需额外账号或软件。若要完成第 7 节的官方来源核验步骤，需获准访问所列 W3C 官方 URL，或使用可核对 URL、页面状态和相关条文的合规官方离线引用副本。练习材料只用公开标准页面及人工合成记录，不含企业代码、SAP 生产规则或敏感数据。

最低验收：交付至少三条结构一致的元数据记录，其中有官方公开来源、合成资料和一个待核实来源；稳定 ID 不因标题/路径变动而变化；每条都能判断来源状态及版本边界。

## 2. 基本概念与专业术语

- **Metadata（元数据）**：描述资源自身的信息，如标题、标识符、创建者、日期、来源、格式、版本、语言、主题和权利声明。它不是资源正文。
- **Stable ID（稳定标识符）**：在资产改名、迁移或更新后仍能回指同一知识项的 ID。ID 不宜由可变标题直接生成；标题和路径可作为可变属性。
- **Provenance（来源/来历）**：关于数据由哪些实体、活动和责任方产生、使用或派生的信息。W3C PROV 将其建模为 entities、activities 和 agents 之间的关联。
- **Source（来源资源）**：支持知识断言的可定位资料，须记录直达 URL、标题、发布主体及可获得的版本/发布日期。
- **Version（版本）**：资源内容的明确修订标识；若来源没有版本号，应记录 `not-stated`，不能按访问日期自行推测版本。
- **Checked date（核实日期）**：人工实际打开并检查来源的日期；不等于来源发布时间、文件修改时间或实验运行日期。
- **Applicability（适用范围）**：来源结论在哪个平台、版本、地区、数据类型或前提下成立。
- **Status / confidence**：记录“verified”“needs-review”“not-verified”等本地审核状态。状态必须有核实证据，不能由 AI 生成或链接存在自动升级。
- **Lineage（数据谱系）**：从源资源到整理、切分、嵌入、索引及答案的转换链。
- **DCMI（Dublin Core Metadata Initiative）**：维护通用描述性元数据词汇；其术语提供字段语义，不是每个知识库都必须采用的唯一 schema。

不要混淆：URL 可标识网页，但网页内容会变化；文件名可变，稳定 ID 应稳定；来源可信度与内容适用性也不是同一个判断。

## 3. 底层运作原理

知识资产常经历这样的转换：

```text
来源（网页/文件/人工合成）
  → 采集记录（stable_id + source + version/date + scope）
  → 清理/切分/派生副本（记录使用了什么输入和处理活动）
  → 索引或知识库条目（保留原始来源回链）
  → 检索命中与答案引用（能回溯到具体来源片段）
```

### 输入、处理、状态、输出与失败

- **输入**：来源文档、标题、发布者、URL/文件路径、版本号或发布日期、采集日期、授权/许可信息、主题标签。
- **处理**：给资源稳定 ID；将不同日期字段分开；记录原始来源与派生资源的关系；标注范围、状态和变更原因；对内容更新形成新版本或新的资产记录。
- **状态**：原始来源是否存在、是否已核对、是否过期、派生件基于哪个版本。状态不是从“抓取成功”推出来的。
- **输出**：机器可过滤的元数据记录、可供阅读的来源摘要、从派生片段回到原文的链接。
- **失败机制**：URL 失效、页面被更新、标题相同而版本不同、采集日期误当发布日期、AI 幻造来源、记录缺 scope、派生索引遗失原始 ID，都会令引用无法复核。

示例 schema（教学用，不是 DCMI 的强制格式）：

```yaml
id: KM-00017
title: MCP 规范架构页
source_url: https://modelcontextprotocol.io/specification/2026-07-28/architecture
publisher: Model Context Protocol
source_version: "2026-07-28"
published_or_revised: "页面版本日期，按来源标注"
checked_on: 2026-12-07
scope: "该 MCP 规范修订的角色架构，不证明某客户端支持该版本"
status: verified
evidence: "逐页核对标题、版本和 Host/Client/Server 关系"
derived_from: []
```

标记 `verified` 的条件是人实际检查了相关断言，并记录具体证据；只看到搜索结果摘要、链接文字或 AI 总结不足以升级状态。

## 4. 主流工具及技术方案比较

| 方法 | 适合 | 优点 | 局限与成本 |
|---|---|---|---|
| Markdown front matter / YAML | GitHub 项目、个人课程材料 | 可读、可 diff、与正文放在一起 | 需统一字段名/日期格式；YAML 缩进和解析器差异可能出错 |
| JSON / JSON Lines | 工具链、批量导入、机器处理 | 结构明确，便于校验和处理记录流 | 人手编辑体验较差；JSON 不允许注释；需 schema/version 管理 |
| Dublin Core terms | 跨库基本描述性字段 | 有通用术语词汇，如 identifier/source/date | 是描述词汇，不自动规定你的工作流状态、核实证据或 RAG 切块设计 |
| W3C PROV model | 复杂派生链、责任和活动溯源 | 可表达 entity/activity/agent 及派生关系 | 对初学小知识库可能偏重；采用模型不等于数据真实性已证明 |
| 文件名/文件夹命名 | 少量个人文件 | 上手简单、零依赖 | 难以记录来源/版本/许可/适用范围；文件移动会破坏引用 |

选择原则：少量教材先用 Markdown front matter 或 JSON 记录；当多个程序、索引或作者共享时增加可机器校验的 schema；当需追踪多个派生处理活动时，借鉴 PROV 的实体—活动—责任主体模型。不要无必要地引入复杂平台或付费服务。

## 5. 贴合学习者需求的应用案例

IdeaLab 可把每门课程 Markdown 视为知识资产：`id` 是稳定课程 ID，`title` 可修订，`sources` 指向原始资料，`checked_on` 记录最近一次事实核查，`content_status` 记录教材审查，`evidence_status` 记录操作证据。四者各自有含义，不互相替代。

若之后把课程目录同步到 DXP4800 或用于 RAG，需要保留 Git commit/课程 ID/来源版本，以便辨认 NAS 上索引是基于哪个课程版本。对于 SAP ABAP 练习，只引用仓库内人工合成代码和虚构值；来源类型记作 `synthetic`，不能假装它来自 SAP 产品手册或真实客户案例。

本案例是结构设计推演；没有扫描用户 GitHub、NAS 或企业数据，也没有实际生成索引。

## 6. 公司阅读｜理论部分

本节可纯阅读。比较下面两条记录：

```text
记录 A：MCP 页面说 Host 管理客户端与权限。来源 URL 已填；未记录版本和核对日。
记录 B：KM-00017；直达 URL；revision 2026-07-28；核对日 2026-12-07；scope 指向该 revision；status=verified；附逐页核对内容。
```

记录 B 更可审查，因为读者能定位到固定 revision，并区分规范本身的事实与当前客户端是否支持的另一个动态问题。若来源没明示发布时间，不应编造日期；可将 `published_or_revised: not-stated`，同时另记本次核对日。

一个简洁状态机：

```text
captured → needs-review → verified
                    ↘ rejected / unavailable
verified + 来源更新或适用范围变化 → needs-review
```

更新并不总是覆盖旧记录。对规范、课程正文或可追溯事实，保留旧版 ID 或版本、记录 replaced_by / supersedes 关系，可避免既有引用无声漂移。`verified` 只代表核查了记录中的特定主张，不代表来源无误、内容永远有效或整份知识库获得认证。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows 10/11 + 文本编辑器；不需要 PowerShell 命令、联网账号或额外包。步骤 4 核验 W3C 页面时需要获准访问所列官方 URL；也可使用已合规保存、可核对来源 URL/页面状态/相关条文的官方离线引用副本。
- 材料只用 W3C PROV 页面、Dublin Core 官方页和本课合成条目；不使用企业文件、真实 SAP 信息或个人敏感数据。公司只读阶段若网络访问未经允许、也没有可用的官方离线引用副本，则跳过步骤 4，保留 `needs-review` 和未核验记录；不要绕过公司网络或资料访问规则。
- 本节是可在个人电脑完成的手工 metadata 练习；作者未执行，课程 `evidence_status: not-run`。

### 操作步骤

1. 在个人临时目录创建 `knowledge-metadata-practice.md`。若在 Git 仓库中练习，先确认这是练习分支/临时目录，避免覆盖正式内容。
2. 复制以下三条种子记录，保留原始状态：

   ```yaml
   - id: KM-PUB-001
     title: PROV-DM
     source_url: https://www.w3.org/TR/prov-dm/
     source_version: "W3C Recommendation, 2013-04-30"
     checked_on: "not-checked-in-exercise"
     status: needs-review
   - id: KM-SYN-001
     title: 合成库存规则说明
     source_type: synthetic
     source_version: "v1"
     checked_on: "not-applicable-to-external-source"
     status: synthetic
   - id: KM-UNK-001
     title: 某工具的最新配额
     source_url: "待补"
     source_version: not-stated
     checked_on: "not-checked"
     status: not-verified
   ```

   第三条是刻意留空的待核实记录，不得自行猜其数值或补造来源。

3. 为每条补齐共同字段：`publisher_or_creator`、`resource_type`、`scope`、`license_or_use_note`、`derived_from`、`status_reason`。合成记录写清由学习者手工编造、不能代表 SAP；未知配额保持 `not-verified`。
4. 在获准的网络环境中打开 [W3C PROV-DM 官方页面](https://www.w3.org/TR/prov-dm/)，检查标题、Recommendation 日期及 provenance model 要点；或者在允许的离线环境中核对合规保存的官方引用副本及其来源标识。仅在实际完成并留有可回查证据后，才在你自己的练习副本写真实检查日期、章节位置及 `verified`。若公司只读阶段没有获准网络访问，且无可用离线副本，跳过此步并保留 `needs-review`，在练习备注写明待核验原因。此教材作者未执行该练习步骤。
5. 设计一个更新：假设官方来源出现了新修订。不要删除旧值；新建版本记录并设置 `supersedes: KM-PUB-001`，说明旧记录引用为何仍需保留。该假设是纸面场景，不表示来源实际更新。
6. 检查每一条：stable ID 唯一；外部来源有直达 URL；版本/日期有来源支持或明确 `not-stated`；核实状态有 evidence；派生关系可追踪。修正后保存 Markdown 文件供个人复核。

### 清理与回退

无需服务或凭据。练习可留在临时目录；若误放入正式仓库且未提交，恢复/删除前确认只移除本次创建的 `knowledge-metadata-practice.md`，不触碰其他资料。若已提交到共享仓库，按仓库版本管理撤销并说明，不覆盖历史。

### 实验与证据记录

- **检查项：** 三条公开/合成/待核实知识资产元数据完整性。
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 学习者 Windows/编辑器版本待执行时记录
- **操作或命令：** 手工编辑并核实；作者未执行
- **预期结果：** 唯一 ID；来源、版本和日期分开；未核实条目保持未核实；派生关系可追溯
- **实际结果：** 未运行
- **证据位置与限制：** 待学习者生成的 Markdown；模板存在不证明来源事实已核实

## 8. 常见错误及解决方案

- **把访问日期当成来源版本 →** 网页打开日被写进版本字段 → 对照来源页的发布日期/revision → 分列 `source_version` 与 `checked_on` → 来源不提供版本时保留 `not-stated`。
- **stable ID 使用标题拼接 →** 改标题导致所有引用变化 → 检查旧文档、索引和链接的引用 → 给资产分配不随标题变更的 ID，保存别名/重命名关系 → 无法确认同一性的重复记录先人工合并审查。
- **引用链接存在就标 verified →** 没核实链接内容与具体主张 → 打开来源确认原文是否支持记录主张 → 写出证据章节/句段和核对日 → 访问失败则记录 unavailable，而不是继续推断。
- **从网页摘要或 AI 输出填来源 →** 摘要可能截断或幻造信息 → 回到发布者原始页面 → 将未逐项确认的值标 needs-review → 没有一手来源时说明二手来源及其局限。
- **更新内容覆盖旧版 →** 新文档改变，但老引用仍指向旧事实 → 检查下游索引/问答是否引用旧版 → 保留版本并标 supersedes/replaced_by → 不能确定受影响范围时暂停发布新索引。
- **认为 provenance 等于可信度分数 →** 记录来历被误当质量认证 → 检查哪些人/活动/证据被记录 → 将来源链与内容评估分开 → provenance 完整也不能替代事实审查。

## 9. 课后练习、参考答案与验收标准

### 练习

提交 3 条元数据记录：W3C PROV-DM 公开来源、一个合成的 IdeaLab 课程资料、一个待核实的动态产品信息。每条包含稳定 ID、标题、URL 或来源类型、版本、日期、适用范围、状态和状态理由；对公开来源附一段可回查的支持证据。不得将待核实项标成 verified。

### 参考答案

<details><summary>展开参考答案</summary>

- 公开资料：`id=KM-PUB-001`；标题 `PROV-DM: The PROV Data Model`；来源链接 `https://www.w3.org/TR/prov-dm/`；版本 `W3C Recommendation, 2013-04-30`；记录实际核查日；scope 写成“PROV-DM provenance data model”；核查证据可记“页面标题/状态说明和 entity/activity/agent 模型段”。
- 合成资料：使用不会与正式课程 ID 冲突的练习 ID；标明 `source_type: synthetic`、作者为练习者、`not a real SAP source`；版本可用 `v1`，日期为生成日期，状态为 synthetic 而非外部事实 verified。
- 待核实工具配额：直达来源缺失时 `source_url: pending`、`source_version: not-stated`、`checked_on: not-checked`、`status: not-verified`；不得填入猜测数字。

</details>

**验收标准：** 三条 ID 唯一；来源类别和适用范围明确；版本与核实日分列；至少一条有直接证据定位；未核实项不升级状态；合成数据明确标识。缺来源或证据的记录不得被评为 verified。练习证据是元数据文件及检查记录，不能仅凭格式正确证明引用事实无误。

## 10. 知识延伸及跨领域应用

下一课 [AM-04-05](AM-04-05-retrieval-chunking-embeddings.md) 将讨论检索、切块与嵌入：metadata 中的 stable ID、版本和 scope 应传入每个片段，否则索引命中后难以引用和更新。可将 PROV 的实体/活动/责任者思路迁移至 ABAP 合成源代码检查、ComfyUI workflow/模型许可、GitHub 课程变更和 NAS 备份目录。不同领域需要各自权限/保留周期，通用字段不会自动满足法规或组织数据治理要求。

## 11. 官方参考资料、版本及核实日期

- [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/)：Dublin Core Metadata Initiative Recommendation；页面记录 Date Issued 2020-01-20，并显示 Latest Version 链接；通用描述性 metadata vocabulary；网页/数字资源皆适用；核实日期 2026-12-07。具体页面状态应发布前再复核。
- [PROV-DM: The PROV Data Model](https://www.w3.org/TR/prov-dm/)：W3C Recommendation，2013-04-30；定义 provenance 模型，包含 entities、activities、agents 等；适用于网页数据来源链描述；核实日期 2026-12-07，规范存在 errata 页面，正式实施应检查勘误。
- [PROV-Overview](https://www.w3.org/TR/prov-overview/)：W3C Working Group Note，2013-04-30；概览 PROV 文档族；核实日期 2026-12-07。该 Note 提醒可能有后续文档 supersede，实施时以 W3C 当前技术报告索引和相应 Recommendation 为准。

**待核实项：** 所选 DCMI 字段是教学 profile，不是强制 DCMI 完整实施；组织级保留政策、版权/授权规则以及未来来源版本必须按实际数据和政策另行核实。所有练习未运行。
