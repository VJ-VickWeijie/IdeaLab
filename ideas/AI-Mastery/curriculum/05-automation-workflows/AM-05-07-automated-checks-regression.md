---
id: AM-05-07
title: 自动检查与回归验证
module: "05"
lesson: "07"
prerequisites: [AM-03-04, AM-05-03]
capability_tags: [AUTO, ABAP, TASK]
reading_minutes: 40
practice_minutes: 65
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-07
sources:
  - title: Test-Json
    url: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/test-json?view=powershell-7
    source_version: PowerShell 7 documentation view; verify installed version
    checked_on: 2026-12-07
    source_type: official
  - title: Workflow syntax for GitHub Actions
    url: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
  - title: Secure use reference
    url: https://docs.github.com/en/actions/reference/security/secure-use
    source_version: not-stated
    checked_on: 2026-12-07
    source_type: official
---

# AM-05-07｜自动检查与回归验证

> 适用对象：需要把验收条件变成稳定重复检查，同时知道自动化的边界的学习者　理论阅读：约 40 分钟　个人实操：约 65 分钟  
> 能力映射：AUTO、ABAP、TASK　前置课程：[AM-03-04](../03-tasks-agents/AM-03-04-acceptance-evidence.md)、[AM-05-03](AM-05-03-workflow-orchestration-state.md)

## 1. 学习目标与前置知识

完成本课后，你能够：

1. 将可判定的验收断言转成正向、负向和边界测试用例。
2. 区分 lint/schema/断言等自动检查与需要领域判断的人工检查。
3. 为输入、脚本或工作流升级维护回归样例，并保留失败证据。
4. 解释测试范围和限制，不把测试通过扩大成系统或业务整体正确。

**前置知识：** 能把要求转换为可观测的验收断言（AM-03-04），并理解工作流状态/分支（AM-05-03）。需要个人 Windows 和文本编辑器；基础练习只需要 PowerShell 7 内置 `Test-Json`，无需第三方测试包或网络。

**最低验收：** 对一个合成清单功能提交需求到断言映射、至少 3 个正例/负例/边界例、可重复测试步骤、实际运行日志（若未运行则明确 `not-run`）以及一份人工检查清单。

## 2. 基本概念与专业术语

- **Assertion（断言）：** 对可观察结果的明确判断，例如“越界路径被拒绝且文件未变化”。
- **Test case（测试用例）：** 输入、前置条件、操作、预期结果和证据的组合。
- **Unit / integration / end-to-end test（单元/集成/端到端测试）：** 从小范围规则到跨组件全流程的不同验证范围。层级越高，环境/凭据/网络依赖通常越多。
- **Regression test（回归测试）：** 变更前已确定的场景，在改动后再次运行，检查既有行为是否被破坏。
- **Fixture（测试夹具）：** 固定的小型输入文件或状态，用于可重复测试；本课程使用纯合成数据。
- **Deterministic check（确定性检查）：** 同一条件下结果可依据明确规则稳定判定，例如 JSON 结构或输出退出码。
- **Flaky test（不稳定测试）：** 相同版本/输入运行结果不稳定，通常受时间、网络、并发、外部服务或随机性影响。
- **Coverage（覆盖）：** 已检查的范围比例/条件集合。覆盖率数字不表示断言有用，也不代表遗漏风险不存在。
- **Oracle（判定依据）：** 判断结果正确与否的预期值、规则或人工专家判断。
- **Mutation / negative test（变异/负向测试）：** 有意构造异常输入，确认系统安全拒绝或正确处理。
- **Static check（静态检查）：** 不运行完整业务环境的文本/结构/代码检查；其结论范围受工具规则限制。

## 3. 底层运作原理

一个有效检查链将需求拆为可证伪的断言：

```text
需求 → 断言 → 测试输入/fixture → 执行层级 → 实际观察
                                   ↓                 ↓
                             自动或人工判定 ← 证据日志+环境版本
```

测试结果来自“特定版本 + 特定输入 + 特定环境 + 特定执行路径”。因此，测试记录至少关联代码/脚本或配置版本、测试数据版本、环境/工具版本、命令、退出码和输出。回归集应保留导致历史缺陷的最小案例，重运行时不能只看总分，要检查具体用例。

自动测试适合可形式化的属性：字段必须存在、路径必须在根内、状态转移必须合法、dry-run 不应修改目标。人工检查适合无法仅靠简单规则判定的语义：代码是否表达业务规则、引用是否支持主张、审批是否恰当。AI judge 可以辅助排序/筛查，但其模型和提示版本也会变化，不能充当未说明误差的事实 oracle。

**测试通过的边界：** schema 校验通过只说明输入结构符合所声明的约束；ABAP linter 只说明规则集与文件范围内的静态检查结果；本地模拟端点通过不证明线上 API 认证/计费/权限正确；单元测试通过不表示 SAP runtime 或生产集成可用。

## 4. 主流工具及技术方案比较

| 工具/方法 | 检查对象 | 优势 | 边界和成本 |
|---|---|---|---|
| PowerShell `Test-Json` 与明确断言 | JSON 语法、可选 schema、简单业务规则 | 无第三方依赖即可做小型本地检查 | 需区分语法/schema/业务规则；不同 PowerShell 版本支持差异要核实 |
| Pester | PowerShell 函数/脚本行为 | 具有测试组织、断言和报告能力 | 通常需额外模块，版本/安装来源和企业策略需要核验；本课基础实验不依赖它 |
| GitHub Actions | PR/仓库事件中的自动检查 | 可在云 runner 复用日志并阻止不满足条件的变更 | 不是本机环境；token、外部 action、fork 和运行器权限需最小化 |
| ABAP 静态检查（如 abaplint） | 规则限定的 ABAP 源文本/语法 | 可脱离 SAP 环境对部分约定做静态检查 | 版本/语法支持受工具影响；不能代替 ABAP Unit、ATC 或 SAP 集成验证 |
| 人工审查清单 | 语义、证据质量、安全和业务含义 | 能覆盖机器难形式化判断的内容 | 需审查者、理由、证据和一致规则；不可伪称机器自动判断 |

用分层策略：先用快速确定性检查拦截格式/结构错误，再做静态代码规则，然后在个人模拟环境做纯逻辑测试，最后对高风险语义与权限进行人工审查。昂贵/有副作用的集成验证只在获准隔离环境进行。

## 5. 贴合学习者需求的应用案例

**合成 SAP/课程案例：** 检查一个人工编写的 JSON manifest 是否只有 `SYN-ABAP-*` ID、文件名不含路径分隔符、每个文件都存在；另由人审查 ABAP 风格片段是否符合教学规则。自动部分可以在没有 SAP 的个人电脑进行，但不能声称 ABAP 程序能在 SAP 中运行。

测试矩阵：

| 用例 | 输入 | 预期断言 | 自动/人工 |
|---|---|---|---|
| T01 正常 | 两个合法 ID 和文件 | 退出 0；报告条数 2 | 自动 |
| T02 字段缺失 | 缺 `file` 字段 | 非零退出；错误指明字段；无文件写入 | 自动 |
| T03 根外路径 | `../outside.abap` | 拒绝；不得读取根外目标 | 自动 |
| T04 重复 ID | 两条相同 ID | 拒绝或按明确规则告警，不静默覆盖 | 自动 |
| T05 业务语义 | ABAP 代码是否符合合成规则 | 由人工依据来源规则逐项判定 | 人工 |
| T06 外部环境 | 在 SAP runtime 执行业务逻辑 | 仅有授权 SAP 环境才可验证 | 平台级；当前 not-run |

## 6. 公司阅读｜理论部分

建立测试时，逐条把描述性要求改写为“给定…当…那么…”：

- **给定** schema 缺字段的合成输入，**当**执行验证，**那么**脚本以非零退出并说明字段名，不执行文件操作。
- **给定**合法输入，**当**只读检查，**那么**脚本输出结果且被检查文件哈希前后不变。
- **给定**工作流状态为 `awaiting-approval`，**当**无批准记录，**那么**写入步骤保持 blocked。

每条用例都应有一个判定 oracle。若 expected result 依赖“看起来正确”，需要指定人工审查规则和审查者。测试输入尽量小且聚焦，一个用例测试一个主要属性；记录全部失败，而不是只保留最终绿色状态。基线测试失败时先分类为产品缺陷、环境差异、测试本身不稳定或 oracle 错误。

## 7. 回家实践｜实操步骤

### 环境和安全边界

- 个人 Windows 10/11、PowerShell 7；个人临时目录，只使用手工创建的合成 JSON。不连接 GitHub、SAP、NAS、互联网 API，也不发送通知。
- 测试脚本先审阅；本练习禁止写入目标文件、删除文件或提权。可将文件 hash 作为“不变”检查证据。
- 若需要额外安装 Pester 或 CI action，本次先停；将依赖添加到待核实清单，不下载第三方包。

### 操作步骤

1. 建立 `Documents\AI-Mastery-Practice\AM-05-07` 的合成夹具：有效 manifest、缺字段 manifest、路径越界 manifest。检查只包含虚构 ID。**预期：** 三个输入分别对应一种判定；若夹具引用真实目录，立即删除/隔离并重建。
2. 写出验收矩阵，每行列 ID、断言、输入、预期输出/退出码、实际观察、日志位置。先将 `actual` 全留空。**预期：** 正向、负向和边界条件都覆盖；若只有 happy path，补异常用例。
3. 用 PowerShell 做 JSON 结构检查：

   ```powershell
   $manifest = Get-Content -Raw -LiteralPath '.\valid.json'
   Test-Json -Json $manifest
   ```

   预期：有效样例输出 `True`；对坏 JSON 可能返回 `False` 或参数错误，须按安装的精确版本记录。该命令只测 JSON 格式，不测业务字段/路径。

4. 对每个输入运行 AM-05-02 的只读清单检查器（若确实已在本地运行并审查）；复制命令、脚本版本和 `$LASTEXITCODE` 到日志。没有可运行检查器时，将用例保持 `not-run`，不可抄写期望值当成实际结果。
5. 改动测试副本中的一个校验规则，重跑全套回归用例，确认历史负向用例仍被拒绝；恢复原脚本并对比文件 hash。**预期：** 修改前后断言差异可解释，恢复后源脚本 hash 一致；若不一致，停止并检查工作副本。
6. 单独列一张人工审查清单：来源支持、业务规则解释、敏感数据边界、权限副作用。记录 `human-reviewed` 或 `not-reviewed`，不可与机器测试状态合并。

### 清理与回退

先核对临时目录和文件清单，再删除唯一确认的 `AM-05-07` 练习目录；不使用宽泛递归通配符。若测试过程触及真实文件或未知目录，停止清理并人工核对。练习不创建 CI、action token 或 SAP 测试连接。

## 8. 常见错误及解决方案

- **测试绿了就说功能正确 →** 断言只覆盖结构或 happy path → 查看需求-断言映射和负例 → 增补边界、失败、安全属性 → 仍有未覆盖假设时写入结论限制。
- **断言测试自身而非目标 →** expected 值抄自实现 → 由课程契约/独立 oracle 制定预期 → 用人工可复核案例检查测试 → 找不到独立预期时标 `needs-review`。
- **只重跑失败的一个测试 →** 变更影响未预料到的旧功能 → 在改动后重跑完整相关回归集 → 分层报告结果 → 执行时长或环境限制导致未跑的项保持未验证。
- **把 JSON 可解析当合规 →** 语法层与业务层混淆 → 检查 schema、字段范围和安全条件 → 分层断言 → 业务规则不确定则由人确认。
- **随机 flaky failure 直接重试到绿 →** 外部依赖或测试不稳定被隐藏 → 记录连续结果、环境和时间 → 定位随机/并行/网络变量并隔离 → 不可复现也要报告为不稳定，不以最后一次成功覆盖。
- **只保留摘要、不保留失败样例 →** 缺陷无法复现 → 保存合成最小输入、工具版本和错误日志 → 加入回归夹具 → 日志清理个人路径和任何凭据。
- **GitHub Actions 被 PR 文本控制执行命令 →** 不可信输入进入脚本表达式或有写权限的 workflow → 审查触发事件、permissions 与表达式用法 → 设最小 token 权限、限制事件和外部 action → 不能隔离时禁用自动执行。
- **用 abaplint 结果替代 ABAP Unit →** 工具验证范围被夸大 → 查看规则与版本 → 分别报告静态检查、Python 逻辑参考测试、SAP 平台测试 → 没有 SAP 环境明确写 `needs-platform-validation`。

## 9. 课后练习、参考答案与验收标准

### 练习

为 AM-05-02 合成 manifest 检查器编写一套回归矩阵，至少含有效、空列表、重复 ID、路径越界、缺文件、坏 JSON 六个用例；将自动断言与人工检查分开。每项填写当前执行状态，但若实际未运行，保持 `not-run`。

### 参考答案

<details><summary>展开参考答案</summary>

| 用例 | 预期结果 | 验证方式 |
|---|---|---|
| 有效输入 | 退出 0，列出 2 条；目标文件哈希不变 | 运行记录 + hash 前后对比 |
| 空列表 | 非零退出，指出 items 不可为空 | 自动断言 |
| 重复 ID | 非零退出或定义明确的 duplicate 标记；不可静默丢记录 | 自动断言 |
| `../outside.abap` | 非零退出；范围外文件未读取 | 自动断言 + 独立文件状态核查 |
| 缺文件 | 非零退出，定位合成 ID；不产生输出成功清单 | 自动断言 |
| 坏 JSON | JSON 验证失败，不进入业务动作 | `Test-Json` + 退出状态 |
| ABAP 业务含义 | 依合成规范解释静态片段 | 人工清单，记录规则来源和审查者 |

答案是预期结果定义，不是本课程的实测结果；须在日志另填实际观察。

</details>

**验收标准：** 需求—断言—用例一一可追溯；包含正例、负例和边界例；每项标明自动/人工、环境与证据；测试失败有最小复现输入；回归后保留全部结果；对 SAP、API、云 runner 等未测范围明确限制。截图只有最终绿色汇总而无版本/用例/日志不通过。

## 10. 知识延伸及跨领域应用

- [AM-05-08](AM-05-08-approval-rollback-recovery.md) 将测试结果、审批与恢复步骤接入安全流程；[AM-04-07](../04-knowledge-data-management/AM-04-07-citation-checking-retrieval-evaluation.md) 将同一思路用于检索/答案/引用三层评测。
- ABAP 开发可先用 abaplint 做离线静态检查，用 Python 对纯逻辑输入输出写参考测试；实际 ABAP Unit/ATC/SAP 集成分别需要适用环境证据。
- ComfyUI workflow 可做节点连通、输入维度和输出文件数量检查；图像质量仍须人工评估并记录模型/checkpoint/节点版本。
- GitHub 课程仓库可在 PR 上运行只读链接/格式检查；禁止不可信 PR 文本控制有写权限的 workflow。

## 11. 官方参考资料、版本及核实日期

- [Test-Json](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/test-json?view=powershell-7)：Microsoft Learn，PowerShell 7 文档视图；检查 JSON 语法并可选校验 schema，核实日 2026-12-07。不同版本的 schema provider 需要进一步确认。
- [Workflow syntax for GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)：GitHub 官方，页面版本 `not-stated`；workflow 触发条件、permissions 等语法，核实日 2026-12-07。
- [Secure use reference](https://docs.github.com/en/actions/reference/security/secure-use)：GitHub 官方安全指南，页面版本 `not-stated`；令牌最小权限、不可信输入和第三方 action 风险，核实日 2026-12-07。

**待核实项：** Pester 版本和安装来源、GitHub Actions runner image、第三方 action 当前 SHA/维护状态和各仓库 token 默认权限均未在本课锁定；执行前按官方页面/目标仓库核实。课程示例不运行 CI。

### 实验与证据记录

- **检查项：** 合成 JSON 与 manifest 回归测试
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 未运行；PowerShell 版本待个人实践时记录
- **操作或命令：** 未执行
- **预期结果：** 六类输入有可复核判定，越界和异常输入被安全拒绝
- **实际结果：** 未运行
- **证据位置与限制：** 当前只给测试设计和预期结果，不是自动测试报告或 SAP 验证。

