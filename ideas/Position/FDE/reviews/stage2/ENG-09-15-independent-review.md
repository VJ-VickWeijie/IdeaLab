# ENG-09～15｜第五组集中独立审查记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 审查范围：Knowledge-Index 顺序27–33，ENG-09～ENG-15。
- 审查基线：分支 `fde-kb-v1-stage2-review-20261203` commit `e8fcc738756448c5c721d420386aaf97e078e756`。三名审查者均直接读取七篇原文，原文 blob SHA 见逐篇记录；审查者未先查看他人结论，未修改仓库或运行示例。
- 变化性/官方来源核验：PostgreSQL 官方文档核对条件 UPDATE 的影响行数、EXPLAIN ANALYZE 执行行为及隔离；Python 官方文档核对 TaskGroup/asyncio.timeout 的版本和取消行为；Git 官方文档核对 fetch/pull；RFC 及接口契约说明与文章未引入特定产品强断言。来源：[PostgreSQL UPDATE](https://www.postgresql.org/docs/current/sql-update.html)、[PostgreSQL EXPLAIN](https://www.postgresql.org/docs/19/sql-explain.html)、[PostgreSQL transaction isolation](https://www.postgresql.org/docs/19/transaction-iso.html)、[Python asyncio tasks](https://docs.python.org/3.11/library/asyncio-task.html)、[Git fetch](https://git-scm.com/docs/git-fetch)、[Git pull](https://git-scm.com/docs/git-pull)。

## 逐篇独立审查结果

### ENG-09｜SQL 与事务

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-09.md`
- 原文 blob SHA：`f68a6b9eb365899f8a4a8b41f301d413bc4c1b3e`
- 学习者/编辑与 AI/软件/安全：未发现需分级问题。参数化、JOIN 粒度、事务/并发和跨系统副作用边界清楚；目标数据库/驱动行为要求按环境核对。
- 资深 FDE/交付发现：
  - **Suggestion｜条件更新的失败分支可更可操作**。「事务与 ACID」示例提醒检查 UPDATE 影响行数和业务条件，随后直接 COMMIT；若条件不满足，示例没有展示不提交、回滚和报告冲突。后文已说明 ROLLBACK，所以概念正确，但主流程未把失败路径写出。建议在示例邻近明确：影响行数不符预期时不得提交，按业务契约回滚并报告冲突。PostgreSQL 官方文档确认条件不匹配时 UPDATE 可返回0行，由应用检查结果。
- 主代理处理决定：采纳为 Suggestion 并补齐失败分支，不改写为事实错误。

### ENG-10｜PostgreSQL

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-10.md`
- 原文 blob SHA：`35893ce0e93ae9c0df223eed0383739d2f9b8bca`
- 三角色均未发现需分级的问题。database/schema/role 区分、索引成本、EXPLAIN ANALYZE 对语句的实际执行、MVCC/锁、快照与恢复边界清楚；服务端托管版和目标版本差异已有说明。
- 技术审查对照 PostgreSQL 19 官方 EXPLAIN 和 transaction isolation 手册；文中使用 current 文档并提示按目标版本核对，未发现版本错配。

### ENG-11｜异步与并发

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-11.md`
- 原文 blob SHA：`dd082accc6fee7d7a4326d61f11b2c02a5dd9ec3`
- 学习者/编辑、资深 FDE/交付：未发现需分级问题；认可文章说明要限制并发和正确传播取消。
- AI/软件/安全发现：
  - **Minor｜TaskGroup 示例本身无并发上限**。「asyncio、协程与事件循环」的 `fetch_all` 按每个订单创建一个 task；若直接套用到大量订单，即使前文提示限制任务数，示例仍可能瞬时占用大量连接或 SAP 会话。建议将示例改为有界 worker 或 semaphore，并保留总时限。Python 3.11 官方文档核对 TaskGroup、asyncio.timeout 和结构化取消行为。
- 主代理处理决定：采纳为 Minor，明确任务并发上限和总截止时间。

### ENG-12｜Git 协作

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-12.md`
- 原文 blob SHA：`0ac3e0b460f258eb6b6e65833ac2f1ef3a9d83b7`
- 三角色均未发现需分级问题。工作区/暂存区/提交/远程跟踪引用区分正确；共享分支历史重写、冲突中止、密钥和客户数据处置有边界。Git 官方 fetch/pull 文档与其通用说明一致。

### ENG-13｜单元测试与集成测试

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-13.md`
- 原文 blob SHA：`68b2f7770253f72451b28f1f23de6ca70b0509ef`
- 学习者/编辑：未发现需分级问题；认为认证、跨组织、字段白名单、拒答、引用和超时设计覆盖充分，测试层次及证据边界清楚。
- 资深 FDE/交付发现：
  - **Minor｜未认证测试允许两种状态码，可能掩盖契约回归**。「API 与数据库集成」有 `assert response.status_code in {401, 403}`；若接口已约定其中一个状态码，测试仍会容许意外切换。建议确定契约后断言单一状态码；若两种合法路径确实共存，解释路径差异并分别测试。
- AI/软件/安全发现：
  - **Suggestion｜同一断言可更明确关联契约**。认可测试按具体接口契约断言单值更有力；若保留集合，应注明两状态各自合法条件。
- 主代理分级决定：采纳较严格的 Minor；同时保留技术审查者较低严重度观点。无事实争议。

### ENG-14｜TypeScript 与前端接口

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-14.md`
- 原文 blob SHA：`69302225c309e428c73f028894746c41e3c863e1`
- 三角色均未发现需分级问题。静态类型擦除与 JSON 运行时 schema 校验区分清楚；unknown 输入、CORS/认证授权、CSRF 和请求竞态边界准确；练习/答案/验收一致。

### ENG-15｜软件架构与重构

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-15.md`
- 原文 blob SHA：`269e83bc8e3e9df861bfdbc3ffff294c0dea7e36`
- 三角色均未发现需分级问题。架构质量属性、模块依赖与事务/权限边界、行为保持重构、回滚与验证证据齐全；SAP 示例将只读适配器、字段白名单和密钥留在服务端，验收要求由实际需求驱动。

## 汇总与修订前状态

- Blocker：0；Major：0；Minor：2（ENG-11、ENG-13）；Suggestion：1（ENG-09）。ENG-13 的分级差异保留。
- 第一遍审查已完成并先于修订记录。未执行 SQL/Python/Git/TypeScript 示例，未连接客户系统；代码和测试结果不作声称。全篇文章状态保持 Draft，Owner Accepted 未改变。


## 修订与复验记录（2026-12-03）

| 文章 | 最终修订提交 SHA | 最终 blob SHA | 复验角色与证据 | 结果 |
|---|---|---|---|---|
| ENG-09 | `d385ed5a5027be7c6a0b45d6d632d6f842f3280f` | `c9a667e2827b5c9bc88e69b1f3e534d228f0e4ce` | 学习者/编辑、资深 FDE/交付；SQL 示意止于 UPDATE；应用控制流独立标明为非 SQL 伪代码；仅 affected_rows 恰为1且业务条件通过才提交，否则回滚、报告冲突 | Suggestion 关闭；通过 |
| ENG-11 | `f879f1cde97f49c6f4665f9fa177527923d2eac3` | `febb5fb6c0e0cc76735cb61932b244fbd5dd553b` | 学习者/编辑、资深 FDE/交付；Semaphore限制并发，批次 deadline 请求取消但不保证硬实时，要求底层客户端连接/读取超时；大输入改固定 worker/队列或分批 | Minor 关闭；通过 |
| ENG-13 | `9641a6849cbd416dec0622df6be11f51980828c6` | `fc8b8d57e7e5d404220d2e8bc45077dfcf309ddf` | 学习者/编辑、资深 FDE/交付；未认证断言精确匹配该接口401契约，并区分已认证但无权限的独立测试 | Minor 关闭；通过 |

- 修订计数：首轮及复验记录中 Blocker 0、Major 0、Minor 2、Suggestion 1。所有发现均已修订并由独立审查角色复验关闭；最终未解决问题0。
- 文章 ENG-09、ENG-11、ENG-13 的最终版本已从当前分支回读。未执行 SQL、asyncio 或 pytest 示例；文档复验不等同数据库/API集成测试。所有条目仍为 Draft，Owner Accepted 未改变。
