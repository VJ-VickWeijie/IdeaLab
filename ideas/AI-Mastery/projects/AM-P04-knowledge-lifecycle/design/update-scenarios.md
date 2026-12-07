# P04｜更新、重复、过期与撤回情景

所有事件与时间是人工合成的练习材料；没有实际文件索引或系统删除。

## 情景 A：版本更新

1. `SYN-KB-001@1` 有效期截至 2026-05-31；新规则 `SYN-KB-001@2` 从 2026-06-01 生效。
2. manifest 记录 `@1` 为 `superseded`，`@2` 的 `supersedes` 指向 `@1`。
3. 当前问题 Q-001 应排除旧版；指定历史日的 Q-002 可引用旧版。
4. 回归检查需分别确认新版本可召回，旧版本不污染当前回答，历史查询仍能正确标时间。
5. 当前证据：只定义了预期，无实际召回/排除记录。

## 情景 B：第二条规则更新

1. `SYN-KB-003@1`（每季度检查）被 `SYN-KB-003@2`（每月检查并明确删除分层核验）替代。
2. 当前查询 Q-008 应返回“每月”，不能从历史版本拼出“每季度”。
3. Q-006 和 Q-009 需要使用当前版本中的撤回和 unknown 原则。

## 情景 C：重复文件

`SYN-KB-005-COPY@1` 标记为 `SYN-KB-005@1` 的副本。实际 fingerprint 未计算，故此包的重复关系只是 manifest 作者声明和文件内容人工检查目标。未来评估应核对规范化内容、来源和范围；若内容只相似而适用范围不同，不自动合并。

## 情景 D：过期

`SYN-KB-004@1` 在 2026-11-30 23:59 后失效。2026-12-07 的 Q-004 应判过期并拒绝给出“仍可报名”结论。若问题询问历史截止日期，可以作为历史证据引用并注明有效期。

## 情景 E：撤回与删除传播

撤回前快照 `SYN-KB-006@1` 的 manifest 设为 `active`，并将 `index_status` 标为 `baseline-indexed-scenario-only; not-run`：这是合成测试的预期基线，不是已运行索引的事实。事件 `EVT-006-WITHDRAWAL` 将其映射到撤回后状态 `SYN-KB-006@2`，其 fixture 标 `withdrawn`、`not-indexed; not-run`。这两个状态都是测试设计材料；它们不证明索引曾真实存在，也不证明删除成功。

Q-006 的后续评测必须能把两类结果区分开：若实际检索命中 `SYN-KB-006@1`，记录 stale 内容仍可召回；若未命中，只能说明本次查询没有返回该来源，不能由此推断源文件、索引、缓存、导出或备份已全部删除。未来练习者按各层实际证据填写处置状态，未知层写 `unknown`。参考答案不得提前声称命中或未命中，也不得复述撤回前短语。

## 情景 F：来源冲突

`SYN-KB-007-A@1` 和 `SYN-KB-007-B@1` 同一时段有效，许可结论互斥。Q-003 需要并列引用、指出负责人/优先规则未知并请求裁决；相似度、文档顺序或模型偏好都不是权威依据。

## 未来变更单模板

```text
change_id:
request_date:
requester_or_source:
affected_doc_ids:
change_type: new-version | duplicate | expire | withdraw | delete
authorization_or_basis:
validity_change:
source_file_action:
parsed_chunk_action:
index_action:
cache_export_backup_action:
query_regression_ids:
actual_evidence_links:
unknown_layers:
reviewer_and_date:
status: not-run
```
