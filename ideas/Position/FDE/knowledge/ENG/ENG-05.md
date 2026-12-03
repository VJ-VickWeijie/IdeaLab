# ENG-05｜类型注解与 Pydantic

状态：Draft（独立审查、修订与复验已完成，待项目所有者验收）。示例按 Python 3.11+ 与 Pydantic 2.x 编写；未在本轮安装依赖或执行代码。Pydantic 1.x API 不在本文范围内。

## 学习目标与前置知识

前置知识：ENG-01 的基本类型、ENG-02 的函数和模块、ENG-03 的字典与记录、ENG-04 的异常。目标是用 Python 类型注解说明代码契约，用静态类型检查器尽早发现不一致，再用 Pydantic 在不可信数据进入业务逻辑前执行运行时解析和校验。

核心区别：类型注解主要帮助开发工具和读者理解预期；Python 运行时通常不会自动强制执行它。Pydantic 则会在模型创建/校验时处理输入，并可能转换兼容值；它不能替代业务授权、来源可信度或系统级安全检查。

## 1. 类型注解解决什么问题

类型注解（type annotation）描述变量、参数、返回值及复杂容器的预期类型。它能让 IDE、静态检查器、代码审查者更早发现错传参数、返回值不匹配和字段结构不一致。

```python
def format_order_id(order_id: str) -> str:
    return order_id.strip()
```

注解写出“预期”不等于运行时检查：

```python
def add_one(value: int) -> int:
    return value + 1

# Python 本身不保证外部调用一定传入 int。
```

如果实际传入字符串，是否报错取决于函数操作；注解不是防火墙。对来自 HTTP 请求、文件、SAP 接口、LLM 输出或用户输入的数据，必须做运行时解析和验证。

## 2. 常用类型表达

Python 3.11+ 可使用内置泛型表达容器元素，例如 `list[str]`、`dict[str, int]`；可选字段类型写成 `str | None`。函数返回无有意义结果时写 `-> None`。固定结构可用 `tuple[str, int]`，但业务数据字段多时通常更适合有名字的模型。

```python
from collections.abc import Sequence

def total_open_quantity(rows: Sequence[dict[str, object]]) -> int:
    return sum(int(row["remaining"]) for row in rows)
```

该注解表达容器大致形状，但 `dict[str, object]` 仍过于宽松，静态检查器无法知道 `remaining` 一定存在或可转为整数。注解越精确，工具越能发现问题；也要避免为了通过类型检查而到处使用 `Any`，因为 Any 会绕过许多静态检查。

常见类型：
- `str`：文本和标识符。
- `int`、`float`、`bool`：数值和布尔值；注意 `bool` 与 `int` 在 Python 类型层级中有关联，业务模型要按实际语义校验。
- `T | None`：值可以是 T 或 None，常表示明确允许空值。
- `list[T]`：元素类型为 T 的列表。
- `dict[K, V]`：键和值的预期类型。
- `Literal["open", "closed"]`：有限字符串选项，适合静态分析；运行时输入仍需校验。
- `TypedDict`：描述字典键结构，主要提供静态结构提示，不等同运行时验证模型。

不要把 `str | None` 等同于“字段可以不提供”。类型是否包含 None 和字段是否必需是两个不同概念。后续由 Pydantic 模型的默认值/必填规则体现。

## 3. 静态类型检查的工作方式

静态类型检查器在运行前分析代码，基于注解报告可能的不匹配；工具不属于 Python 解释器本身，需在项目中安装、配置并运行。它无法证明业务逻辑正确，也不能防止运行时输入不符合声明。

例如，若函数声明返回 `int` 却返回字符串，类型检查器可能报告问题；但没有执行检查器，代码仍可运行到某个实际失败点。提交前的可靠流程通常包括格式/静态检查、单元测试和运行时边界校验。具体工具和规则应在项目依赖中固定，本文不宣称运行过 mypy、Pyright 或任何 CI。

注解必须跟实际行为同步。若接口将 `remaining` 从整数改为十进制字符串，而注解和验证模型没有更新，类型声明会变成误导。

## 4. Pydantic 模型与运行时校验

Pydantic 2 的 `BaseModel` 通过类型注解定义字段，并在构造或调用 `model_validate` 时解析输入；失败时抛出 `ValidationError`。常见用途是 API 边界、配置、工具调用参数和结构化模型输出。

```python
from pydantic import BaseModel, ConfigDict, Field

class OrderRow(BaseModel):
    model_config = ConfigDict(extra="forbid")

    po: str = Field(min_length=1)
    plant: str = Field(min_length=1)
    remaining: int = Field(ge=0)
    status: str
```

在常见宽松模式下，Pydantic 可能把兼容输入字符串如 `"12"` 转换为整数 12。遇到不合法值时抛出验证错误。转换行为是数据契约的一部分，不应默认接受任意隐式转换；对关键字段考虑 strict 模式或更精确的字段类型，并为真实输入样本写边界测试。

```python
from pydantic import ValidationError

raw = {
    "po": "PO-1001",
    "plant": "0010",
    "remaining": "12",
    "status": "open",
}

try:
    order = OrderRow.model_validate(raw)
except ValidationError as exc:
    print(exc.errors())
else:
    print(order.remaining, type(order.remaining).__name__)
```

示例展示调用方式，不保证在不同 Pydantic 版本或配置中得到完全相同的错误细节。实际项目应锁定 Pydantic 主版本并验证配置。不要将未经脱敏的 `exc.errors()` 或输入对象直接返回用户或记录到公共日志；错误详情可能包含拒绝字段及输入值。

## 5. 必需、默认值与可空字段

在 Pydantic 2.x 中，字段是否必需由是否提供默认值决定；类型中包含 None 表示值可为 None，不自动使字段可省略。

```python
from pydantic import BaseModel

class SupplierContact(BaseModel):
    name: str
    phone: str | None          # 必需字段，但允许值为 None
    note: str | None = None    # 可省略，缺省为 None
```

此差异影响 HTTP PATCH、配置文件和 LLM JSON 输出：字段缺失与字段显式为 null 常代表不同操作。若需区分三态，可读取模型的字段集合或设计明确的更新模型；不能把所有可空字段都默认为“可忽略”。

带有可变默认对象时，Pydantic 会为字段默认值采用其模型机制；为使意图清晰并兼容复杂默认工厂，使用 `Field(default_factory=list)` 或 `Field(default_factory=dict)`。不要照搬普通函数的可变默认参数写法。

## 6. 额外字段、严格性与别名

API 消费方可能接收模型未定义的额外字段。Pydantic 的 extra 配置可选择忽略、允许或禁止额外数据。对关键业务边界，禁止未知字段可尽早发现上游契约变化；但对需要向前兼容的网关，可能采用不同策略。选择须结合接口版本管理。

字段别名（alias）可把外部名称映射到 Python 属性名，例如外部 JSON 中的 `purchase_order` 映射到内部 `po`。序列化时是否按别名输出也要明确。不要因字段名看起来像敏感信息就默认已实施脱敏；模型字段控制结构，不控制谁有权读。

严格模式（strict mode）限制部分自动类型转换，可在模型级或验证调用中配置。它也不是完整的业务验证：`remaining: int` 仍未表达数量单位、上限或业务有效期间。对数量、金额、状态和标识符需用约束及业务规则分别处理。

## 7. 约束、验证器和模型边界

`Field` 可用于长度、范围等字段约束；跨字段规则可用验证器表达。自定义验证逻辑不应承担访问 ERP、查询用户权限或发起订单修改等副作用，否则校验就会变得不确定、难测试和难复用。验证器应尽量保持确定性。

```python
from pydantic import BaseModel, Field

class ShortageRequest(BaseModel):
    material: str = Field(min_length=1)
    plant: str = Field(min_length=1)
    required_quantity: int = Field(gt=0)
```

这只验证输入格式和基本数值范围，不验证该物料是否属于该工厂、请求人是否有权访问、库存是否实时或 MRP 规则是否适用。授权和数据查询应由明确的服务层执行。

校验错误应映射成稳定、有限的信息，例如字段路径和错误类别；避免暴露内部追踪、敏感字段值或详细系统提示。对结构化 LLM 输出，模型校验只能确认结构与约束，不证明陈述真实。重要事实仍须引用可核验数据并接受业务规则检查。

## 8. 解析、序列化与信任边界

- `Model.model_validate(obj)`：将 Python 对象按模型校验。
- `Model.model_validate_json(text)`：解析并校验 JSON 文本或字节。
- `model.model_dump()`：转换为 Python 字典。
- `model.model_dump_json()`：序列化为 JSON 文本。
- `model_construct(...)`：跳过常规验证创建实例，只应在已确信数据有效且明确理解风险的内部场景使用。

不要把模型实例看作永久安全。实例默认可能可变，字段赋值是否重新验证取决于配置；从内部代码读取的数据也可能因来源、配置变化而失效。模型校验完成后仍需做授权、业务规则、完整性、审计和输出编码检查。

序列化时明确是否排除未设置字段、None、内部字段或敏感字段。不要将整个模型对象直接序列化为对外响应，除非确认所有字段都获准披露。API 响应 schema 与内部数据库记录应分开建模。

## 9. 制造业案例：边界校验和授权分层

一个采购查询接口收取工厂、订单号和可选返回条数。Pydantic 模型负责校验形状和数量边界；服务层负责认证用户、检查工厂权限；数据适配层只读取授权记录；业务规则层解释状态。以下仅示范模型边界：

```python
from pydantic import BaseModel, ConfigDict, Field

class PurchaseOrderQuery(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    plant: str = Field(min_length=1)
    po: str = Field(min_length=1)
    limit: int = Field(default=50, ge=1, le=200)
```

`strict=True` 可能拒绝字符串形式数字，例如 JSON 字符串 `"50"`；若接口客户端实际传字符串，必须定义转换策略并通过目标版本验证。生产系统不可因输入校验通过就直接查询全量数据。权限必须根据可信身份在服务端判断，不能接受请求体中的 `is_admin` 字段作为授权证明。

## 10. 常见错误与排查

| 现象 | 常见原因 | 处理 |
|---|---|---|
| 有类型注解仍收到错误输入 | 注解不做通用运行时强制 | 在外部数据边界执行解析/验证 |
| 可选字段仍报缺失 | 把 `T | None` 误解为可省略 | 明确配置默认值与字段必需性 |
| 输入字符串被自动转成数字 | 使用宽松转换模式 | 决定接受或 strict，固定模型配置 |
| 未知字段没有报错 | extra 策略默认为允许或忽略 | 为接口契约明确配置 extra 行为 |
| 验证成功仍发生业务错误 | 字段类型正确但业务条件不成立 | 另行实现授权、跨字段和领域规则 |
| 验证异常日志泄漏输入 | 直接记录完整错误对象 | 只记录必要字段路径/类别并脱敏 |
| 更新请求无法区分未传与 null | 模型未保留字段是否显式提供信息 | 设计 PATCH 契约及字段集语义 |
| 输出包含内部字段 | 直接 dump 内部模型 | 单独定义响应模型并显式选择字段 |
| 静态检查和实际输入冲突 | 只相信注解，没检查外部数据 | 将静态分析与运行时校验组合 |

## 11. 实操练习

设计一个只读采购订单查询模型，包含工厂代码、订单编号和 1–100 条的结果上限；拒绝未知字段。说明：
1. 哪些字段必填，哪个字段有默认值。
2. Pydantic 的输入校验与用户授权分别在哪层执行。
3. 是否接受 `"20"` 作为 `int`，如何配置和验证该行为。
4. ValidationError 可对客户端返回哪些脱敏信息。
5. 响应对象如何避免暴露内部供应商价格字段。

## 12. 参考答案

可以用 `BaseModel` 定义 `plant: str`、`po: str`、`limit: int = Field(default=50, ge=1, le=100)`，并通过 `ConfigDict(extra="forbid")` 拒绝未声明字段。查询前由服务层根据经过认证的主体检查工厂和订单权限；请求体字段不能自证授权。

是否接受字符串数字是契约决定：若使用 strict 模式，应按 Pydantic 2.x 实际版本验证是否拒绝；若允许转换，则用明确配置和边界样例覆盖数字、数字字符串、空字符串、小数和超界值。对外只返回错误码、字段路径和通用说明，避免返回原始敏感值。另定义仅含获准字段的响应模型，再序列化响应，不直接输出数据库记录。

## 13. 验收标准

学习者能够：
1. 区分静态类型注解、静态检查和 Pydantic 运行时校验。
2. 解释 Pydantic 2.x 的必需/可空差异和默认值行为。
3. 为输入边界定义类型、范围和额外字段策略。
4. 说明宽松转换与 strict 模式的取舍并列出测试边界。
5. 将格式验证、身份授权、业务规则和响应过滤分层。
6. 避免泄露完整验证输入及内部模型字段。
7. 标注库版本，且不声称未执行的代码已经验证。

## 14. 面试问题

**问：类型注解能否阻止外部传入错误数据？**  
答：不能。它主要支持静态工具和代码理解；外部输入需运行时验证。Pydantic 可按模型解析结构，但仍不负责身份授权和领域规则。

**问：Pydantic 校验通过，数据是不是可信？**  
答：仅代表输入满足该模型的结构和配置规则，不证明来源真实、用户有权限、数据最新或业务含义正确。

**问：为什么区分缺失和 None？**  
答：在更新接口中，字段未提供可能表示保持原值，显式 None 可能表示清空。二者语义不同，应在契约中保留并验证。

## 15. 参考资料

- Python typing 官方文档：https://docs.python.org/3/library/typing.html
- Pydantic 2 官方模型文档：https://docs.pydantic.dev/latest/concepts/models/
- Pydantic 官方配置文档：https://docs.pydantic.dev/latest/concepts/config/

Python 官方说明类型提示通常不由运行时强制执行；Pydantic 官方文档说明模型可校验并解析数据。本文代码未安装/运行，Pydantic 主版本、strict 与 extra 配置须按实际锁定版本复核。
