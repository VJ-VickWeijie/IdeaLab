# SAP ABAP 合成练习项目独立审查报告

审查对象：`projects/sap-abap-synthetic/` 全目录。  
审查日期：2026-12-07。  
审查身份：独立质量审查员；未参与项目及代码写作。  
结论：**通过静态审查；无未关闭的 S1/S2。** 三项 S3 文档/覆盖缺陷已由协调者修复并经本审查员复验关闭。报告仅记录审查，不改变项目内容或运行状态。

## 范围与审查方法

审查了以下全部文件：

- `README.md`、`data/README.md`、`logic-spec/decision-table.md`
- `vectors.jsonl`
- `src/z_ai_mastery_synthetic.prog.abap`
- `abaplint.json`、`package.json`、`package-lock.json`
- `python/reference.py`、`python/run_vectors.py`
- `evidence/run-log.md`

静态检查了项目目标和数据边界、规则表与向量语义、ABAP 与 Python 的输入类型/执行范围、abaplint 配置与来源声明、manifest/lockfile 对应关系、命令和执行记录的一致性、相对链接，以及 `not-run` / `needs-platform-validation` / `executed-pass` 的状态措辞。以官方文档页面核对核心来源标题和相应说明，包括 abaplint Getting Started、CLI 官方仓库元数据、配置 Schema/规则目录、abapGit 文件命名格式、SAP ABAP Unit/ATC 帮助页和 Python 3.14 JSON 文档。

依照任务限制，本审查没有执行 Node/npm 命令、CLI、Python、安装或项目实验；没有连接 SAP，也没有把静态阅读当作运行证据。manifest 与 lockfile 的结构/字段比较、JSON 文本静态解析和 Markdown 本地链接检查不执行项目代码。

## 结论与问题统计

| 严重度 | 未关闭 | 已关闭 | 结论 |
|---|---:|---:|---|
| S1 | 0 | 0 | 无敏感数据、权限或状态误报方面的阻断 |
| S2 | 0 | 0 | 未发现阻止项目接受的重大缺陷 |
| S3 | 0 | 3 | 三项覆盖/文档问题已修复并复验 |
| S4 | 0 | 0 | 无其他需单列缺陷 |

### S3 缺陷与复验记录

1. **类型边界缺少向量证据 — 已关闭。** 初审时 `decision-table.md` R1 和 `reference.py` 明确拒绝 Python `bool`（因为 `bool` 是 `int` 子类），但八条向量没有测试此边界。协调者新增 SYN-09，`amount_points: true`，预期 `I`，并在规则/数据说明中注明该向量仅覆盖 Python 类型契约，不模拟 ABAP `TYPE i` 的调用前转换。本次静态复核确认向量、规格、`data/README.md` 和 `reference.py` 的输入/预期语义一致。Python harness 未运行，状态仍为 `not-run`。
2. **lockfile 阶段说明过时 — 已关闭。** 初审时 README 写“版本差异需在生成 lock 前解决”，但同一材料已记录 lock-only 生成完成。协调者将其改为安装或运行 CLI 前仍须重新核实官方主干、registry 版本、Node 引擎、Schema 与 CLI 兼容性；现在与 lock-only 事实及不声称运行的边界一致。
3. **来源标题和无关引用 — 已关闭。** 初审时 SAP 帮助 URL 的显示名不是页面正式标题，且项目仅用 `json`/`pathlib` 却引用 `unittest` 文档。协调者将 SAP 资料标题改为官方页面标题 “Managing Dependencies with ABAP Unit”，并删除未使用的 unittest 引用；run-log 明确项目未使用 `unittest`。重读 README/run-log 后，标题和实际依赖范围一致。

## 各文件审查结果

### 目标、数据与规则

- **README.md：通过。** 目标是模拟少量订单行分类逻辑，未声称是真实业务流程。明确没有企业数据、SAP 连接或生产动作，虚构编号和无币种点数均有说明。三层验证的可支持结论和不可推断范围划分清楚；未来执行步骤标为草案，不与当前执行记录混淆。
- **data/README.md：通过。** 字段定义和人工构造数据来源清晰；说明 `material_code` 不参与判定，`amount_points` 是教学整数点数，SYN-09 是 Python-only 的 JSON boolean 类型边界；对 JSON Lines 行格式和外部输入资源风险有适当限定。文件不宣称已由 Python/CLI 解析。
- **logic-spec/decision-table.md：通过。** 规则优先级、阈值（含 5000）、紧急标记及无效输入分类与实现/向量吻合。明确 Python 非整数/bool 与 ABAP typed 参数转换不是等价模拟；极值、溢出、截断等范围没有被过度外推。覆盖表已包含新增的 Python bool 边界样例。
- **vectors.jsonl：通过（静态核对）。** 9 条手工向量包含合法最小值、阈值前/等于/后、紧急标志、负数、非法 flag 和 Python `true`；expected action 与决策规则逐项相符。没有声称这些手写样本是企业抽样、统计代表样本或完整输入空间测试。

### ABAP、Python 与配置

- **ABAP 源文件：范围说明充分。** 仅为纯逻辑 `FORM`，输入使用 `TYPE i` 和单字符 `TYPE c`；分支实现负值无效、非许可标记无效、紧急/阈值复核、其余自动分类。源码注释和 README 均明确无数据库、SAP API 或审批动作。未进行编译、静态 lint 或运行，因此不判断语法/运行正确性。项目也披露了没有 companion `.prog.xml` metadata，不能把当前小样例误当成完整 abapGit 导出对象。
- **Python reference：范围说明和契约一致。** 显式在 `int` 检查前拒绝 `bool`，拒绝非字符串或非许可标记，按决策表返回标签；docstring 清楚说明不是 ABAP interpreter，也不能证明 SAP 等价。
- **Python runner：证据边界明确。** 只逐行读取固定 JSONL 并调用 Python reference；报告内容将来仅能说明该 reference 对这些向量的结果。无外部访问或第三方包依赖。代码未执行，未宣称通过；运行日志仍记为 `not-run`。本审查不据此推断 harness 对任意畸形 JSON 结构均有健壮处理。
- **abaplint.json：结构字段可追溯。** `$schema`、`global.files`、目标 `v757 / Normal`、命名空间表达式以及四项规则在官方 Schema/规则材料中有对应定义。Schema 和 rules 网站是动态来源，审查发现的规则页显示版本与锁定候选 CLI 不一致；项目已经把此差异作为待执行前复核项，没有宣称配置已经通过该 CLI 验证。

### npm 依赖、运行日志、来源和导航

- **package.json / package-lock.json：静态一致。** manifest 和 lock 根项目的名称、版本一致；声明的 `@abaplint/cli` 精确版本 `2.120.116` 与 lock 根依赖及具体包节点版本一致；根和包节点 Node engine 均为 `>=22.0.0`；锁节点包含 registry tarball URL、integrity、MIT 许可和 CLI binary。lockfile v3 仅有根节点与该 CLI 节点，无未解释的额外依赖。静态核对不验证 registry 上 tarball 当前可下载，也不验证 CLI 可运行。
- **lock-only 命令与 run-log：一致且边界可信。** 记录为 Node `v24.17.0`、npm `11.13.0`，命令 `npm install --package-lock-only --ignore-scripts --no-audit --no-fund --package-lock=true`，退出码 0。根据记录，此步骤仅解析 lockfile/registry 元数据，不安装包、不取 tarball、不运行生命周期脚本、不执行 audit；这只支持“lock-only 解析完成”，不支持配置/代码通过。README 的未来命令已同步为该实际命令。
- **版本来源与直接支持：基本充分并正确披露动态性。** abaplint README 说明目标是静态 ABAP 分析、按 abapGit 序列化组织并建议固定具体版本；Getting Started 页面给 Node 18+ 的一般起步条件，而所选 npm CLI 元数据要求 Node `>=22.0.0`，package/lock 使用更严格值。官方 GitHub `main` CLI metadata 版本高于本次 registry 精确锁定版本；规则目录显示的引擎版本也不同。项目明确披露这类源版本差异，并要求安装/运行前重新核实；没有称锁定版为 latest。Python JSON 文档支持所述 JSON 解析依据；SAP 页面标题和使用范围已修正。来源核实日统一为 2026-12-07，版本无明确修订号的材料按 `not-stated` 记录。
- **安全与链接：通过。** 本地 Markdown 相对链接均能解析；材料要求使用合成输入、隔离副本，不复制企业源码或凭据，不连接 SAP/企业网络。未来安装和 CLI 执行被标为须另行授权的步骤；无部署、远端写入或购买授权指示。

## 当前证据状态与建议

- `abaplint` 安装/运行、Schema 校验和静态 lint 均 `not-run`。
- Python reference/vector harness `not-run`；没有运行输出、通过数量或哈希证据。
- SAP ABAP Unit、test doubles、ATC 和集成验证 `needs-platform-validation`，没有目标系统授权或 release 环境。
- lockfile 生成 `executed-pass` 仅指记录中的 lock-only 解析成功；不应归类成代码测试。
- 建议项目保持当前状态，后续如授权运行，应分别保存版本、命令、退出码和输出，并继续区分 Python 参考结果、abaplint 静态发现及 SAP 环境验证。当前审查结论不批准或声称完成任何上述运行。
