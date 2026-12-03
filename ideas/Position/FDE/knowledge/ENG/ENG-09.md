# ENG-09｜SQL 与事务

状态：Draft（独立审查、修订与复验已完成，待项目所有者验收）。SQL 示例偏向通用关系数据库；语法、并发和事务细节依产品/版本而异。示例未连接数据库执行。

## 学习目标与前置知识

前置：ENG-01～08 的 Python、数据结构、异常和 API 基础。学习后应能理解关系表、主外键、SELECT、过滤、JOIN、聚合、NULL、参数化查询和事务提交/回滚，并说明只读分析与业务写入的不同风险。

本文不覆盖 PostgreSQL 调优、ORM、SAP HANA SQLScript 或 ABAP Open SQL；这些需要后续结合具体数据库和系统版本学习。

## 1. 表、行与键

关系数据库以表、行和列保存结构化数据。主键（primary key）唯一标识行；外键（foreign key）表达表间引用并可约束参照完整性。采购订单头表与项目表通常是一对多关系：一个订单号对应多条项目。

查询前要明确每行代表的粒度。订单头按订单唯一，项目表按订单号+项目号唯一，收货明细可能按物料凭证行唯一。把这些表直接 JOIN 后，结果行可能重复订单信息；如果再 SUM 数量，就可能重复计数。先确认键和连接基数，不能用 DISTINCT 掩盖模型错误。

NOT NULL、UNIQUE、CHECK、FOREIGN KEY 等约束可阻止部分无效数据，但不替代应用授权、审批和业务逻辑。

## 2. SELECT、过滤、排序与 NULL

SELECT 明确返回列，FROM 指定表，WHERE 过滤，ORDER BY 排序，LIMIT/FETCH 限制行数。生产查询尽量不要用 SELECT *；没有 ORDER BY 时，不能假设数据库会按插入顺序返回。

    SELECT po_id, plant, status
    FROM purchase_order
    WHERE plant = :plant
      AND status = :status
    ORDER BY po_id
    FETCH FIRST 100 ROWS ONLY;

上述 :plant 仅为参数占位示意，具体格式按数据库驱动。NULL 表示未知或缺失，不等于零或空字符串。判断空值要用 IS NULL / IS NOT NULL；与 NULL 使用等号比较通常不会得到 TRUE。NULL 参与逻辑运算时还会出现 UNKNOWN，筛选条件要用边界样例核对。

    SELECT po_id
    FROM purchase_order
    WHERE delivery_date IS NULL;

不同产品的 NULL 排序默认位置可能不同，重要查询应明确排序规则和并列排序键。

## 3. JOIN 与结果粒度

INNER JOIN 返回匹配两侧；LEFT JOIN 保留左表记录，右表没有匹配时填入 NULL。连接条件应写出业务键：

    SELECT h.po_id, i.item_no, i.material, i.ordered_qty
    FROM purchase_order AS h
    JOIN purchase_item AS i ON i.po_id = h.po_id
    WHERE h.plant = :plant;

一个订单有多个项目，所以订单号在结果中重复是合理的。若再接收货明细，一条项目可能对应多条收货行，结果粒度进一步细化。先按项目汇总收货再连接，可能比直接多表连接安全。不要以 DISTINCT 消除重复输出，却忽略行数倍增产生的聚合错误。

LEFT JOIN 后如果在 WHERE 中对右表字段作非空限制，可能实际变成类似 INNER JOIN 的效果；要根据是否需要保留“无匹配”的左表记录来放条件位置。

## 4. 聚合

COUNT、SUM、MIN、MAX、AVG 汇总一组行。GROUP BY 定义分组粒度，HAVING 筛选聚合结果。COUNT(*) 统计行，COUNT(column) 通常只计非 NULL 值；SUM/AVG 对 NULL 和空集合的处理也要核对。

    SELECT plant, COUNT(*) AS order_count
    FROM purchase_order
    WHERE status = :status
    GROUP BY plant
    HAVING COUNT(*) > 0
    ORDER BY plant;

数量汇总前要确认单位一致、是否纳入取消项目、退货如何处理、时间点是什么。不能因为 SQL 成功执行就认为业务口径正确。

## 5. 参数化查询与 SQL 注入

将用户输入直接拼接到 SQL 字符串，可能改变 SQL 结构，造成 SQL injection。使用驱动提供的参数绑定，使查询结构与值分开。以 Python sqlite3 的问号占位符为例：

    cursor.execute(
        "SELECT po_id FROM purchase_order WHERE plant = ?",
        (plant,),
    )

占位符语法按驱动不同。参数绑定用于值，通常不能直接绑定表名、列名或排序方向；动态标识符应通过固定白名单映射。参数化也不等于授权：查询仍需按当前用户限制组织、工厂、对象和字段。

不要把 token、密码或完整敏感参数写进日志。对生产数据库使用最小权限身份，并设置返回行数上限。

## 6. 事务与 ACID

事务把多条数据库操作作为一个可提交或撤销的工作单元。ACID 是四个常用概念：
- Atomicity 原子性：组内操作整体提交或回滚。
- Consistency 一致性：事务保持约束成立；需由数据库约束和业务逻辑共同实现。
- Isolation 隔离性：并发事务按数据库定义的隔离级别互相影响。
- Durability 持久性：提交后的数据按数据库承诺保持。

    BEGIN;
    UPDATE inventory
       SET available_qty = available_qty - 2
     WHERE material = :material
       AND plant = :plant
       AND available_qty >= 2;
    -- 应用层读取受影响行数，并检查业务条件。
    -- 到此结束 SQL 示意；COMMIT/ROLLBACK 由应用按检查结果分支执行。

应用控制流伪代码（不是可直接执行的 SQL 脚本）：
    if affected_rows == 1 and business_conditions_pass:
        commit()
    else:
        rollback()
        report_conflict()

受影响行数通常由驱动/应用代码读取，具体 API 随数据库驱动变化。只有影响行数符合预期且业务条件通过时才提交；否则回滚并按业务契约报告冲突。此示例只说明事务边界，不是 SAP 库存过账方案。许多系统有 autocommit；驱动的显式事务和连接池行为按产品文档处理。

事务应短小，不要持锁等待用户、模型或外部 API。数据库回滚不能撤销已发送的邮件、SAP RFC、消息或模型请求；跨系统流程须有幂等、状态协调和必要的补偿机制。

## 7. 并发和冲突

多个用户可同时读取、更新同一行。隔离级别会影响并发事务能观察到的数据；具体默认值依数据库。较严格隔离可能导致锁等待或序列化失败，应用需区分可重试冲突和永久错误。

常见策略：
- 乐观锁：读取版本号，更新时带上原版本；版本不符则返回冲突并重新读取。
- 悲观锁：显式锁定目标行；需控制锁定范围和时间，避免死锁。
- 条件更新：在 UPDATE 中加入库存下限或状态条件，再检查影响行数。
- 唯一约束：由数据库防止并发创建相同业务键。

不能因 SQL 更新返回成功就假定跨系统业务流程全部成功。提交响应丢失时结果可能未知，重试前要查询状态或使用幂等标识。

## 8. 制造业只读分析案例

一个采购缺料助手需汇总授权范围内的库存快照。示意：

    SELECT plant, material, SUM(available_qty) AS available_qty
    FROM authorized_stock_snapshot
    WHERE plant = :plant
      AND material = :material
      AND snapshot_at <= :as_of
    GROUP BY plant, material;

表名和占位符仅为虚构示例。执行前需核对物料、工厂、库位、批次、单位、质检/冻结库存、需求日期和数据更新时间。服务端权限过滤不应由模型提示词或用户提交字段代替。返回值应包含数据口径和更新时间，模型只解释计算结果，不负责编造库存数值。

SAP 实际数据源、状态、单位换算和库存类别需按系统版本与客户配置核实。本例不表示某个 SAP 系统存在同名表。

## 9. 常见问题

| 现象 | 常见原因 | 处理 |
|---|---|---|
| 汇总数放大 | JOIN 改变粒度，出现一对多组合 | 检查键和基数，必要时先聚合 |
| 查询漏掉 NULL 行 | 用等号比较 NULL | 使用 IS NULL 并覆盖边界样例 |
| SQL 注入 | 直接拼接外部输入 | 使用参数绑定，标识符用白名单 |
| 并发更新覆盖他人修改 | 无版本条件或锁策略 | 加版本校验并处理冲突 |
| 事务异常后连接不可复用 | 忘记回滚或释放连接 | 按驱动文档 rollback 并归还连接 |
| 返回顺序不稳定 | 没有 ORDER BY | 指定稳定排序键 |
| 单位汇总错误 | 将不同计量单位直接相加 | 先定义转换与分组口径 |
| 本地回滚但远端仍执行 | 外部副作用不在数据库事务中 | 用状态协调、幂等和补偿方案 |

## 10. 实操练习

设计只读查询，统计各工厂开放采购项目的未交数量。写明表粒度、连接键、状态过滤、单位口径和分组字段；说明如果再关联收货明细，怎样避免重复计数。再描述一次扣减可用量的事务边界、并发条件、回滚和外部系统限制。

## 11. 参考答案要点

订单头与项目表按订单号连接，按工厂以及物料/单位确定粒度。只纳入业务定义的开放项目和授权工厂。若加入收货明细，先按项目汇总净收货，再关联；还须处理退货、容差、计划行和单位转换。扣减库存时使用原子条件更新并检查受影响行数，事务异常时回滚。跨 SAP 或消息服务的动作不因本地数据库 rollback 自动撤销。

## 12. 验收标准

学习者能够：
1. 说明表粒度、键和约束。
2. 编写带过滤、连接、聚合和排序的查询。
3. 解释 NULL、JOIN 基数和重复计数。
4. 使用参数绑定并指出动态标识符需白名单。
5. 说明 ACID、提交、回滚和隔离的边界。
6. 为并发、未知提交结果和跨系统副作用设计处理方法。
7. 明确 SQL 示例未在目标数据库或 SAP 环境执行。

## 13. 面试问题

**问：为什么参数占位符通常不能用来代替列名？**  
答：占位符绑定数据值，不改变 SQL 结构。动态标识符应从固定白名单中选择，不能接受任意用户输入。

**问：数据库事务能否一起回滚 SAP RFC 或邮件？**  
答：通常不能。它们不属于同一个数据库事务参与者；需要幂等、状态协调、outbox 或补偿流程。

**问：为什么 JOIN 后 SUM 可能变大？**  
答：多表连接改变行粒度，一对多关系组合会重复出现父记录。要先确认基数并在正确粒度聚合。

## 14. 参考资料

- PostgreSQL 官方教程（SQL 与事务）：https://www.postgresql.org/docs/current/tutorial.html
- PostgreSQL 官方 BEGIN 文档：https://www.postgresql.org/docs/current/sql-begin.html
- PostgreSQL 官方并发控制：https://www.postgresql.org/docs/current/mvcc.html
- Python sqlite3 官方文档（参数绑定与 SQL 注入）：https://docs.python.org/3/library/sqlite3.html
- 占位符格式、隔离级别与事务默认值依数据库产品、驱动和版本而异，须查实际环境文档。
