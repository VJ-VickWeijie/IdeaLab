# ENG-08｜FastAPI

状态：Draft（独立审查、修订与复验已完成，待项目所有者验收）。示例面向 Python 3.11+、FastAPI 与 Pydantic 2.x 常见用法；未在目标项目运行，具体行为须按锁定版本复核。

## 学习目标与前置知识

前置：ENG-01～07 的 Python 基础、类型/Pydantic、依赖环境及 HTTP/REST。读完应能解释 FastAPI 的路径操作、参数来源、请求校验、依赖注入、响应模型、异常映射和自动 OpenAPI 文档，并把 API 接口与业务/数据访问层分开。

本文不覆盖完整异步编程、OAuth 部署、SQLAlchemy、容器和生产服务器调优。FastAPI 是 Web 框架，不能替代业务规则、身份系统、数据库事务或威胁建模。

## 1. FastAPI 的工作模型

FastAPI 基于 Python 类型注解声明路径操作的参数和响应结构，结合 Starlette 提供 ASGI Web 基础设施，并使用 Pydantic 处理数据模型校验与序列化。请求经过服务器进入应用，匹配路径和 HTTP 方法后调用路径操作函数；函数的声明决定框架如何从路径、查询参数、头部或请求体提取数据。

路径操作函数不仅是普通业务函数：它属于 HTTP 边界，负责把请求契约映射到应用逻辑、把结果映射成响应。复杂计算、SAP 调用和授权判断不应全部塞进一个 endpoint。

最小应用示例：

```python
from fastapi import FastAPI

app = FastAPI(title="Procurement Read API")

@app.get("/health")
def health():
    return {"status": "ok"}
```

开发服务器启动方式与 FastAPI/CLI 版本相关；遵循项目固定依赖和官方教程，不把开发服务器当作生产部署配置。

## 2. 参数来源与请求体模型

FastAPI 会根据路径模板、类型注解和 Pydantic 模型判断参数来源。路径变量用于资源标识；简单类型通常映射查询参数；Pydantic 模型通常表示 JSON 请求体。显式的 Query、Path、Header、Body 标记可让契约更清楚。

```python
from typing import Annotated
from fastapi import FastAPI, Query
from pydantic import BaseModel, Field

app = FastAPI()

class AnalysisRequest(BaseModel):
    plant: str = Field(min_length=1)
    material: str = Field(min_length=1)
    required_quantity: int = Field(gt=0)

@app.post("/shortage-analyses")
def create_analysis(
    request: AnalysisRequest,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
):
    return {
        "plant": request.plant,
        "material": request.material,
        "limit": limit,
    }
```

框架可在请求边界发现字段缺失或类型不符并生成校验响应，但通过校验不代表用户有权查询工厂，也不代表物料和数量符合 SAP 业务规则。授权须按可信认证主体由服务端执行。

不要把复杂查询参数塞进 GET 请求体；HTTP 语义、客户端和中间代理对此的支持不统一。需要复杂过滤时，设计清楚的查询参数或创建只读分析任务资源。

## 3. 依赖注入与分层

FastAPI 的 Dependency Injection 可把共享能力提供给路径操作，例如认证主体、数据库会话、配置或服务实例。依赖可以有子依赖并参与 OpenAPI 参数描述。依赖复用行为受框架机制和作用域配置影响，需按使用版本核对。

依赖注入有助于测试替换和责任分离，但不自动保证安全。授权依赖必须实际验证身份与权限；返回一个用户对象并不意味着它获得所有资源的访问权限。

建议分层：
1. 路由层：解析 HTTP 输入，调用用例，映射输出与状态码。
2. 应用服务层：组织业务流程和事务边界。
3. 领域规则层：执行确定性业务计算。
4. 适配层：连接 SAP、数据库或模型服务。
5. 安全层：认证、对象级授权、审计和限流。

路由中的依赖例子：

```python
from typing import Annotated
from fastapi import Depends, HTTPException

def get_current_user():
    # 教学示意：真实实现应验证签名、过期时间、受众和撤销策略。
    raise NotImplementedError

@app.get("/purchase-orders/{po}")
def read_order(
    po: str,
    user: Annotated[dict, Depends(get_current_user)],
):
    if "procurement_reader" not in user.get("roles", []):
        raise HTTPException(status_code=403, detail="not authorized")
    return {"po": po, "status": "open"}
```

这里故意不实现认证。真实访问控制还需校验用户是否有该订单所属组织、工厂和字段的权限；全局角色不足以替代对象级授权。

## 4. 响应模型、状态码和错误处理

响应模型可定义对外允许的字段，帮助序列化与 API 文档生成。对外响应应与内部 ORM/数据库记录分离，避免新加的内部字段意外泄露。响应模型也不是脱敏授权的替代品，返回前仍需做字段级策略判断。

```python
from pydantic import BaseModel
from fastapi import status

class OrderResponse(BaseModel):
    po: str
    status: str

@app.get(
    "/purchase-orders/{po}",
    response_model=OrderResponse,
    status_code=status.HTTP_200_OK,
)
def read_order(po: str):
    return {"po": po, "status": "open", "internal_cost": 999}
```

响应模型会按其声明处理输出，示例中的内部字段不应出现在公开表示；但必须在目标 FastAPI/Pydantic 版本中验证响应序列化行为。真实项目应主动构造允许字段，避免依赖隐式过滤。

用 HTTPException 或自定义异常处理器表达适当状态码和稳定错误信息。不要捕获所有异常并返回 200，也不要把 traceback、SQL、SAP 内部消息或原始验证输入返回给客户端。记录必要的 request ID 和脱敏诊断，保留内部异常链以便受控排查。若自定义 `RequestValidationError` 处理器，生产响应和日志不得直接包含请求 body；只返回获准披露的错误类别和字段路径。

## 5. 同步与异步路径操作

普通 def 路径操作由框架运行机制处理；async def 适用于调用支持 await 的非阻塞 I/O 客户端。仅把函数改成 async 不会自动让同步数据库驱动、requests、CPU 密集计算变成非阻塞；同步阻塞调用可能占住事件循环，影响其他请求。

选择依据应是整个调用链：
- 端到端使用异步数据库/HTTP 客户端时，async def 配合 await。
- 依赖为同步阻塞库时，评估框架线程池行为或使用同步路径操作。
- CPU 密集任务通常需要进程池、任务队列或独立工作服务，不能靠 async 提速。
- 混用同步与异步代码时明确线程安全、会话生命周期和取消语义。

不要在 async 函数里对每个同步调用直接使用 time.sleep；不要为了时髦把所有端点都改成 async。耗时 SAP 分析可以返回任务 ID，放到后台 worker 执行，并提供任务状态查询。

## 6. OpenAPI 与接口版本管理

FastAPI 根据路径操作、参数注解、Pydantic 模型和描述生成 OpenAPI schema，并提供交互式文档页面。生成文档能减少手工重复，但 schema 仍可能不准确：实际授权、错误、分页、幂等和业务边界需要补充说明并经过契约审查。

版本化路径（例如 /api/v1）是常见方案，重点是定义兼容政策：字段新增是否可选、枚举扩充的客户端影响、弃用期限、错误格式和迁移说明。修改请求或响应模型之前检查消费者，不应认为类型提示更新后旧客户端就自动兼容。

## 7. 制造业只读案例

一个只读采购查询接口可按以下顺序处理：
1. 从请求提取并校验订单号和工厂代码。
2. 验证 token，并检查调用主体对目标工厂和订单的读取权限。
3. 通过隔离的 SAP 适配层执行只读查询，并设置超时与限量。
4. 将数据映射为显式响应 DTO，过滤价格等未授权字段。
5. 记录 request ID、耗时、结果类型和必要审计事件，不记录 token 或整条记录。
6. 将上游超时映射为稳定错误响应；不猜测数据，也不自动改用高权限账户重试。

FastAPI 可组织 HTTP 边界，无法替代 SAP 授权对象、Gateway 配置、组织层级检查或客户的网络安全策略。具体接口要对目标 SAP 版本、定制和实际授权进行验证。

## 8. 测试策略概览

即使当前不运行示例，学习者也应知道接口验证至少需要：
- 单元测试：领域规则与输入边界，不启动网络服务。
- API 测试：状态码、响应字段、错误格式与依赖覆盖。
- 权限测试：无身份、角色不足、跨工厂/对象访问。
- 集成测试：SAP/数据库适配器使用模拟服务或专用测试环境。
- 契约检查：OpenAPI 变化和客户端兼容性。
- 负载/故障验证：超时、限流、上游不可用、响应体过大。

测试时使用 FastAPI 提供的 TestClient/依赖覆盖等官方机制，需依项目固定版本匹配；不要把 mock 测试结果描述为真实 SAP 集成成功。

## 9. 常见问题

| 现象 | 原因 | 处理 |
|---|---|---|
| 参数被当作查询参数而不是 body | 参数类型或模型声明不清 | 用 Pydantic 模型或显式 Body 声明 |
| 校验通过却仍越权 | 把结构验证当授权 | 认证后执行对象/组织级权限检查 |
| 响应意外包含内部字段 | 直接返回数据库对象或无响应 DTO | 显式构造对外模型并验证输出 |
| async endpoint 仍然卡顿 | 调用了同步阻塞 I/O 或 CPU 重任务 | 检查完整调用链，拆分 worker 或使用异步驱动 |
| API 文档和实际行为不一致 | 依赖、错误和响应描述不完整 | 契约审查并测试 OpenAPI 输出 |
| 错误详情泄密 | 原样返回异常、上游响应或验证值 | 统一映射错误码，脱敏并保留 request ID |
| 重复创建后台任务 | POST 缺少幂等/唯一请求机制 | 设计请求 ID、幂等检查和任务查询 |
| 测试通过但生产集成失败 | 只测了 mock 或开发环境 | 在授权测试环境做端到端验证 |

## 10. 实操练习

设计一个只读库存查询 FastAPI endpoint：
1. 接受物料、工厂和最多100条的数量限制。
2. 使用 Pydantic 校验输入。
3. 由依赖取得认证主体，再执行工厂级权限检查。
4. 使用单独的响应模型，只输出获准字段。
5. 说明 SAP 超时如何映射，哪些错误需记录。
6. 解释同步/异步选择取决于什么。
7. 给出单元、API 和权限测试各一个场景。

## 11. 参考答案要点

路由接收请求模型或明确查询参数，约束字符串长度及 limit 范围；认证依赖仅负责得到已验证主体，服务层再比较工厂权限。SAP 适配器设置连接和读取超时，超时映射为可重试性明确的 503/504 类错误而不返回猜测库存；记录 request ID、上游耗时和错误类别，不记录 token/整条物料记录。响应 DTO 只包含物料、工厂、数量、单位、源更新时间。测试分别覆盖确定性规则、API 状态和字段过滤、跨工厂拒绝。

## 12. 验收标准

学习者能够：
1. 说明 FastAPI 如何结合类型注解、Pydantic 和 ASGI 处理请求。
2. 设计路径、查询、请求体、依赖和响应模型。
3. 区分结构校验、认证、授权和领域规则。
4. 解释同步与异步的端到端条件及阻塞风险。
5. 生成并审查 OpenAPI 契约，定义错误和兼容性策略。
6. 为只读 SAP 接口设计超时、日志、字段过滤和权限测试。
7. 明确示例未运行、未连真实 SAP，不能声称生产验证。

## 13. 面试问题

**问：FastAPI 的类型注解能否保护 API？**  
答：它参与参数解析和文档，并可配合 Pydantic 做输入结构校验；身份认证、对象授权、业务约束、限流和敏感字段过滤还需应用显式实现。

**问：什么时候 endpoint 用 async def？**  
答：当主要等待的是支持 await 的非阻塞 I/O，并且依赖链条兼容异步时；同步阻塞函数不会因外层 async 自动变成非阻塞。

**问：为什么响应 DTO 不直接复用数据库模型？**  
答：数据库内部字段可能包含不应公开的数据，存储结构变化也不应无意改变公共契约。独立响应模型可明确字段边界，但仍需授权后构造。

## 14. 参考资料

- FastAPI 官方教程：请求体与 Pydantic：https://fastapi.tiangolo.com/tutorial/body/
- FastAPI 官方教程：依赖注入：https://fastapi.tiangolo.com/tutorial/dependencies/
- FastAPI 官方教程：响应模型：https://fastapi.tiangolo.com/tutorial/response-model/
- FastAPI 官方教程：异步与普通 def：https://fastapi.tiangolo.com/async/
- 以上接口和用法需与项目锁定的 FastAPI、Starlette、Pydantic 版本匹配；本文示例未在项目环境运行。
