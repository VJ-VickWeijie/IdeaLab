# ENG-13｜单元测试与集成测试

> 对象：编写 Python 服务、数据转换及 AI 应用的工程师。前置：函数、异常、HTTP、数据库与 Git 基础。示例按 pytest 风格，具体依赖版本以项目锁定文件为准。

## 学习目标
能把业务验收条件转成可重复测试，区分单元、集成、契约和端到端测试，使用 fixture/参数化控制数据，隔离外部副作用，并为 API、数据库和 LLM 应用设计回归检查。

## 测试层次
测试通过可重复证据降低特定变更的风险，不证明程序绝无缺陷。单元测试验证小逻辑，运行快、定位清楚；集成测试验证组件协作，如 API 与测试数据库；端到端测试覆盖接近真实用户的关键路径，成本较高；契约测试检查上下游对字段、状态和兼容性的约定。测试金字塔只是反馈成本的启发式，风险高的流程需要足够集成证据。

## 从需求拆用例
以“订单查询只显示授权字段”为例，覆盖：
- 正常：合法用户收到允许字段。
- 边界：无结果、缺省字段、分页边界。
- 错误：不存在、数据库超时、上游故障。
- 权限：未登录、组织越权。
- 安全：注入输入、日志不保留敏感载荷。
- 副作用：只读查询不写数据库。
关注业务不变量和公开行为；不要只验证私有函数调用次序。

## pytest 基础
pytest 按命名约定收集测试，断言应具体表达行为：

    def visible_fields(roles):
        if "procurement_viewer" in roles:
            return {"po_number", "vendor_name", "status"}
        return set()

    def test_viewer_receives_approved_fields():
        assert visible_fields({"procurement_viewer"}) == {
            "po_number", "vendor_name", "status"
        }

参数化适合重复边界输入；fixture 创建和清理测试依赖，可按函数、类、模块、会话作用域复用。作用域越大，状态共享风险越高，应优先小作用域并显式清理。断言要检查状态码、字段、错误和副作用，不仅是“返回非空”。

## 替身与边界
Mock 用于替代外部依赖并检查重要交互；Stub 提供固定响应；Fake 是简化但可运行的实现。它们加速单元测试，却不能证明真实数据库或 SAP 连通。替换网络、时钟、随机源等不确定边界，尽量执行真实业务规则；针对关键查询保留测试数据库集成测试。Mock 接口必须与生产依赖一致，避免“mock 通过、生产失败”。

测试不得默认连接生产。凭据需使用隔离环境的临时凭据，数据使用合成数据。

## API 与数据库集成
FastAPI TestClient 可直接与应用代码交互，无需真实 socket；同步测试可使用普通 def。需要直接 await 异步依赖时，使用官方异步测试方案。测试应用 lifespan 时确保启动和关闭逻辑确实运行。

    from fastapi.testclient import TestClient

    def test_missing_auth_is_rejected(app):
        with TestClient(app) as client:
            response = client.get("/purchase-orders/450001")
        assert response.status_code in {401, 403}

状态码应以接口契约为准。数据库集成测试使用隔离临时数据库、容器或 schema，每个用例可重复且清理可靠。若用事务回滚，确认连接池及多连接写入不会逃逸事务。SQLite 不必然等价于 PostgreSQL；类型、事务和 SQL 行为可能不同。迁移测试需覆盖已支持版本到新 schema 的升级。

## AI 应用测试
确定性预处理、权限、检索过滤、schema 校验可使用传统单元/集成测试。LLM 不宜用单句逐字快照作为唯一标准；检查结构有效、引用可追溯、拒答符合策略、工具调用被约束等属性。维护固定回归集并记录模型、提示版本、参数和数据快照；跨版本分数需谨慎比较。外部 API 用 mock 验超时与错误映射，再用少量隔离 smoke test 验证连接。提示、响应和日志不应包含真实客户数据。

## 常见失败诊断
- 单测通过、全量失败：查全局状态、顺序依赖、fixture 作用域和并发竞争。
- 偶发失败：查随机数、真实时间、网络和限流；不要靠重试掩盖竞态。
- Mock 过多：恢复关键业务逻辑和接口边界的真实执行。
- 只测成功：补充失败、边界、权限和重复调用。
- 线上失败但测试通过：核对配置、权限、数据量、版本、网络及部署差异，补充暴露差异的集成或契约测试。

## 企业案例
采购助理 AI 查询订单摘要：单测检查字段白名单；数据库集成测组织隔离和分页；API 测未授权响应与字段过滤；回归集检查回答引用检索证据、无证据时拒答。SAP smoke test 仅连接经授权的隔离租户。验收报告区分自动验证、人工验证和未验证项，CI 不指向生产。

## 练习
某接口测试只断言 HTTP 200。接口会查订单、检索文档并调用 LLM。设计五项验证并归类。

### 参考答案
可验证：未认证拒绝（API集成）；跨组织数据不可见（数据库集成）；字段仅限白名单（单测/API）；检索文档符合权限（检索集成）；无证据时拒答（回归评测）；引用存在于检索结果（确定性测试）；模型超时不泄露载荷（mock单测/API）。记录数据、模型版本和未验证风险，不声称已测试生产。

## 验收标准
- 可按风险选择单元、集成、契约和端到端测试。
- 覆盖正常、边界、失败、权限和安全情形。
- 合理使用 fixture、参数化和替身并隔离数据。
- 能为 API、数据库及 LLM 非确定性结果选择适当断言。
- 清楚区分自动证据、人工检查和未验证项。

## 来源与执行说明
- pytest 官方文档：https://docs.pytest.org/en/stable/
- Fixtures：https://docs.pytest.org/en/stable/how-to/fixtures.html
- 参数化：https://docs.pytest.org/en/stable/how-to/parametrize.html
- FastAPI Testing：https://fastapi.tiangolo.com/tutorial/testing/
- FastAPI Async Tests：https://fastapi.tiangolo.com/advanced/async-tests/
- 示例未在本项目环境运行；落地前按锁定依赖和隔离测试环境验证。
