# SAP ABAP 合成练习素材

> 状态：内容草稿，静态研究未运行。素材全部为人工虚构，只用于学习“规则规格 → ABAP 静态检查 → 跨语言纯逻辑向量”之间的证据边界。

## 目标与边界

本目录提供可被后续 Module 01–08 教材引用的共享样例。它模拟一种极简的订单行处理规则：按合成额度和紧急标志将条目标记为自动、复核或输入无效。所有标识符、物料码、情境、数字和规则均为教材作者构造，不对应任何真实公司、SAP 系统、客户、物料、币种、采购流程或生产策略。

**不包含真实企业源码/字段/凭据，也不连接 SAP。** 数据中的 `SYN-MAT-*` 是虚构编号；数字是无币种的教学点数。请不要用企业源码或生产规则替换这些内容。

目录：

```text
sap-abap-synthetic/
├── README.md
├── package.json
├── abaplint.json
├── package-lock.json
├── vectors.jsonl             # 9 条合成向量
├── data/README.md
├── logic-spec/decision-table.md
├── src/z_ai_mastery_synthetic.prog.abap
├── python/reference.py
├── python/run_vectors.py
└── evidence/run-log.md
```

`package-lock.json` 已在获得本次网络权限后，通过 npm registry 对精确 `@abaplint/cli@2.120.116` 依赖图解析生成（Node v24.17.0、npm 11.13.0、lockfile v3）。命令使用 `--package-lock-only --ignore-scripts --no-audit --no-fund`，未安装包或运行生命周期脚本；锁文件仅含该 CLI 的完整性信息，不代表 CLI 已下载、lint 已运行或配置兼容性已验证。目标 ABAP 语法族固定为 `v757 / Normal`。npm 页面显示的版本已实际解析成功，但官方仓库 `main` 与规则网站版本仍存在差异，执行前仍须复核精确版本、Node 引擎、Schema 和 CLI 兼容性。

## 三层验证与不可互换边界

| 层次 | 目的 | 可以支持的结论 | 不能证明 |
|---|---|---|---|
| abaplint 静态检查 | 对按 abapGit 命名约定保存的 ABAP 文本，按固定版本/配置解析和执行静态规则 | 指定 CLI/配置识别到的语法/静态规则结果 | SAP ABAP 编译器接受；目标系统运行正确；数据库/权限/流程行为正确；没有其他副作用 |
| Python 参考实现 + JSONL vectors | 用标准库按已冻结规则规格计算人工测试向量 | 参考 Python 函数对列出的输入返回预期标签 | ABAP 代码等价于 Python；测试覆盖所有情况；SAP 运行时行为正确 |
| 获批 SAP 环境验证 | 在目标 SAP release/system 中按授权执行 ABAP Unit、合适 test doubles、ATC 和/或集成检查 | 实际执行记录覆盖的环境与用例 | 未覆盖系统/权限/数据/业务情境的通用正确性 |

**本次状态：** 第 1 层和第 2 层未运行，均为 `not-run`。第 3 层缺 SAP 环境，标 `needs-platform-validation`。这些状态不得因源码、配置、向量或 Python 参考实现存在而改变。

## 建议使用顺序（仅供未来执行者，不是本次执行记录）

1. 阅读 `data/README.md` 与 `logic-spec/decision-table.md`，先确认输入/输出含义。
2. 在离线副本中人工复核 `vectors.jsonl`，不要把 JSONL 与 ABAP 实参类型差异隐藏掉。
3. 检查已提交的 lockfile 和依赖许可；如依赖树发生变更，重新解析并审阅完整文件及 npm 生命周期脚本。锁文件提高依赖版本可复现性，不代表安装行为无风险。
4. 如在后续课程获得执行授权，在隔离目录中运行 abaplint，并保存工具版本、Node 版本、配置摘要、命令、退出码与完整输出。即使无 findings，也只记静态检查结果。
5. 单独运行 Python harness 并保存 Python 版本、运行命令、向量文件摘要、通过/失败计数和输出。它只验证 Python 参考路径。
6. 如课程后续获得 SAP 系统授权，再对目标 ABAP 版本设计本地 SAP Unit/test-double/ATC 验证；没有实际系统结果时保留 `needs-platform-validation`。

本任务明确没有下载、执行、编译、测试或连接任何服务。以上是未来步骤草案，不是通过结果。

### 未来的隔离命令草案（本次未运行）

以下 PowerShell 仅是后续学员在个人机器上选择执行的示意；npm lock 生成/安装可能访问网络，只有在具备相应网络/下载授权且审阅目标路径后才能执行。它们不得从企业仓库复制源码。

```powershell
# 先检查临时路径，然后只复制此合成目录的副本。
$labCopy = Join-Path $env:TEMP 'ai-mastery-sap-abap-synthetic-lab'
New-Item -ItemType Directory -Path $labCopy -Force
Copy-Item -Path '.\*' -Destination $labCopy -Recurse -Force
Set-Location $labCopy

# 2026-12-07已在获准的 registry 访问下运行并生成当前 package-lock.json。
# 只有依赖树发生变更时才重新解析，然后复核整个锁文件。
npm install --package-lock-only --ignore-scripts --no-audit --no-fund --package-lock=true
# 先审查锁文件与依赖许可，再由后续学习者决定是否安装。
npm ci --ignore-scripts
npm run lint:abap

# 纯本地 Python 标准库 harness，不需要安装 pip 包。
python .\python\run_vectors.py
```

复制命令应由学习者先检查当前目录和 `$labCopy` 的最终解析路径，避免覆盖已有个人资料；如果临时目录不为空，先换一个新目录，不要清理不明目录。`npm install` / `npm ci` 不能称为离线操作；若没有网络权限/缓存，停止并保留 `not-run`。上述命令只用于给出工作流，不是本次运行记录。

## 来源与版本基线

- [abaplint README](https://github.com/abaplint/abaplint) — 官方项目文档，版本页面未标注（`not-stated`）；适用 CLI/静态检查仓库格式；核实 2026-12-07。项目说明源码按 abapGit 序列化组织，并提示语义化版本约定并非严格遵循，建议固定精确版本。
- [Getting Started](https://github.com/abaplint/abaplint/blob/main/docs/getting_started.md) — 官方仓库页面，文档修订 `not-stated`；适用本地 `@abaplint/cli` 和 `abaplint.json`；核实 2026-12-07。页面示例要求 Node 18+，当前官方 CLI package metadata 则展示 Node `>=22.0.0`，本包采用较严格且页面明确列出的 `>=22`；执行前重查。
- [CLI package metadata](https://github.com/abaplint/abaplint/blob/main/packages/cli/package.json) — 官方仓库 `main`，核实页面显示版本与 npm 包页不一致；适用 Node CLI package；核实 2026-12-07。lock-only 已按 npm registry 上的固定精确版本成功生成；主干/registry 版本差异仍须在安装或运行 CLI 前重新核实，不能用 lockfile 推断 latest。
- [@abaplint/cli npm page](https://www.npmjs.com/package/%40abaplint/cli) — 上游项目官方 npm package listing；核实日页面结果可见版本 `2.120.116` 和 Node engine 信息。源页面动态且主干版本不同；本日通过 lock-only 解析确认精确版本可由 registry 解析，不声称它是 latest，也不代表包已安装。
- [abaplint configuration schema](https://schema.abaplint.org/schema.json) — 上游维护的当前 Schema；revision/version `not-stated`，动态自动更新；适用 `abaplint.json`；核实 2026-12-07。本次未下载/校验，也未确认是否与候选 CLI 版本一致。
- [Rules reference](https://rules.abaplint.org/) — 上游规则站；页面标记规则引擎版本 `2.120.136`；适用规则说明；核实 2026-12-07。它与拟固定 CLI 候选版本不同，因此单项配置键和默认值与 CLI 的兼容性仍未验证。对应条目：[check_syntax](https://rules.abaplint.org/check_syntax/)（启用语法和变量解析）、[parser_error](https://rules.abaplint.org/parser_error/)（报告无法识别语法）。
- [abapGit file naming/formats](https://docs.abapgit.org/development-guide/serializers/file-formats.html) — abapGit 官方开发文档，页面版本/修订 `not-stated`；适用 abapGit 对象序列化和文件布局；核实 2026-12-07。`.prog.abap` 形态按约定命名，但本练习未验证必须的 companion metadata。
- [SAP ABAP Cheat Sheets](https://github.com/SAP-samples/abap-cheat-sheets) — SAP 官方样例仓库，主分支版本 `not-stated`；版本选择说明将 `v757` 对应 ABAP 7.57；核实 2026-12-07。这里只用来解释配置标签，不代表某个用户系统 release。
- Python 参考实现只使用 Python 标准库 `json`、`pathlib`。来源：[JSON module](https://docs.python.org/3.14/library/json.html)，Python 3.14.10 文档，适用 Python 3；核实 2026-12-07。运行器本身未执行；Python 实际安装版本未检查；项目当前未使用 `unittest`。
- SAP 对照资料：[Managing Dependencies with ABAP Unit](https://help.sap.com/docs/ABAP_PLATFORM_NEW/c238d694b825421f940829321ffa326a/04a2d0fc9cd940db8aedf3fa29e5f07e.html)（包含测试替身相关说明）、[Test seams](https://help.sap.com/docs/abap-cloud/abap-keyword/test-seam)、[Checking Quality of ABAP Code with ATC](https://help.sap.com/docs/abap-cloud/abap-development-tools-user-guide/checking-quality-of-abap-code-with-atc) — SAP 官方帮助页，页面版本标注 `not-stated`（ATC 文档具体适用版本/功能取决后端）；核实 2026-12-07。只用于说明需要真实目标平台以及测试替身/检查的范围，不表示本项目已运行。

所有上述来源仅表示来源文档在核实日可访问并核过相关说明，不等于执行配置、安装依赖或程序通过。

## 安全与清理

- 不配置 npm registry 镜像、代理 token、个人访问令牌或公司凭据在项目文件中。
- 不连接在线 SAP、SAP GUI/ADT、生产系统或企业网络。
- 所有后续试运行应使用临时目录副本；不要把公司代码/日志复制进本项目。
- 对本目录做本地试验后，移除临时依赖目录、临时日志、构建输出和凭据；保留的只能是合成输入和去敏技术记录。
- 当前无运行服务或配置需要关闭。本素材不授权部署或远程写入。
