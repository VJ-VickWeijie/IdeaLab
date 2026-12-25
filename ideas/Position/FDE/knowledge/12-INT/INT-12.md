# INT-12｜SAP 集成面试

> 本文帮助候选人回答 SAP 与外部系统/AI 应用集成设计问题。接口选择需依据目标 SAP 产品版本、部署形态、发布契约和业务流程核验，不能凭熟悉程度断言通用最优方案。

## 学习目标与前置知识

读者应能比较 RFC/BAPI、IDoc、OData/API和文件/事件等模式，说明同步/异步、事务、幂等、权限、错误和升级影响。前置知识：SAP业务对象、ABAP、HTTP、消息处理、S/4HANA与ECC基本差异。

## 1. 先问清需求

明确业务对象和读/写、副作用、同步响应需求、吞吐/批量、数据范围、延迟、顺序、可靠性、目标版本/部署、认证、监控和责任方。接口技术应从业务语义与运维条件推导，而非一概使用RFC或OData。

## 2. 常见模式比较

- **RFC/BAPI**：同步函数调用，适合目标系统支持且契约明确的业务操作；需处理 SAP LUW、返回消息、授权及超时未知。
- **IDoc**：结构化异步消息，适合松耦合批量/业务消息；要监控状态、重放、队列和最终对账。
- **OData/REST API**：HTTP资源/操作契约，适合Web消费者；核验服务发布、元数据、分页、过滤、认证、CSRF/并发语义。
- **文件/批处理**：可用于大批量交换但延迟高，需文件完整性、加密、去重、版本和失败回收。
- **消息/事件平台**：适用于异步分发/解耦，但不自动保证业务顺序/幂等或端到端事务。

ECC到S/4HANA迁移需检查Simplification Items、接口清单、BP/CVI、数据模型、API支持与权限；不能只看连接可用。

## 3. 面试案例：采购订单只读查询

以用户和公司代码权限为输入，调用目标版本批准的PO只读业务服务；只返回订单/项目键、状态口径、必要数量日期和来源时间；按服务端分页/过滤。由确定性代码计算逾期/未交，模型仅解释。API超时后标记未知/过期，不让模型猜测；通过对象键与SAP标准报表对账。对每次调用记录用户、接口版本、请求ID和结果类别。

## 4. 可靠性和数据一致性

请求具有唯一ID；仅对经接口契约确认无副作用且允许重复的读调用，采用有限次数、退避和总时限重试。不能仅凭“读操作”名称推断其可安全重复；未知结果按目标接口契约查询状态或对账。写操作要幂等键/结果查询/补偿。区分传输、应用处理、更新提交和业务对象状态。异步接口具备死信/错误队列、受控重放、顺序策略和对账。跨系统不假设一个COMMIT覆盖全部参与者。

## 5. 安全与升级

使用最小权限通信身份，组织权限在可信后端执行；不直连更新标准表；密钥安全存储并轮换；网络路径受控。记录字段/数据分类、保留策略和数据流。升级前确认接口发布/弃用、结构、字段语义和兼容性；通过契约/集成回归，保留回滚与双系统切换计划。

## 6. 练习与答题要点

1. 供应商主数据每日同步、可延迟10分钟：比较IDoc/批处理与同步API，并定义重放/幂等。
2. 只需用户即时查询订单：可评估只读OData/API或经支持的RFC/BAPI，比较延迟、权限、分页与业务语义。若讨论重试，先核实调用无副作用且可重复的接口契约；未知结果按服务契约查状态/对账，不能只根据“读”这个名字重试。
3. 接口返回成功但对象不存在：核对业务消息、提交、异步任务、错误日志和对象键。
4. 如何证明支持S/4目标版？查官方API文档、Simplification/Readiness工具、实际服务元数据和非生产集成测试；保存版本证据。

避免答案：“所有SAP接口都用RFC”“IDoc一定可靠”“OData天然安全”“ECC接口都能原样迁移”。

## 自检与验收标准

本文覆盖接口模式、需求澄清、事务/幂等、安全及版本迁移。未连接SAP系统。验收者应能针对给定需求选出候选方案并指出必须查证的目标系统证据。

## 参考资料

1. SAP Help Portal, [RFC Interface](https://help.sap.com/docs/SAP_NETWEAVER_AS_ABAP_752/753088fc00704d0a80e7fbd6803c8adb/4889653184b84e6fe10000000a421937.html)。
2. SAP Help Portal, [Processing IDocs](https://help.sap.com/docs/ABAP_PLATFORM_BW4HANA/8f3819b0c24149b5959ab31070b64058/4b7146bb65e2265ce10000000a421937.html)。
3. SAP Help Portal, [SAP Gateway and OData](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/22bbe89ef68b4d0e98d05f0d56a7f6c8/24d9ac6065954bf7a61f2dc9040f7870.html)。
4. SAP Help Portal, [Functions of SAP Readiness Check — Interface Analysis](https://help.sap.com/docs/SAP_READINESS_CHECK/a281af437b3e4ef4a187c7f35a9093e9/69463edf26e44ba8a99e16c0c0e27100.html)。
5. IETF, RFC 9110, [§9.2.1 Safe Methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.1) and [§9.2.2 Idempotent Methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) (HTTP method semantics; SAP RFC/BAPI retryability depends on the target interface contract).
