# S4HANA-03｜CDS 数据建模与权限

> 目标 SAP S/4HANA 2021 ABAP Platform。CDS 语法、View Entity、授权注解、API 发布状态随 ABAP Platform 版本变化；本文示例为概念，必须在目标系统验证。未连接企业系统。

## 1. 学习目标与前置

完成后能够解释 CDS 数据模型如何承载业务语义、Association/Join 基数如何影响结果、DCL 如何限制读取数据，以及如何设计权限和测试。前置 ABAP-01/02/09、S4HANA-01/02。

## 2. CDS 为什么重要

Core Data Services（CDS）在 ABAP 层定义可复用数据模型，可包含字段映射、关联、计算、过滤、注解、单位/币种语义和访问控制。应用、分析和服务可复用这些视图。CDS 能减少重复 SQL 和集中业务语义，但不会自动保证业务逻辑正确、授权安全或性能最佳。

在 S/4HANA，SAP Virtual Data Model（VDM）由 CDS 视图等对象构成。开发者应优先找标准 released view/API，确认其语义和授权，再决定是否自建视图；不要因为底层表可以 SELECT 就绕过应用模型。

## 3. CDS 模型构成

- **Data Definition（DDL）**：定义 CDS Entity/View 的字段、数据源、关联和注解；
- **Association**：描述从实体到相关对象的关联，常延迟展开，消费者按需使用；
- **Cardinality**：表达关系基数假设；需符合真实业务数据，否则结果/优化可能错误；
- **Annotation（注解）**：提供标签、分析、金额/数量单位、消费/服务行为等元数据；
- **DCL（Data Control Language）**：定义 CDS 读取授权规则；
- **Consumption/Service Layer**：供 ABAP、分析或 OData 等消费者使用，需确认具体版本支持和发布契约。

不同 CDS 类型及 SAP S/4HANA 2021 语法能力并不相同。View Entity 的支持时点、访问方式及旧式 SQL View 的兼容区别需按目标 FPS 和官方 ABAP 文档确认。

## 4. Association、Join 与业务粒度

如果一张采购订单项目连接多条收货、发票和质量记录，结果可产生多个组合。CDS Association 并不会消除关系基数；消费者展开关联后仍可能重复行。声明的基数要与真实数据一致，不可为了性能随意标为 1:1。

设计前写清：
- Entity 一行代表订单头、项目、凭证行、批次还是状态？
- 关联键是否含完整组织/年度/对象/行号；
- 是一对一、一对多还是多对多；
- 金额/数量应在何处聚合；
- 外连接/缺失对象是否需保留；
- 单位/币种转换与时间条件如何处理。

## 5. DCL 与授权检查

CDS Access Control 使用 DCL（数据控制语言）定义读取访问条件，可结合传统 PFCG authorization 对象，按用户组织属性过滤可读数据。DCL 与应用事务中的业务授权、API 服务授权、写操作授权并非同一层。

关键原则：
- 注解声明检查方式不等于已经定义正确的授权规则；
- 没有 DCL 或标记绕过检查的对象可能扩大可读范围；
- 被授权读取的 CDS 实体可能返回该模型允许暴露的全部行；
- 外部服务消费者的认证/通信授权仍须配置；
- 使用 privileged access 或绕过路径时必须有明确安全审查。

测试要覆盖有权、无权、多组织、空授权、不同角色和调用方式，确保用户只能看到允许的公司代码/工厂/供应商数据。不能只用开发者管理员账号测试。

## 6. ABAP CDS 与数据库权限边界

ABAP SQL 访问 CDS Entity 时可以触发 ABAP CDS access control；直接从 HANA 原生客户端查询数据库表/生成 SQL Artifact，安全语义可能不同，不能假设自动继承同一 PFCG 权限。使用外部 API 时另有身份/角色检查。应使用受支持访问路径，把权限设计贯穿从用户到服务、CDS、业务对象的数据链。

## 7. 事务码与只读观察

在授权环境中：
- **ADT/Eclipse**：查看 DDL Source、CDS Entity、DCL Role 和发布信息；
- **SE11**：检查传统 Dictionary View/Table/字段；
- **SE16H/SE16N**：数据查看入口，生产使用受限；
- **SU53/PFCG**：授权失败线索/角色显示；
- **ST05/SAT**：SQL 与 ABAP 性能分析。

只读学习者可读定义、注解和关联；不能激活、修改 DCL 或借用高权账号。DCL 对用户结果影响应在受控开发/测试系统以不同测试用户验证。

## 8. 合成案例：跨工厂库存视图

运营人员需要查看工厂库存，但只能访问自己的工厂：
1. 建立业务粒度“物料 + 工厂 + 库存地点 + 库存类型/批次（若适用）”；
2. 选择目标 S/4HANA 2021 标准库存 CDS/API，查字段、授权和发布状态；
3. 若自建 CDS，明确关联基数、单位和库存状态；
4. 用 DCL/PFCG 规则限制工厂；同时验证前端/API用户授权；
5. 以工厂 A、工厂 B、无授权角色做访问测试；
6. 从 ABAP SQL 和服务调用各验证一次，检查是否出现绕过；
7. 对汇总库存与物料凭证明细核对数量和单位。

案例不指定真实 CDS 名称/字段，需按目标系统确认。多组织数据模型与客户特殊库存另行验证。

## 9. 常见问题排查

| 现象 | 原因方向 | 检查 |
|---|---|---|
| CDS 返回比表少的行 | DCL/内连接/过滤条件 | 检查授权结果、来源表、关联与客户端 |
| GUI 与 OData 可见行不同 | 调用用户/服务授权/消费视图不同 | 对比用户、DCL、服务身份与请求过滤 |
| 关联后数量放大 | 基数声明/Join 粒度错误 | SQL trace 行数、业务键和关系数据 |
| 开发者可看，业务用户为空 | PFCG/DCL/角色映射 | SU53、角色和测试用户 |
| CDS 激活正常但外部 API 不可用 | 没发布 service/通信角色/接口版本不符 | API契约、服务绑定和通信授权 |
| 注解写了 CHECK 但未限制数据 | DCL 缺失/规则过宽或访问路径绕过 | 检查 DCL、调用方式及实际授权测试 |

## 10. 练习与答案

**练习 1：**CDS 有 AccessControl.authorizationCheck: #CHECK，是否保证数据已限制到当前用户？  
**答案：**不保证。需有正确 DCL 规则、授权对象/角色、调用路径并通过不同用户测试。

**练习 2：**Association 标记 0..1，实际一项目有多条收货，会怎样？  
**答案：**模型基数与数据事实冲突，消费者展开时可能有错误结果或优化假设。应按业务关系修正模型。

**练习 3：**通过 HANA Studio 查到的数据比 ABAP CDS 更多，首先怀疑什么？  
**答案：**ABAP DCL/PFCG 授权、客户端/过滤条件和外部访问路径差异；不能马上认定数据不一致。

**练习 4：**想把 ACDOCA 全字段暴露成内部 OData 服务，风险是什么？  
**答案：**授权过宽、业务语义/粒度不清、敏感字段泄露、性能和版本耦合；应缩小字段、定义 API 契约和授权测试。

## 11. 面试问题

**问：CDS DCL 与 AUTHORITY-CHECK 有何关系？**  
答：DCL 为 CDS 数据读取定义行级条件，可结合 PFCG 权限；AUTHORITY-CHECK 是 ABAP 显式授权逻辑。它们在执行位置与适用范围不同，需要协调。

**问：为什么 CDS Association 需要正确 Cardinality？**  
答：它表达真实关系基数，影响查询展开、结果行数和数据库优化；错误声明可能导致重复/漏行或计划问题。

**问：DCL 是否保护任意数据库直连？**  
答：不应这样假设。DCL 属于 ABAP CDS 访问控制路径，直接 HANA 访问和 API 有不同的身份/权限模型。

## 12. 参考资料与版本说明

- SAP 官方《Access Controls for CDS Entities》介绍 DCL 与 PFCG 集成，页面版本需选择目标 ABAP Platform：<https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_752/bd833c8355f34e96a6e83096b38bf192/7072ee4d6bf41014b5040bee4e204223.html>
- SAP 官方 ABAP CDS Development User Guide，CDS 访问控制章节（1909 文档仅为概念参考，不冒充 2021 完整版本）：<https://help.sap.com/doc/c3a7684e30ab4e25a7f4264c4a9fb67d/1909%20FPS00/en-US/abap_cds_dev_user_guide_EN.pdf>
- 目标 S/4HANA 2021 的 DDL 语法、View Entity 和对象发布状态需从对应系统/文档核验。
- 未进行用户权限、CDS 运行或外部 API 实测。

## 作者自检

- 已解释 CDS 模型、Association/基数、业务粒度、DCL、PFCG及直接数据库访问边界。
- 提供只读入口、合成跨工厂案例、排错、练习答案和面试问题。
- 明确 ABAP CDS、服务和数据库授权不可混同，强调多角色授权测试。
- 作者自检已完成；未进入统一独立审查，不得标记为 Role Reviewed 或 Owner Accepted。
