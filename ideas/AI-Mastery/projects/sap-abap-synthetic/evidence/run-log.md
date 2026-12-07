# SAP 合成练习素材运行日志

## 当前状态（2026-12-07）

以下均是状态声明，不是验收通过：

- `abaplint` 静态检查：`not-run`。未安装 Node/npm 依赖，未调用 CLI，未下载 package tarball，未检查 lint 退出码/diagnostics。
- Python 参考向量执行：`not-run`。未执行 `python/run_vectors.py`，没有通过/失败计数。
- SAP ABAP Unit / test doubles / ATC / 系统集成：`needs-platform-validation`。当前任务没有 SAP 系统授权或目标 release 环境。
- 配置 Schema 校验：`not-run`。Schema URL 与字段按官方资料整理，未调用 JSON Schema validator 或 CLI。
- package-lock 依赖解析：`executed-pass`（只表示生成锁文件，不是代码测试）。2026-12-07 执行 `npm install --package-lock-only --ignore-scripts --no-audit --no-fund --package-lock=true`，退出码 0；Node `v24.17.0`、npm `11.13.0`；生成 npm lockfile v3，精确解析 `@abaplint/cli@2.120.116` 及 integrity。SHA-256：`C88E009AFBCF52C39D13943D13098B56EC07E1F4E374F4063BDC7A6D84DA7A80`。未安装包、未运行 lifecycle scripts、未执行 audit。此结果不证明 CLI 可运行、配置兼容或源码正确。

## 研究核对记录

- 核对日：2026-12-07。
- abaplint CLI 固定研究版本：`@abaplint/cli@2.120.116`。来源为 npm 官方包页面当日显示的版本；锁文件解析证实精确版本可由 registry 解析。不宣称这是当日 `latest`，也没有安装或运行该包。
- 依赖锁文件生成记录：Node `v24.17.0`、npm `11.13.0`，lockfile v3。只解析 manifest 和 registry 元数据；未下载 tarball、安装依赖、执行生命周期脚本或检查 CLI。
- abaplint 官方源码仓库当前 `packages/cli/package.json` 页面展示另一版本值，说明主干和 npm 发布页可能不同步。后续必须核对 npm 上的精确版本、二进制与 engine，不得只相信主干 `main`。
- 官方 CLI package metadata 声明 Node `>=22.0.0`；这不是本机 Node 版本检查。
- 目标语法 `v757 / Normal` 是练习固定假设，意为教学 ABAP 7.57 语法设置；不是从真实 SAP 系统探测得到。
- 配置 `$schema` 指向 `https://schema.abaplint.org/schema.json`；核对 Schema 文本确认 `global.files`、`syntax.version.release/language`、`errorNamespace` 及 rules 字段形状有效，release enum 中含 `v757`，`check_syntax`/`parser_error` 是接受布尔值的规则字段。本次未把 schema 下载到仓库，也未对当前配置调用 validator，更未证明候选 CLI 与该动态 Schema 兼容。
- 规则选择仅开启 `check_syntax`、`parser_error`、`line_break_style` 和 `final_newline`。规则参考 `rules.abaplint.org`，当前网站内容显示规则目录版本 `2.120.136`，与 pinned CLI 不同；具体规则 schema/CLI 兼容性未验证。若配置不能在 2.120.116 中被接受，应修订并记录，不能静默改用更新版本。
- 锁文件只固定 npm 解析出的包图和 integrity。安装、运行 CLI、abaplint 配置校验和 ABAP lint 仍为 `not-run`。
- ABAP 源文件采用 `.prog.abap` 名称形态。abaplint 项目要求按 abapGit 序列化组织；本练习未从 SAP 导出 `.prog.xml` 元数据，也未验证 CLI 对此最小文件布局的解析行为。后续检查前应确认最小 metadata 要求。
- Python 代码只使用 Python 标准库 `json`、`pathlib`。官方参考：[Python 3.14 JSON](https://docs.python.org/3.14/library/json.html)（3.14.10 文档）；核实日 2026-12-07。没有执行器版本检查；项目未使用 `unittest`。

## 未来运行记录模板

### Check A — abaplint 静态检查

- 状态：`not-run`
- 日期：未运行
- 环境：Windows 版本待记录；Node/npm 版本待记录；目标 ABAP `v757 / Normal`
- CLI 版本：计划 `@abaplint/cli@2.120.116`，实际版本待运行输出确认
- 操作：待在获批准的临时副本检查包/依赖/lockfile后填入
- 退出码/完整输出：未运行
- 可支持：该 CLI/配置识别的静态发现范围
- 不可支持：SAP 编译、运行、DB、副作用或业务流程正确
- 证据文件/哈希：待记录

### Check B — Python 向量

- 状态：`not-run`
- 日期：未运行
- 环境：Python 版本待记录；无第三方依赖
- 命令：未来可在隔离副本中运行 `python python/run_vectors.py`
- 实际输出/计数：未运行
- 可支持：Python 参考函数对列出 JSONL 输入的结果
- 不可支持：ABAP 与 Python 等价、全输入空间正确或 SAP 运行正确
- 证据文件/哈希：待记录

### Check C — SAP 平台验证

- 状态：`needs-platform-validation`
- 日期/系统/release/客户端/授权：待具备获批环境后填写
- ABAP Unit/test doubles/ATC/集成检查：未运行
- 停止条件：无目标系统权限、系统版本不匹配或需真实企业数据时立即停止
