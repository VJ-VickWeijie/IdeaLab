---
id: AM-05-08
title: 审批、回退与中断恢复
module: "05"
lesson: "08"
prerequisites: [AM-05-04, AM-05-06, AM-07-01, AM-07-02]
capability_tags: [AUTO, SAFE, TASK]
reading_minutes: 40
practice_minutes: 70
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: Managing environments for deployment
    url: https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: official
  - title: Deploying to a specific environment
    url: https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/deploy-to-environment
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: official
  - title: RFC 9110 §9.2.2 Idempotent Methods
    url: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2
    source_version: "RFC 9110, June 2022"
    checked_on: 2026-12-07
    source_type: official
  - title: Logging Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
    source_version: "not-stated; documentation checked 2026-12-07"
    checked_on: 2026-12-07
    source_type: authoritative community guidance
---

# AM-05-08｜审批、回退与中断恢复

> 适用对象：将 AI 草稿或自动化结果转成写操作前，需要明确谁批准、失败如何停止和恢复的学习者　理论阅读：约 40 分钟　个人实操：约 70 分钟（未运行）
> 能力映射：AUTO、SAFE、TASK　前置课程：[AM-05-04](AM-05-04-idempotency-retry-state.md)、[AM-05-06](AM-05-06-logs-notifications-observability.md)、[AM-07-01](../07-security-resource-management/AM-07-01-least-privilege-capability-inventory.md)、[AM-07-02](../07-security-resource-management/AM-07-02-windows-sandbox-safe-lab.md)

## 1. 学习目标与前置知识

完成本课后，你应能：

1. 将只读分析、生成草稿、可逆写入、高影响写入和不可逆动作分级。
2. 设计 fail-closed 人工审批点，审批内容与实际要执行的目标、版本、摘要绑定。
3. 区分取消、重试、回滚、补偿和灾难恢复，并说明各自能否恢复副作用。
4. 用本地合成案例模拟“未批准时阻断”和“执行一半时停止/恢复”，留下可审查事件记录。

先修 [AM-05-04](AM-05-04-idempotency-retry-state.md) 幂等/状态、[AM-05-06](AM-05-06-logs-notifications-observability.md) 日志，以及 AM-07-01/02 权限与威胁边界。练习只用个人 Windows 临时目录和虚构数据，不做生产部署、SAP 写入、NAS 配置变更或 GitHub 自动合并。最低验收：审批对象可唯一核对；无批准时无写入；中断后先查状态再续作；恢复方案不夸大为“所有副作用已撤销”。

## 2. 基本概念与专业术语

- **Human approval（人工审批）**：有授权的人在执行前审阅具体动作与影响后明确同意。点击“继续”而没有看见目标/差异，不构成有效审批设计。
- **Fail-closed（失败关闭）**：审批服务、权限校验或状态不确定时阻止有影响操作。
- **Approval binding（审批绑定）**：审批与 action ID、目标、输入/配置版本、变更摘要、过期时间和批准者绑定；任何内容变化都使旧审批失效。
- **Cancel / stop（取消/停止）**：阻止后续步骤；不一定撤销已完成步骤。
- **Rollback（回滚）**：将可恢复系统状态返回先前快照/版本。外部通知、邮件、已触发业务流程通常无法“收回”。
- **Compensating action（补偿动作）**：用新操作抵消之前的业务影响，例如冲销；需要单独授权，且可能仍有审计记录。
- **Recovery（恢复）**：从检查点、备份或重放事件恢复到可接受状态；不等同于回滚。
- **Circuit breaker / kill switch（熔断/紧急停止）**：达到失败/风险条件时阻止进一步调用或停止作业。
- **Human-in-the-loop**：人可参与审阅、批准或处理异常；应明确可见材料、权限、时间和责任，不是模糊的“有人看着”。

## 3. 底层运作原理

将高影响工作流拆成“准备 → 校验 → 预览 → 等待审批 → 执行一个受限动作 → 核验 → 记录”。执行动作前重新核对审批绑定的版本/摘要；若过期、输入改变、目标改变、批准者无授权，均停止。

~~~text
draft action
  ↓ validate schema + target + scope + permission
dry-run diff + risk summary
  ↓ exact action_hash shown to authorized reviewer
approved? ──no/timeout/service unavailable→ blocked; no write
  │ yes, same hash and unexpired
execute bounded step → verify target → persist checkpoint
  ↓ failure/interruption
stop new effects → inspect completed steps → restore/compensate only if authorized
~~~

GitHub Actions environments 可配置 required reviewers；相关 job 在保护规则通过前不能继续访问该环境 secrets。具体功能与 repository visibility/plan 有限制，因此“写了 environment 声明”不代表审批已生效；需核对仓库设置和当前计划。GitHub PR review 也不是所有副作用的通用锁。对本地流程，审批记录必须和精确差异绑定，并用最小权限执行。异常和日志系统不可用时，默认不执行外部写入。

## 4. 主流工具及技术方案比较

| 方案 | 保护机制 | 限制 | 适用场景 |
|---|---|---|---|
| 本地 dry-run + 手工检查清单 | 简单，变更预览可由本人核对；无需外发。 | 依赖人工保存版本和职责分离；误操作仍可能发生。 | 个人脚本、合成练习。 |
| GitHub Pull Request review | diff、讨论和显式 review event 与版本控制结合。 | PR approve 不一定阻止其他自动副作用；仓库规则、权限、分支保护均需核实。 | 仓库内容审阅和合并流程。 |
| GitHub Actions environment required reviewers | 部署 job 可等待 reviewer，secret 在规则通过后才可用。 | 特性受仓库可见性/计划/配置影响；不能自动证明业务审批人有领域授权。 | 有明确审批者的受控托管工作流。 |
| 双人控制/职责分离 | 减少一人误批/自批风险。 | 增加流程时间；小团队可能无法满足人员分离。 | 高影响、不可逆、权限提升操作。 |
| 版本快照 + 恢复/补偿 | 提供回退或业务修复路径。 | 快照范围有限；外部通知/下游自动化/账务影响可能无法撤回。 | 可逆文件操作或有审计的业务事务。 |

先将输出限制为草稿或 diff；只有业务 owner 明确授权时才配置实际写入。费用、审批者、密钥来源、回退窗口和恢复目标必须在执行前可核查。

## 5. 贴合学习者需求的应用案例

AI 生成一份 ideas/AI-Mastery/ 课程导航更新 diff。安全流程是：代理只产生补丁和影响摘要 → 静态检查链接 → 人工检查目标路径和差异 → 显式确认之后才提交到个人分支。PR review 对内容合并和脚本动作各有边界，不能拿“PR 已批准”授权任何 SAP、NAS 或外部 API 写入。

SAP 纯逻辑案例用合成订单 SYN-ORD-0007，dry-run 只显示“预计将 status 从 DRAFT 改为 REVIEW”，不访问 SAP；审批记录绑定合成输入 hash 和规则版本。后来输入版本变了，原批准作废。没有 SAP 环境时，不能说 ABAP Unit、ATC、SAP 事务或数据库回滚已验证。

## 6. 公司阅读｜理论部分

审查一个 approval gate 时逐项问：

1. 谁能批准？其权限从哪里确认？操作者能否自己批准？
2. 审批界面展示什么：目标资源、diff、数据类别、风险、不可逆步骤、运行时间窗？
3. 批准绑定到哪个 action ID/hash/版本？审批后计划变化时如何使其失效？
4. 超时、取消、权限/审批服务不可用时会发生什么？安全默认应是阻断。
5. 有哪些动作已发生？哪些可以恢复，哪些只可通过新事务补偿？

可靠的审计记录至少含 action ID、dry-run 摘要 hash、target、输入/规则版本、批准者身份引用（按政策最小化）、decision、时间、到期时间、执行者、结果检查和恢复事件。不要在日志中记录密钥或完整企业数据。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- Windows 个人临时目录；只用人工合成 JSON 和文本。当前未执行本课实验、未写用户文件、未配置审批平台。
- 不接 SAP、生产、个人 NAS 管理界面、GitHub 自动写入、消息通道或外部 API。审批练习只用纸面/本地清单；不得真的创建需要外发 secret 的工作流。
- 任何缺少明确授权、目标不明、审批信息变化或无法确认前置状态时，都采取 blocked，不降低安全阈值。

### 操作步骤

1. 构造 action_id=SYN-ACT-001，目标仅为个人临时副本中的 draft.txt，预期动作是生成新文件 preview.txt，绝不覆盖源文件。
2. 输出 dry-run 记录：目标路径、输入版本、规则版本、拟变更差异、是否删除/联网/外发，以及动作摘要 hash（手工练习可写 hash-not-calculated，不假称算过哈希）。
3. 建立状态 pending_approval。无批准时按流程应返回 blocked 且 preview.txt 不创建；记录阻断事件。只做设计/模拟，不实际写入。
4. 设计批准记录字段：批准者角色、decision、时间、有效期、action ID、输入版本/摘要 hash。变更任一目标或输入后，批准转 invalidated 并重新审阅。
5. 设计执行后核验：检查输出路径是否在允许目录、内容是否匹配预览、是否生成额外文件。超出范围立即 stop。
6. 模拟两阶段中断：输出生成后、completion 记录前停机。恢复时读取事件清单、列出已完成步骤和实际文件，再判断复用、受控回滚或人工恢复；不重复写入，不假设状态。
7. 规划恢复：将新文件隔离到本次 run 的临时子目录；若要清理，先人工核对精确路径与文件清单。绝不对原始输入或系统目录执行批量删除。
8. 写完演练表后，核对没有外部通知、不可逆动作或生产目标。现在的验收是设计/静态复核；实际操作证据保持 not-run。

### 清理与回退

仅在未来真实个人演练后清理已人工核对的临时输出。保留必要的去敏审批事件，不把删除日志或“回滚命令已执行”当作所有影响撤销的证明。外部副作用应通过系统支持的补偿流程和业务 owner 核实。

## 8. 常见错误及解决方案

- **审批只写“同意”没有目标/版本 →** 无法确定批准了什么 → 比较 action ID、目标和输入 hash → 失效并重新请求审批 → 已执行时停止后续步骤并查审计。
- **审批后 diff 改变仍继续 →** gate 只绑定按钮/任务名 → 对比实际动作 hash → 任一差异使审批过期 → 无法验证 hash 时 block。
- **审批服务不可用时继续执行 →** fail-open 设计 → 检查超时分支与默认值 → 改为 fail-closed → 不以“尽快恢复”为由绕过审批。
- **把取消当回滚 →** 只停止未来步骤 → 列出已执行副作用和阶段 checkpoint → 按系统能力决定恢复或补偿 → 外发通知无法保证收回，应记录事实。
- **错误后自动补偿所有步骤 →** 补偿可能再次触发副作用或逆转他人更新 → 检查作用范围、版本和并发变更 → 先 dry-run 计划，审批后逐步执行 → 高影响恢复交由系统 owner。
- **GitHub environment 名称写错/未配置 →** workflow YAML 的环境引用不会自动创建审批规则 → 核对 repository Settings/Environments、可见性和计划资格 → 在非敏感演练分支验证暂停行为 → 不加入真实 secrets 来“测试”。
- **日志记录完整审批正文或凭据 →** 方便排查但越界采集 → 搜索原始内容/secret 模式 → 改存 action hash、必要字段和脱敏引用 → 如凭据暴露，按轮换流程处理。

## 9. 课后练习、参考答案与验收标准

**练习：**为合成动作“把本地课程索引从 v1 更新到 v2”设计预览、审批、执行核验和失败恢复。另模拟 reviewer 未批准、输入在批准后发生变化、写入后回执缺失三种情况。

<details><summary>展开参考答案</summary>

动作先产生只读 diff 和目标摘要；状态为 pending_approval 时不写文件。审批只对 action_id + input_version + diff_hash + target 生效，过期或输入变成 v3 后置 invalidated 并重新确认。回执缺失时先检查目标文件版本和运行日志；确认 v2 已写入则补全状态，不重复覆盖；无法判断则 needs-review。若核验失败且可回退，只能恢复到已保存的 v1 快照并记录差异；超出预览范围或涉及外部写入时立即停止。reviewer 拒绝、超时或服务故障都保持 blocked，无任何写入。

</details>

**验收标准：**有具体目标/输入版本/diff；拒绝或超时时不写；审批失效条件明确；核验与停止条件明确；回滚/补偿分开；有事件日志和失败恢复记录。不得声称撤销外部通知、SAP 事务或 GitHub 合并必然成功。

## 10. 知识延伸及跨领域应用

接 AM-07-01/02 的权限和威胁建模，接 AM-08-05/07 的备份与恢复。Codex Skills 或 MCP 工具写文件前可应用“能力枚举—dry-run—人工确认—有限目标—复核 diff”的控制；MCP host 支持审批 UI 也不等同于业务 owner 授权。ComfyUI 批处理可先生成预览图而不自动发布；SAP 练习只能用合成源代码和模拟表，ABAP lint/Python 测试不等于 SAP 业务审批。

## 11. 官方参考资料、版本及核实日期

- [Managing environments for deployment](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/manage-environments)：GitHub Docs 页面版本未注明；环境保护规则和 required reviewers；2026-12-07 核实。文档说明可用性受仓库可见性/计划限制，创建 YAML 引用不等于审批已配置。
- [Deploying to a specific environment](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/deploy-to-environment)：GitHub Docs 页面版本未注明；jobs.environment 与环境规则关系；2026-12-07 核实。
- [RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)：IETF HTTP Semantics，RFC 9110（2022-06）；幂等/安全重试的影响范围；2026-12-07 核实。
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)：OWASP 社区安全建议，页面版本未注明；日志脱敏和事件跟踪指导；2026-12-07 核实。

**待核实项：**GitHub 环境审批对具体 repository visibility 和 plan 的可用性、required reviewer 配置需在 2027 实际使用前重查；业务审批人权限与公司恢复策略仅能由对应 owner 确认。

### 实验与证据记录

- **检查项：**dry-run 审批阻断、输入变化失效和中断恢复设计
- **状态：**not-run
- **日期：**未运行
- **环境/版本：**未执行；未配置 GitHub environment 或其他审批平台
- **操作或命令：**未执行
- **预期结果：**未审批/审批失效/状态未知时无进一步写入；恢复日志能列出已完成环节
- **实际结果：**未运行
- **证据位置与限制：**待个人合成练习；不包含真实审批回执或业务系统回滚验证。

