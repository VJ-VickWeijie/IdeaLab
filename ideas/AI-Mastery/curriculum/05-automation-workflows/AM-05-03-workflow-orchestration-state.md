---
id: AM-05-03
title: 工作流编排与状态传递
module: "05"
lesson: "03"
prerequisites: [AM-05-01, AM-05-02, AM-03-08]
capability_tags: [AUTO, TASK]
reading_minutes: 40
practice_minutes: 60
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: Workflow syntax for GitHub Actions
    url: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: Workflow commands for GitHub Actions
    url: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: Passing information between jobs
    url: https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/pass-job-outputs
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
---

# AM-05-03｜工作流编排与状态传递

> 适用对象：要把多个工具步骤串成可审阅流程，并在失败后安全恢复的学习者　理论阅读：约 40 分钟　个人实操：约 60 分钟  
> 能力映射：AUTO、TASK　前置课程：[AM-05-01](AM-05-01-event-conditions-triggers.md)、[AM-05-02](AM-05-02-local-scripts-controlled-tools.md)、[AM-03-08](../03-tasks-agents/AM-03-08-retry-recovery.md)

## 1. 学习目标与前置知识

完成本课后，你能够：

1. 将自动化任务表示为有输入/输出、依赖、分支和人工检查点的有向流程。
2. 定义可持久化、可审查的状态字段和状态转移，不靠聊天历史猜测当前进度。
3. 区分工作流级状态、单步结果和人工批准状态。
4. 用合成案例演练正常、拒绝、失败、重试和恢复分支。

**前置知识：** 触发/条件和本地受控脚本（AM-05-01/02）、失败/重试/恢复分类（[AM-03-08](../03-tasks-agents/AM-03-08-retry-recovery.md)）。无需真实 API、GitHub Actions、SAP 或付费平台。

**最低验收：** 提交一张流程图或编号流程、状态 schema、至少 4 个合法状态转移、2 个拒绝/失败路径和分支验收用例；所有副作用节点明确授权/审批条件。

## 2. 基本概念与专业术语

- **Workflow（工作流）：** 为目标组织的一组步骤、依赖和决策，不等于某个特定产品文件格式。
- **Orchestration（编排）：** 控制步骤顺序、并行、条件、取消、重试和状态传递。
- **State（状态）：** 描述任务当前阶段和已确认事实的结构化记录。
- **Transition（状态转移）：** 由事件/结果触发，从一个允许状态进入另一个状态的规则。
- **Step/job（步骤/作业）：** 可以执行、等待或产生输出的流程单元；不同平台对 step/job 定义不同。
- **Dependency（依赖）：** 一个步骤必须等待另一步完成并取得输出。
- **Artifact（制品）：** 某步骤产生并供后续使用的文件/数据；需注明来源、版本和保留范围。
- **Human-in-the-loop (HITL)（人工参与）：** 在关键判断或高影响动作前暂停流程，等真实人员做决定。
- **Idempotency key（幂等键）：** 将重复执行关联到同一业务操作的标识；详见 [AM-05-04](AM-05-04-idempotency-retry-state.md)。
- **Orphaned / stale state（孤立/过期状态）：** 状态记录缺少当前执行或长期未更新，不能盲目继续。
- **Fail-closed（失败时拒绝）：** 状态、权限或输入不明时默认停止动作，而非假设安全。

聊天对话中的“我刚才做到哪里”不是可靠的工作流状态。状态记录应简洁、版本化，并有来源证明；模型摘要可以帮助整理，但不能取代事件日志、文件或执行器返回值。

## 3. 底层运作原理

编排器接受触发事件，创建 run ID，装载输入，然后依据依赖关系执行任务图。每个节点将结果、失败类型和下一状态返回编排器；编排器持久化可恢复数据，并在满足条件时启动后续节点。若节点并行执行，合并阶段要处理结果缺失、冲突和顺序不确定。

```text
received → validated → planned → dry-run-ready → awaiting-approval
                                           ├─ approved → executed → verified → complete
                                           ├─ rejected → stopped
                                           └─ expired  → stopped/needs-review

任何节点：输入错误/权限不足/未知状态 → failed-or-blocked → 人工诊断
```

示例状态 schema（课程假设，不是某平台固定 schema）：

```json
{
  "workflow_id": "SYN-WF-001",
  "run_id": "RUN-SYN-001",
  "schema_version": 1,
  "state": "awaiting-approval",
  "input_ref": "fixture/event-001.json",
  "plan_ref": "artifacts/plan-001.json",
  "approval": {"status": "pending", "actor": null, "at": null},
  "attempt": 1,
  "updated_at": "2026-12-01T09:00:00+08:00"
}
```

**设计要点：** 状态机定义允许的边；transition 验证前置状态和权限；持久化记录事件 ID、输入版本、输出引用和错误类别；恢复时检查状态/产物是否仍一致，而不是只看最后一行日志。敏感输入不得直接写进状态文件或 artifact。

GitHub Actions 以 workflow 文件表达事件、jobs、steps、依赖和输出。其 job output/文件 artifact 有自身作用域和传递机制；这些平台概念不能假设在 PowerShell、ChatGPT Work、Codex Skills 或 MCP 中同名同义。

## 4. 主流工具及技术方案比较

| 编排方式 | 优点 | 需要设计的内容 | 适用边界 |
|---|---|---|---|
| Markdown/JSON 状态机 + 人工推进 | 易读、易审查，适合教学和低频个人任务 | 维护当前状态和来源，人工按规则推进 | 课程练习首选；不适合高并发或强时效系统 |
| PowerShell 脚本顺序编排 | Windows 本地步骤可组合，命令行退出码可传递 | 错误传播、临时目录、状态文件和取消 | 本地模拟；脚本执行不自动获得平台安全保证 |
| GitHub Actions | 仓库 event、job DAG、条件、输出和 logs 集成 | runner 权限、token、artifact 保留、并发与事件安全 | 仓库检查；远端 runner 并非本机实验 |
| 专用 workflow/SaaS 平台 | UI、重试、连接器和运行观测可能更完整 | 账户权限、数据驻留、计费、版本锁定和供应商行为 | 必须按现行官方文档和账户实际许可核验 |
| 自建队列/状态服务 | 可定制持久化、并发控制和领域策略 | 运维、安全、监控、备份、升级与服务可用性成本高 | 只有需求证明收益超过维护成本再考虑 |

流程设计先于工具选型。对于个人学习，优先从可审阅的状态文件/流程图开始；只有当并发、自动触发和恢复要求明确时，再考虑 runner 或服务。

## 5. 贴合学习者需求的应用案例

**合成案例：** 课程 PR 的“只读准备”工作流：接收虚构 PR 事件 → 校验仓库和变更路径 → 生成本地 review checklist 草稿 → 等人工确认 → 将核查结果记录在个人实验日志。此模拟不会真的读 GitHub、创建 PR comment、修改文件或访问公司仓库。

状态和转移：

| 当前状态 | 事件/结果 | 下一状态 | 是否有副作用 |
|---|---|---|---|
| `received` | 事件 schema 有效且范围匹配 | `validated` | 否 |
| `received` | 事件字段缺失或范围不符 | `blocked` | 否 |
| `validated` | 只读计划已生成 | `awaiting-approval` | 仅临时草稿 |
| `awaiting-approval` | 人工明确批准某一项只读动作 | `approved` | 否 |
| `awaiting-approval` | 拒绝/超时 | `stopped` | 否 |
| `approved` | 执行器返回可核实证据 | `verified` | 限定为批准的动作 |
| 任意非终态 | 错误或证据缺失 | `blocked` | 禁止猜测完成 |

需要跨工具传递的状态使用固定字段：稳定 `workflow_id`、每次 `run_id`、schema 版本、状态、输入引用、计划/结果引用、批准者和时间、尝试次数、错误摘要。公司 SAP 项目即便要借鉴这种模式，也只在脱敏和获准的合成材料上设计，不把真实企业事件送入个人自动化。

## 6. 公司阅读｜理论部分

阅读流程图时从每个节点追问：

- **输入/输出：** 输入从哪里来，输出要交给哪个节点？是否有 schema 或版本？
- **控制：** 哪些边是条件分支？条件缺失或同时满足时怎样处理？
- **状态：** 哪些值是事实（工具响应/人工决定），哪些是模型推测？
- **副作用：** 是否写仓库、创建 PR、发送消息、调用 API 或影响生产？
- **人工边界：** 谁在何处批准？批准是否针对具体目标、输入版本和动作？
- **恢复：** 中途失败后，能否读取状态确认已做/未做？重试是否会重复副作用？
- **版本：** workflow 定义、脚本、事件 payload 和外部 action 的版本如何关联？

工作流状态不能被一个“success”布尔字段替代。至少要区分 `skipped`（条件不满足）、`failed`（执行失败）、`blocked`（安全/权限/信息不足而停止）、`awaiting-approval`、`succeeded` 和 `verified`。如果没有独立核验，`succeeded` 不自动等于 `verified`。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- 个人 Windows 和文本编辑器即可；无需执行本课 YAML/JSON，不需要 GitHub 登录或连接器。
- 仅用虚构 PR 和合成事件；不复制真实 PR 描述、内部仓库路径、用户通知或 SAP 事务。
- 不运行任何会推送、合并、评论、发送通知或部署的动作；工作流图中把这些列为禁用节点或审批阻断节点。
- 若状态文件意外含个人凭据或企业数据，不上传；依个人数据策略停止并隔离处理。

### 操作步骤

1. 在 Markdown 中画出第 5 节流程，写明每一步 owner、输入、输出、状态和错误转移。**预期：** 所有路径最终到 `verified`、`stopped` 或 `blocked` 等终态；若路径悬空，补充恢复边。
2. 定义 JSON 状态对象，至少有 schema version、run ID、状态、输入引用、审批状态、尝试次数和更新时间。**预期：** 状态中不包含真实内容/令牌；若无法判断哪个来源更新该字段，新增 source/evidence reference。
3. 写合法转移表，包含 `received → validated`、`validated → awaiting-approval`、批准/拒绝/超时、失败和恢复分支。**预期：** 未批准不得进入外部写入态；若动作已发生但状态未保存，进入 `needs-review` 而非盲目重跑。
4. 逐一推演以下输入：有效事件、错误仓库、缺少 run ID、人工拒绝、执行器超时、响应已成功但日志尚未保存。记录每例的允许下一状态和理由。**预期：** 信息不足时 fail-closed；重复/不确定执行由 [AM-05-04](AM-05-04-idempotency-retry-state.md) 规则处理。
5. 根据 GitHub Actions 官方文档，为一个不运行的 `workflow_dispatch` 设计草图。只列事件、job 依赖和只读输出，不添加 `permissions: write` 或外部 action。**预期：** 明确写“设计，不运行”；若误用真实仓库，停止并删除凭据/事件绑定前先检查状态。

### 清理与回退

删除或保留个人合成流程图和 JSON 状态文件。练习不创建 workflow 文件、不注册任务、不连接 API。若后续把草图放入仓库，先用临时分支审查 workflow 权限和触发事件，不启用写入和通知。

## 8. 常见错误及解决方案

- **把聊天摘要当数据库 →** 摘要可能漏掉状态/来源 → 对照事件日志、输入版本和产物引用 → 用结构化状态记录事实并标明不确定字段 → 没有证据时设 `needs-review`。
- **所有错误都重试 →** 参数错误、权限错误、速率限制和瞬态错误混同 → 分类错误类别与重试上限 → 仅对可重试错误延迟重试 → 不确定是否已完成副作用时暂停并核对。
- **两个并行步骤都改同一状态 →** 并发写冲突或更新丢失 → 检查 owner、输出和写入顺序 → 拆分各自产物，由单一合并步骤更新状态 → 无法保证顺序时串行化。
- **批准了流程但没有批准具体动作 →** approval scope 模糊 → 检查审批内容是否含输入、目标和操作 → 让审批绑定当前计划/hash → 计划变更即重新审批。
- **`success` 就设为 `verified` →** 将执行器返回与独立验收混同 → 查看核验断言、证据来源和复验人 → 只有通过指定验收才转 `verified` → 缺证据转 `blocked`。
- **Actions 输出写进不可信文本 →** 将外部输入当控制值解析 → 核查 workflow commands 或环境变量传值方式 → 约束字符集并避免注入表达式/命令 → 读不可信 PR 内容时不给写权限。
- **失败恢复后漏掉旧 artifact →** 新旧 run id、schema 或输入引用混用 → 对照文件的 run ID 和 schema version → 恢复前验证引用版本并隔离旧产物 → 版本不匹配时从新 run 重新规划。

## 9. 课后练习、参考答案与验收标准

### 练习

提交一个合成流程图、状态 JSON、转移表和 6 个分支用例：正常、无效输入、人工拒绝、执行错误、超时、状态日志缺失。说明每个分支的终态、证据和允许的副作用。

### 参考答案

<details><summary>展开参考答案</summary>

- 正常：`received → validated → awaiting-approval → approved → executed → verified`，每一步指向合成输入/输出证据。
- 无效输入：`received → blocked`，保存字段校验错误，不生成后续动作。
- 人工拒绝：`awaiting-approval → stopped`，保留拒绝时间和审批对象。
- 执行错误：进入 `blocked` 或 `failed`；只有错误被判定为瞬态且确认无副作用时才能按上限重试。
- 超时：记录超时、run ID 和等待阶段；无法知道动作是否完成时进入 `needs-review`，不盲重跑。
- 状态日志缺失：不从最后一条聊天消息推断已完成；与执行器/产物核对，证据不足留在 `blocked`。
- 审批拒绝、状态不一致和超范围事件都不能进入外部写入或通知节点。

</details>

**验收标准：** 流程没有隐式状态跳转；条件和负责人清楚；输入/输出有引用；人工审批绑定具体动作；失败和超时有停止/恢复路径；未核验结果不会标 `verified`；所有实验运行状态诚实标注。交付流程图、schema、转移表、六项分支记录。

## 10. 知识延伸及跨领域应用

- [AM-05-04](AM-05-04-idempotency-retry-state.md) 细化重复运行、重试和持久状态；[AM-05-06](AM-05-06-logs-notifications-observability.md) 细化执行日志和通知边界；[AM-05-08](AM-05-08-approval-rollback-recovery.md) 细化审批、回退及中断恢复。
- AI-Workflow 的多角色任务可以作为更大工作流的子任务；真实子代理需有独立上下文证据，角色模拟不可标成独立执行。
- SAP ABAP 课程可将本地 lint、Python 逻辑参考测试、人工代码审查和 SAP 平台验收分成不同节点与状态，不混成单一“通过”。
- ComfyUI 生成批次可以用 `queued/running/failed/needs-human-review/accepted` 状态管理；模型/节点版本和 GPU 日志需作为输入元数据保存，不推断画质结论。

## 11. 官方参考资料、版本及核实日期

- [Workflow syntax for GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)：GitHub 官方，页面版本未注明；workflow/jobs/steps/条件语法，核实日 2026-12-07。
- [Workflow commands for GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands)：GitHub 官方，页面版本未注明；runner 命令和 step 输出机制，核实日 2026-12-07。外部输入必须按不可信值处理。
- [Passing information between jobs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/pass-job-outputs)：GitHub 官方，页面版本未注明；job outputs 的跨 job 传递，核实日 2026-12-07。使用场景仅限 Actions，不代表通用状态存储方案。

**待核实项：** GitHub Actions 语法、默认权限、artifact/output 限制和执行器行为可能调整；真正配置时需核当前页面、具体仓库权限与 runner。课程提供的状态 schema 是教学例子，不是产品 API。

### 实验与证据记录

- **检查项：** 合成工作流状态与分支设计
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 纸面/Markdown 设计；未配置 workflow runner
- **操作或命令：** 未执行
- **预期结果：** 六种事件有可审查状态路径，未批准时动作被阻断
- **实际结果：** 未运行
- **证据位置与限制：** 流程图和样例状态不证明 GitHub Actions、Work、Codex 或本地工具中的实际兼容性。

