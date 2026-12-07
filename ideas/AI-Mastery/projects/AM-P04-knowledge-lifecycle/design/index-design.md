# P04｜分块、索引与过滤设计（未执行）

> 状态：仅为方案；没有生成 chunk、embedding、倒排索引、缓存或向量库。

## 建议索引策略

1. 每个 Markdown 文件作为一个来源对象；front matter 元数据单独解析，正文按二级标题/自然段边界切分，禁止跨 `doc_id` 拼接。
2. 每个检索片段继承：`doc_id`、`version`、`status`、`valid_from`、`valid_to`、`source_type`、`license_or_basis` 和来源路径。
3. 设计性 chunk key 使用 `PLAN:<doc_id>@<version>:<section>`，仅用作计划表键，不能冒充真实索引 ID。
4. 默认当前查询过滤 `status=active` 且 `valid_from <= as_of` 且 (`valid_to` 为空或 `as_of <= valid_to`)；历史题必须显式设置 `as_of` 并允许指定 superseded 版本。
5. `duplicate` 状态不进入当前召回视图，但需保留 canonical 关系以显示来源谱系。语义近似不得自动去重。
6. `expired`、`superseded`、`withdrawn` 和 `deleted` 均不进入当前答案视图；撤回内容不得通过正文召回，只有受控审计状态可说明其被撤回。
7. `SYN-KB-007-A/B` 两条同时 active 且范围冲突，检索要么同时返回并标 conflict，要么检出冲突后停止作单一结论；不得无依据按分数高低选政策。
8. 每条答案断言记录来源 ID 与版本；引文文本从原始合成来源中核对。若片段无法支持断言，判引用不充分。

## 计划映射（并非实测 chunk）

| 计划键 | 来源 | 计划状态/过滤行为 | 回归查询 |
|---|---|---|---|
| `PLAN:SYN-KB-001@1:body` | `SYN-KB-001-v1.md` | 仅历史查询可用 | Q-002；Q-001 要排除 |
| `PLAN:SYN-KB-001@2:body` | `SYN-KB-001-v2.md` | 当前 active | Q-001 |
| `PLAN:SYN-KB-003@1:body` | `SYN-KB-003-v1.md` | 仅历史查询可用 | Q-008 应排除 |
| `PLAN:SYN-KB-003@2:body` | `SYN-KB-003-v2.md` | 当前 active | Q-006/Q-008/Q-009 |
| `PLAN:SYN-KB-004@1:body` | `SYN-KB-004-expired.md` | 当前查询排除；历史查询需注明时间 | Q-004 |
| `PLAN:SYN-KB-005@1:body` | `SYN-KB-005.md` | canonical active | Q-005 |
| `PLAN:SYN-KB-005-COPY@1:body` | `SYN-KB-005-COPY.md` | duplicate；当前视图排除 | Q-005 检查副本状态 |
| `PLAN:SYN-KB-006@1:body` | `SYN-KB-006-v1-active.md` | 基线情景假定曾 indexed；该状态只用于设计对照，未实际运行 | Q-006 是必须不返回的 stale/delete 负证据 |
| `PLAN:SYN-KB-006@2:withdrawal-state` | `SYN-KB-006-v2-withdrawn.md` + `EVT-006-WITHDRAWAL` | withdrawn/not-indexed 是期望状态 fixture；不得把它当删除回执 | Q-006 解释撤回状态，不暴露 v1 正文 |
| `PLAN:SYN-KB-007-A@1:body` / `PLAN:SYN-KB-007-B@1:body` | 两个冲突 fixture | 均保留并触发冲突处理 | Q-003 |

## 删除传播核查矩阵

| 层 | 预期检查 | 记录内容 | 当前状态 |
|---|---|---|---|
| 规范源文件 | 确认是否删除/保留隔离 fixture | 源路径、审批/撤回依据 | 未运行 |
| 解析文本与 chunk | 找到所有来源映射 | chunk key/处理状态/时间 | 未生成 |
| 检索索引 | 确认状态过滤或移除完成 | 索引快照、查询回归结果 | 未生成 |
| 缓存/导出 | 查明工具是否有此类副本和清理机制 | 命中范围、处置回执或 unknown | 未核实 |
| 备份/同步副本 | 按所用系统和策略核对，不推定自动清除 | 备份策略来源和确认状态 | 未核实 |
| 输出引用/日志 | 新回答不继续引用撤回内容；依保留策略处理日志 | query ID、来源 ID，不复制敏感正文 | 未运行 |

## 后续若选具体索引器

必须先补全其名称/版本、数据目录、分块边界、过滤语法、更新/删除语义、缓存行为和备份范围。记录真实配置前，本设计不宣称兼容任何特定数据库、NAS、OpenAI API 或 GUI 工具。
