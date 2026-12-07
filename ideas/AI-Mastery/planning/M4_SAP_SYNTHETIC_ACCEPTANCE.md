# M4 SAP ABAP 合成共享素材批次验收记录

**交付：** `projects/sap-abap-synthetic/`  
**日期：** 2026-12-07（Asia/Shanghai）  
**独立审查：** [SAP_SYNTHETIC_REVIEW.md](../reviews/SAP_SYNTHETIC_REVIEW.md)，由未参与素材撰写的审查上下文完成；结论 PASS。

## 验收断言

| 检查项 | 结果 | 证据/限制 |
|---|---|---|
| 规则规格/决策表 | PASS（静态审查） | 合成规则覆盖负数、非法标记、紧急覆盖、阈值含边界及 Python bool 类型边界 |
| 测试向量 | 9 条完整 | 手工合成 JSONL；Python bool 向量仅验证 Python 类型契约，不模拟 ABAP `TYPE i` 转换 |
| ABAP/Python 双层范围 | PASS（内容审查） | ABAP 为人工构造教学 `FORM`；Python reference 不主张 ABAP 等价；SAP Unit/test doubles/ATC 未运行 |
| abaplint 工具与配置 | PASS（静态文件审查） | 固定研究版 `@abaplint/cli@2.120.116`，目标 `v757 / Normal`；规则站/CLI/Schema 版本差异留待运行前复核 |
| npm manifest/lock | PASS（静态一致性） | package/lock 名称、版本、engine 和依赖对齐；lockfile v3 已生成 |
| lock-only 依赖解析 | `executed-pass`（非代码测试） | 2026-12-07，Node v24.17.0 / npm 11.13.0；`--package-lock-only --ignore-scripts --no-audit --no-fund --package-lock=true`，退出码 0；未安装/下载 tarball/运行脚本 |
| 独立质量审查 | PASS | 3 项 S3 已修复复验关闭；无未关闭 S1/S2/S3 |
| lint/Python/SAP 运行 | 未运行 | abaplint、JSON Schema 校验、Python harness 均 `not-run`；SAP 平台验证 `needs-platform-validation` |
| 数据边界 | PASS | 仅虚构教学数据，无企业源码、真实数据、生产端点、凭据或收费 API |

## 缺陷和限制

- 向量初稿缺少 `bool` 类型边界；已增加 SYN-09 和 Python-only 解释，独立复验一致。
- README 的 lockfile 时态、SAP 官方帮助页标题及未使用的 `unittest` 参考已修订并复验。
- ABAP 最小源码及 `.prog.abap` 文件布局未通过 abaplint 或 SAP 系统验证；CLI 与动态 Schema/规则网站的版本兼容性未核实。
- lock-only 成功只代表 npm registry 元数据解析并生成 lockfile，不代表 tarball 可下载、安装成功、CLI 运行或源码通过检查。

本批次 PASS 代表共享教学素材达到 PR 提交条件；不表示任何课程实验、ABAP 语法或 SAP 行为已通过验证。
