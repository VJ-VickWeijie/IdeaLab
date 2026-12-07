# 合成规则规格与决策表

**规则 ID：** SYN-ORDER-CLASSIFY-01　**版本：** 1.0-draft　**日期：** 2026-12-07

本规格完全人工构造，仅用于展示规则规格化与测试边界。`amount_points` 是无币种的虚构整数；“自动/复核”是教学标签，不代表企业审批或采购策略。规则没有数据库、SAP 主数据、授权或外部系统依赖。

## 输入/输出契约

- `amount_points`：Python 参考路径接受整数，不接受 `bool`（Python 中 `bool` 是 `int` 的子类，参考实现须显式排除）；ABAP 子程序的 `TYPE i` 在进入子程序前由调用方完成类型转换。因此，非整数、溢出和转换行为不在两实现等价性主张内。
- `urgent_flag`：空字符串/ABAP 初始空格表示无紧急标志；`U` 表示紧急；其他字符是无效输入。JSONL 用空字符串表示 ABAP 的一个空格字符；这只是定义好的 harness 映射。
- `action`：`A` = 普通合成行自动标记；`R` = 复核标记；`I` = 输入无效。
- 优先级：先验证 amount 非负，再验证 urgent 取值；无效输入优先返回 I；合法后如果 urgent=U 或 amount≥5000 返回 R，否则返回 A。

## 决策表

| 规则 | amount 是整数 | amount < 0 | urgent ∈ {空, U} | urgent=U | amount ≥ 5000 | 输出 | 理由 |
|---|---:|---:|---:|---:|---:|---|---|
| R1 | 否 | — | — | — | — | I | 输入类型无效（仅 Python 边界；ABAP typed call conversion 不由本规则模拟） |
| R2 | 是 | 是 | — | — | — | I | 负点数无效 |
| R3 | 是 | 否 | 否 | — | — | I | 标记不在许可集合 |
| R4 | 是 | 否 | 是 | 是 | — | R | 紧急标记优先触发复核 |
| R5 | 是 | 否 | 是 | 否 | 是 | R | 达到阈值，阈值包含 5000 |
| R6 | 是 | 否 | 是 | 否 | 否 | A | 合法且未到阈值，也不紧急 |

R4 与 R5 并列时均得到 R，不改变结果。逻辑边界：4999 → A；恰好 5000 → R。amount=0 且空 urgent → A。负数/不支持 flag → I。

## 覆盖用例

应覆盖最小合法值、阈值前一值、阈值本身、阈值后一值、紧急覆盖、负值、非法 flag 和 Python bool 类型边界。JSONL 有一条 bool 向量仅检验 Python 函数的类型契约；不将 JSON true 转成 ABAP `TYPE i`，也不模拟 ABAP 调用前的类型转换。向量只覆盖离散手工样例，不能证明输入空间全部正确。若以后新增币种、十进制、为空的 ABAP 参数、溢出或字段截断语义，须先修订规格并增加单独向量；不可直接把 Python 结果外推到 SAP 参数绑定。

## 证据边界

- 决策表是期望规则，不证明源代码符合它。
- Python harness 若未来运行通过，只证明该 Python 函数对该 JSONL 向量返回了这些预期值。
- abaplint 若未来无 finding，只支持特定版本、配置和可解析源文件上的静态发现范围；不是 SAP 系统编译/运行结果。
- ABAP Unit/test doubles/ATC 只有在目标获批 SAP 环境真实执行并留有记录后，才可针对其覆盖范围标执行证据。无系统时标 `needs-platform-validation`。

## 核实日期与资料

- abaplint 官方 [Getting Started](https://github.com/abaplint/abaplint/blob/main/docs/getting_started.md)，页面版本 `not-stated`，目标版本示例由仓库维护者配置，适用 CLI/配置，核实 2026-12-07。
- SAP ABAP 风格/版本材料不用于定义本虚构业务规则。目标 `v757` 表示课程选择的 ABAP release 7.57 语法目标，非用户系统实测。源文件语法有效性待未来静态检查。
