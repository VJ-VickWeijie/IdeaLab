# AM-P04｜本地可检索知识库：生命周期设计包

> 项目状态：设计稿；所有执行证据均为 `not-run`。没有运行分块、索引、embedding、模型或 API，也没有填写检索/评分结果。

## 项目目标

用小型、全人工合成的知识集设计一套可更新检索库。追踪每条记录的来源、版本、重复、有效期、撤回/删除状态；准备带引用查询、无答案/冲突场景、期望证据和空白评测记录，供 2027 年获准的个人实践使用。

### 关联课程与先修

- 关联课程：AM-04-04、AM-04-07、AM-04-08。
- 前置：了解来源与元数据，能区分来源证据和模型生成内容。
- 课程目录目标映射：管理版本变化、重复内容、失效和删除传播。
- 课程练习证据映射：模拟资料更新，证明旧版本已追踪处置。此交付中的“追踪”指维护记录已设计，不代表索引中旧版实际移除。

## 输出文件

```text
AM-P04-knowledge-lifecycle/
├── README.md
├── data/
│   ├── manifest.csv
│   ├── SYN-KB-001-v1.md
│   ├── SYN-KB-001-v2.md
│   ├── SYN-KB-002.md
│   ├── SYN-KB-003-v1.md
│   ├── SYN-KB-003-v2.md
│   ├── SYN-KB-004-expired.md
│   ├── SYN-KB-005.md
│   ├── SYN-KB-005-COPY.md
│   ├── SYN-KB-006-v1-active.md
│   ├── SYN-KB-006-v2-withdrawn.md
│   └── SYN-KB-007-A.md / SYN-KB-007-B.md
├── queries/
│   └── eval-set.jsonl
├── events/
│   └── EVT-006-WITHDRAWAL.json
├── answers/
│   ├── expected-answers.md
│   └── expected-evidence.md
├── design/
│   ├── index-design.md
│   └── update-scenarios.md
└── evidence/
    ├── eval-record-template.csv
    └── run-log.md
```

该目录树是项目交付内容清单；若某文件未实际创建，不得宣称已交付。本 README 中运行记录以项目的 `evidence/run-log.md` 为权威。

## 数据来源与许可依据

所有 `SYN-KB-*` 内容、元数据、变更和查询均为本项目作者人工编写的虚构教学材料，不摘录公开网页、实际公司制度、客户资料或 SAP 内容。`license_or_basis` 记为 `author-created synthetic; no third-party text`。它们是可审查的合成 fixture，不对应任何真实 NAS、IdeaLab 实际配置或组织政策。

## 环境、工具与版本

- 操作系统：个人 Windows（练习设计目标，不是运行结果）。
- 设计工具：UTF-8 Markdown/CSV/JSONL 文本编辑器；无特定版本要求，not-stated。
- 检索器、模型、embedding、分块器：尚未选型；`not-run`。
- 网络与权限：项目材料可离线审阅；不需要 API key、外部网络、NAS、GitHub 授权、GPU 或管理员权限。
- 不调用付费 API，不上传任何文件，不连接企业/SAP 系统。

## 项目数据模型与检索设计

具体元数据字段见 [`data/manifest.csv`](data/manifest.csv)，计划中的分块与过滤规则见 [`design/index-design.md`](design/index-design.md)，事件顺序见 [`design/update-scenarios.md`](design/update-scenarios.md)。两份文件只定义预期处理；没有实际生成 chunks、embedding 或索引文件。

数据集覆盖：

- 同一逻辑文档有新旧版本：`SYN-KB-001`、`SYN-KB-003`。
- 完全重复候选：`SYN-KB-005` 与 `SYN-KB-005-COPY`。
- 已过有效期：`SYN-KB-004`。
- 已撤回/删除传播对照：`SYN-KB-006@1` 是预期 active 且曾进入合成基线索引的**设计快照**；`SYN-KB-006@2` 关联撤回事件 `EVT-006-WITHDRAWAL`。此状态是 fixture 设计，不代表实际索引运行。
- 处于相同有效期且事实冲突的来源：`SYN-KB-007-A/B`。
- 当前有效规则及无答案问题：见 `SYN-KB-002` 和 queries 文件。

## 操作步骤

以下仅为未来获准练习的方案，本阶段不执行：

1. 复制本项目到个人临时目录，保留原始 fixtures 不变。
2. 根据 `manifest.csv` 审查文档来源、版本、有效期、重复与状态。
3. 阅读 `index-design.md`，为所选的本地检索器写明分块与来源映射；未选工具时仅完成人工设计。
4. 将 JSONL 查询与 `expected-evidence.md` 对照，先独立回答再看 `expected-answers.md`。
5. 如果未来运行真实检索，固定语料快照、工具/模型/索引版本、配置和日期；按查询逐条保存原始命中与回答，并完成引用/拒答人工审核。
6. 仅在有真实运行输出后，填写 `eval-record-template.csv` 副本的实际结果和评分；证据不足的列留空，不能抄填答案 key。
7. 以 `update-scenarios.md` 演练新版生效、重复处理、过期排除、撤回传播和回归查询；分别记录源文件、索引和缓存状态。
8. 按清理步骤删除临时索引和练习副本；保留的证据仅含合成内容及必要日志。

## 验收标准

1. manifest 每条资料均有稳定 ID、版本、source type、合成/许可依据、有效期、状态和替代/重复关系。
2. 查询集至少覆盖有答案、历史版本、冲突、重复、过期、撤回删除传播、无答案问题。
3. 每个查询有预期证据和人工答案 key；引用指向精确的 `doc_id@version`。
4. 无答案题不接受模型常识补全；冲突题要求指出冲突，不能任意挑选。
5. 更新方案分别核对源文档、分块/索引、缓存和输出引用；未知传播范围如实标记。
6. 评测表无预填分数；实际分数只允许由实际运行或带评分人身份/日期的人工评分产生。
7. 当前状态是设计包：不满足“检索召回/删除传播运行通过”的结论，不能将预期证据当作实际证据。

## 清理与回退

当前没有运行产物需要清理。未来练习只删除自己的临时副本和本地测试索引，保留项目中的合成源数据。先记录索引目录和使用工具的删除方式，再确认本次测试服务结束。不得对真实知识库或 NAS 执行删除操作；不确定临时索引边界时停止并寻求环境所有者指导。

## 外部平台依赖与未验证事项

- 当前没有外部平台连接或费用。
- 实际检索器、分块策略、缓存/备份保留、删除最终一致时间、模型回答引用能力均未验证。
- OpenAI Retrieval API 文档仅作为托管向量库行为的官方示例，不表示本项目使用该 API、账户具备功能或数据已上传。
- 如在 2027 年学习时选择具体工具，重新核实它的费用、许可、版本、日志/数据保留和彻底删除范围。

## 来源与版本

项目场景和材料为人工合成，不依赖第三方语料。机制说明参见课程 [AM-04-08](../../curriculum/04-knowledge-data-management/AM-04-08-knowledge-lifecycle.md) 第 11 节的官方来源登记。主要参考 OpenAI API 官方 [Retrieval 指南](https://developers.openai.com/api/docs/guides/retrieval)、[删除 vector store file API](https://developers.openai.com/api/reference/resources/vector_stores/subresources/files/methods/delete) 和 [删除 File API](https://developers.openai.com/api/reference/resources/files/methods/delete)，均于 2026-12-07 核实，页面/API 版本未标注（`not-stated`）。这些是特定 API 行为，不构成所有本地/云检索框架的行为保证。

## 证据状态

逐项权威日志见 [`evidence/run-log.md`](evidence/run-log.md)。项目整体目前为设计稿，所有运行检查 `not-run`；评分表是空白模板。不得填写虚构分数、索引 ID、命中结果、删除回执或耗时。
