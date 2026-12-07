# AM-P04｜运行与评测日志

> 本文件当前仅记录设计边界；不得将空模板当作运行证据。评分和实际命中均未填写。

## 项目级状态

- **项目状态：** 设计稿
- **数据集：** 人工合成；文件见 `../data/`
- **检索/索引状态：** `not-run`。`SYN-KB-006@1` 的 `baseline-indexed-scenario-only` 是合成对照场景，不是运行证据。
- **模型/API 状态：** `not-run`；未调用
- **费用：** 未产生 API 调用；没有相关运行费用
- **网络/外部服务：** 未连接
- **GitHub 写入：** 未进行（本任务不提交 GitHub）

## 检查项

- **检查项：** 来源/版本/许可元数据设计
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 无运行环境
- **操作或命令：** 未执行
- **预期结果：** manifest 能表示新旧、重复、过期、撤回和冲突状态
- **实际结果：** 未运行
- **证据位置与限制：** manifest 是教学设计文件；不代表数据被程序验证、哈希或索引。

---

- **检查项：** 检索查询、引用与答案/拒答行为
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 未选择检索器、模型或 embedding
- **操作或命令：** 未执行
- **预期结果：** 由 `queries/eval-set.jsonl` 与 `answers/expected-evidence.md` 定义未来核验目标
- **实际结果：** 未运行
- **证据位置与限制：** `expected-answers.md` 是人工答案 key，不是实际检索输出；评测表的 score 留空。

---

- **检查项：** 更新、过期、撤回/删除传播
- **状态：** `not-run`
- **日期：** 未运行
- **环境/版本：** 无索引/缓存/文件服务
- **操作或命令：** 未执行
- **预期结果：** 逐层记录源、分块、索引、缓存、导出/备份状态，并重放回归查询
- **实际结果：** 未运行
- **证据位置与限制：** `design/update-scenarios.md` 是计划；未执行删除，也不能声称内容已从任何副本清除。

## 后续运行记录追加模板

```text
run_id:
date_and_timezone:
operator:
reviewer:
OS_and_version:
tool_and_exact_version:
corpus_snapshot_or_git_ref:
network_and_permissions:
operation:
queries_and_raw_outputs_location:
source_ids_and_versions_seen:
deletion_propagation_layers_checked:
scores_and_scoring_method:
failures_and_recovery:
cleanup_and_process_stop_evidence:
status: not-run
limitations:
```

只在真的执行后改状态。API 费用、上传范围和删除策略需在任何托管实践前另行审批；本项目设计不构成许可或执行授权。
