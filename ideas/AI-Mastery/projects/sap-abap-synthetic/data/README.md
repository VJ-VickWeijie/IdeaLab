# 合成数据说明

核实/编写日期：2026-12-07。该日期是文本/来源复核时间，不是程序运行日期。

`../vectors.jsonl` 中每一行是一条人工创建的 JSON 记录，用于纯逻辑教学。字段：

- `case_id`：本目录内稳定的合成用例编号。
- `material_code`：`SYN-MAT-*` 虚构物料标记；不映射 SAP 真实主数据。
- `amount_points`：普通业务向量使用无币种整数点数，不代表金额、价格或公司阈值。SYN-09 是 Python-only 的 JSON boolean 类型边界用例，按决策表视为无效；它不代表 ABAP `TYPE i` 参数的转换行为。
- `urgent_flag`：`"U"` 表示教学紧急标记；`""` 表示无紧急标记；其他单字符视为无效输入。
- `expected_action`：参考规则期望值：`"A"` 自动、`"R"` 复核、`"I"` 输入无效。
- `rationale`：与决策表对应的说明，不是业务依据。

所有数据都是手写测试向量，不是抽样、脱敏或衍生自企业数据。不得将它们描述成真实流程验证集或统计代表性数据。`material_code` 只是便于练习引用，决策函数不读取它。

核验日期 2026-12-07：

- Python JSON 标准库的 `json.loads` 可读一条 JSON 文本；JSON 本身不支持将多个根 JSON 值直接连续拼到一个 JSON 文档。JSON Lines 则约定每行独立 JSON 值；运行器逐行解析。
- Python JSON 文档对不可信大型 JSON 提示资源消耗风险。本文件是小型、人工合成固定集；若将来读取外部数据，需大小限制与输入校验。
- 标准库 JSON 的行为参考 [Python 3.14 `json`](https://docs.python.org/3.14/library/json.html)，版本标识 3.14.10 文档，适用平台 Python 3；核实日 2026-12-07。

本文件未通过命令行或 Python 解析器运行验证。JSONL 可见内容仍须在未来运行前逐行解析，错误行应记录失败，不可静默跳过。
