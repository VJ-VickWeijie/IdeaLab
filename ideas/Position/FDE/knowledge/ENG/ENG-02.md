# ENG-02｜函数与模块

状态：Draft（独立审查、修订与复验已完成，待项目所有者验收）。适用 Python 3.11+ 常见语法；示例数据为虚构，代码未在本轮解释器中执行。

## 学习目标与前置知识

本文承接 ENG-01 的变量、容器、条件与循环，说明如何用函数封装可命名的操作、用参数与返回值定义边界、控制副作用，并把相关代码组织为模块。读完后应能将单文件脚本拆分为可复用组件，解释导入行为，避免常见的可变默认参数和循环导入问题。

不涉及异常设计、类型注解/Pydantic、测试框架、依赖管理、Web 框架和软件架构模式；后续文章分别处理。

## 1. 函数解决什么问题

函数（function）把一段可重复的行为命名，并以明确输入产生输出或执行明确副作用。它让调用者不必重复实现细节，也为后续测试和替换实现建立边界。函数不应仅为减少行数而拆得过碎；合理的函数通常有一个可说明的职责、可理解的输入和可观察的结果。

```python
def is_overdue(status, remaining, days_until_due):
    return (
        status == "open"
        and remaining > 0
        and days_until_due < 0
    )

needs_review = is_overdue("open", 5, -2)
print(needs_review)  # True
```

函数定义由 `def`、函数名、参数列表和缩进代码块组成。调用函数时，实参值绑定到形参名称；执行到 `return` 时结束当前函数并把结果交回调用者。执行完函数体但没有执行 `return`，返回值为 `None`。

区分“返回值”和“打印”：

```python
def calculate_total(items):
    total = sum(items)
    return total

result = calculate_total([2, 3])
print(result)  # 5
```

若函数内部只调用 `print(total)` 而不 return，调用者拿到的是 None，无法自然地把结果传给其他计算、API 响应或测试断言。通常将计算结果返回，由调用层决定是否显示或保存。

## 2. 参数与调用方式

### 位置参数与关键字参数

按位置传递时，实参按顺序对应形参；关键字参数按名称对应，可提升调用可读性。调用时位置参数应先于关键字参数。

```python
def calculate_shortage(required, available, safety_stock=0):
    gap = required + safety_stock - available
    return max(gap, 0)

gap = calculate_shortage(20, 14, safety_stock=2)
print(gap)  # 8
```

对于布尔参数、单位、日期范围或多个同类型数字，尽量用关键字调用，减少实参错位造成的隐蔽业务错误。参数名称本身也是接口契约的一部分，应能表达业务含义。

### 默认参数

带默认值的参数可让调用者省略常用配置。默认值在函数定义时求值一次，不会在每次调用时重新生成。不可变对象常用作默认值；需要“每次调用独立创建”的列表或字典时，使用 `None` 作为哨兵并在函数内创建。

不安全示例：

```python
def add_note(note, notes=[]):
    notes.append(note)
    return notes
```

默认列表在多次调用间共享，可能导致上一次调用的数据泄漏到下一次。安全写法：

```python
def add_note(note, notes=None):
    if notes is None:
        notes = []
    notes.append(note)
    return notes
```

如果调用者传入已有列表，函数仍会原地修改该列表。需要避免副作用时，复制后操作或返回一个新列表，并在函数契约中说明行为。

### 可变数量参数

`*args` 收集额外位置参数为元组；`**kwargs` 收集额外关键字参数为字典。它们适合包装器、通用接口或转发调用；普通业务函数不应滥用，否则签名不清楚、参数错误难以尽早发现。

```python
def log_fields(event, **fields):
    print(event, fields)

log_fields("order_reviewed", plant="0010", count=3)
```

Python 还支持仅位置参数、仅关键字参数等签名限制。初学阶段优先写简单明确的签名；当函数契约确实需要限制调用方式，再查阅官方函数参数文档。

## 3. 局部名称、全局状态与副作用

函数调用会创建局部作用域。函数内部赋值的名称默认是局部变量；它不会自动修改外层同名变量。读写模块级状态需要明确设计，通常更容易理解和测试的做法是将输入作为参数传入，并返回结果。

```python
tax_rate = 0.13

def total_with_tax(amount):
    return amount * (1 + tax_rate)
```

上例依赖外层全局值，调用者不容易看出税率来自何处。显式参数更清晰：

```python
def total_with_tax(amount, tax_rate):
    return amount * (1 + tax_rate)
```

副作用（side effect）是函数除返回值外对外部状态产生的影响，例如修改共享列表、写文件、发网络请求、更新 ERP、打印日志。副作用不是一概禁止，但应可识别、受控，并与纯计算分开。企业流程可先将“是否符合业务规则”写成无外部写入的计算，再由单独的授权层决定是否执行动作。

```python
def select_review_candidates(orders):
    return [
        order["po"]
        for order in orders
        if order["status"] == "open"
        and order["remaining"] > 0
        and order["days_until_due"] < 0
    ]
```

这段筛选函数没有修改输入，也不访问外部系统。真实系统还需在调用前验证结构、权限、业务口径和数据新鲜度；不能因为函数“纯”就认为输入可信。

## 4. 文档字符串与命名

函数名用动词或动作短语，变量名说明业务含义。Docstring 放在函数体第一条语句，简要说明职责、参数约定、返回语义和重要限制。注释应补充“为什么”或边界，不要重复代码已经表达的内容。

```python
def select_review_candidates(orders):
    """返回满足示例逾期规则的订单号，不修改输入记录。

    规则假定 days_until_due < 0 表示逾期；真实业务字段定义需核实。
    """
    return [
        order["po"]
        for order in orders
        if order["status"] == "open"
        and order["remaining"] > 0
        and order["days_until_due"] < 0
    ]
```

函数太长通常意味着混合了输入解析、业务规则、外部访问和展示。拆分时以有意义的阶段为边界，避免为了“每个函数只有几行”而引入大量跳转。

## 5. 模块与导入

模块（module）通常是一个 Python 文件。将函数放入 `order_rules.py` 后，另一个文件可以使用 `import order_rules`，再以 `order_rules.select_review_candidates(...)` 调用。保留模块前缀能明确函数来源，减少名称冲突。

```python
# order_rules.py
def is_overdue(status, remaining, days_until_due):
    return status == "open" and remaining > 0 and days_until_due < 0
```

```python
# app.py
import order_rules

result = order_rules.is_overdue("open", 5, -2)
print(result)
```

也可写 `from order_rules import is_overdue`，直接导入名称。不要在业务代码中使用 `from module import *`：读者无法看出名称来源，且可能意外覆盖现有名称。标准库、第三方包和本项目模块应按项目约定组织导入；本篇不规定格式化工具。

导入模块时，Python 会执行模块顶层语句（首次载入时），包括函数定义之外的初始化代码。因此模块顶层应避免启动服务、连接生产数据库、执行采购写入或下载大量数据。把可执行入口放在函数中，并通过主入口保护：

```python
def main():
    print("运行本地演示")

if __name__ == "__main__":
    main()
```

直接运行文件时，`__name__` 为 `"__main__"`；被其他文件导入时，它通常是模块名，因此主入口内的演示或命令行动作不会自动执行。此惯例使模块既可复用又可作为脚本运行。它不是安全边界，不能用来保护密钥或权限。

## 6. 文件、模块与包的边界

一个项目可以从单个脚本发展为多个模块，再发展为包（package）。拆分依据应是职责、依赖方向和协作需要，而非机械地“一类一个文件”。例如：

```text
procurement_demo/
    app.py             # 演示入口与流程编排
    order_rules.py     # 纯业务规则
    data_source.py     # 合成数据读取适配
```

该布局只是学习示意，不是生产级目录模板。模块之间尽量通过参数、返回值和明确接口通信，避免相互导入并共享大量全局变量。若 `A` 导入 `B`，而 `B` 又在初始化过程中导入 `A`，可能产生循环导入；通常需重新划分共同依赖或调整依赖方向，而不是依赖导入顺序碰运气。

包用于组织相关模块，正式项目还涉及 `__init__.py`、相对导入、包执行方式和安装配置。这些属于项目布局与依赖管理主题，本篇只要求能识别模块边界并避免把一切塞入单个脚本。

## 7. 企业场景综合案例

假设一个模拟采购助手需要把符合示例规则的订单交给人工复核。把纯规则放入模块，把流程入口留在 app：

```python
# order_rules.py
def select_review_candidates(orders):
    """按教学规则筛选订单号；假定负的 days_until_due 表示逾期。"""
    candidates = []

    for order in orders:
        if order["status"] != "open":
            continue
        if order["remaining"] <= 0:
            continue
        if order["days_until_due"] < 0:
            candidates.append(order["po"])

    return candidates
```

```python
# app.py
from order_rules import select_review_candidates

def main():
    sample_orders = [
        {"po": "PO-1", "status": "open", "remaining": 4, "days_until_due": -1},
        {"po": "PO-2", "status": "closed", "remaining": 2, "days_until_due": -3},
    ]
    candidates = select_review_candidates(sample_orders)
    print(candidates)

if __name__ == "__main__":
    main()
```

职责边界：规则函数只处理已经载入的记录，不访问 SAP、不校验用户身份、不发送邮件、不写回订单。真实交付要在数据入口检查字段类型、单位、状态和权限；在流程层处理身份、审计、超时和错误；任何写操作必须经过独立授权与人工批准。案例中的逾期字段定义只是合成约定。

## 8. 常见问题及排查

| 现象 | 常见原因 | 建议处理 |
|---|---|---|
| 函数调用后得到 `None` | 漏写 `return`，只打印结果 | 明确函数是计算/返回，还是执行副作用 |
| 后一次调用包含前一次数据 | 可变列表/字典作为默认值 | 改用 `None` 哨兵，在调用内新建 |
| 函数不能访问预期变量 | 误认为函数会自动修改外层名称 | 把依赖作为参数传入并返回新值 |
| 导入时自动启动任务 | 模块顶层存在执行语句 | 只在定义处声明，入口放到 `main()` 保护块 |
| `ImportError` 或找不到模块 | 运行目录、包路径或名称冲突错误 | 核对项目目录、启动方式、文件名是否与标准库冲突 |
| 循环导入导致属性不存在 | 模块互相依赖且初始化顺序不合预期 | 重新拆分共享契约或反转依赖 |
| 改函数实现影响多个调用点 | 函数签名或返回值契约不清 | 搜索所有调用，更新文档并覆盖边界案例 |
| 筛选函数改变了原数据 | 原地修改共享容器 | 明确副作用，或构造新结果并保持输入只读 |

## 9. 练习

将以下要求拆成模块和函数：读取一组模拟订单；筛选开放、数量大于零、交期已过的订单；生成供人工复核的订单号列表；通过命令行演示输出结果。

请写出：
1. 一个不访问外部系统的规则函数，接收订单列表并返回订单号列表。
2. 一个 `main()` 准备合成输入并调用该函数。
3. `if __name__ == "__main__":` 入口保护。
4. 一段函数文档，声明逾期字段约定及输入不会被修改。
5. 一个使用可变默认参数的错误版本，并说明连续调用会出现什么问题。

## 10. 参考答案

```python
# order_rules.py
def select_overdue_open_orders(orders):
    """返回符合示例规则的订单号，不修改输入。

    约定 days_until_due < 0 表示已过期；真实字段口径须由业务确认。
    """
    result = []
    for order in orders:
        if order["status"] == "open" and order["remaining"] > 0:
            if order["days_until_due"] < 0:
                result.append(order["po"])
    return result
```

```python
# app.py
from order_rules import select_overdue_open_orders

def main():
    sample = [
        {"po": "PO-1", "status": "open", "remaining": 2, "days_until_due": -1},
        {"po": "PO-2", "status": "open", "remaining": 0, "days_until_due": -3},
    ]
    print(select_overdue_open_orders(sample))

if __name__ == "__main__":
    main()
```

错误版本 `def collect(order, result=[]): result.append(order); return result` 会在同一进程连续调用时共享同一个默认列表。若需要可选累积列表，应写 `result=None`，在函数体内新建；若要避免修改调用者列表，则创建副本并返回新列表。

## 11. 验收标准

学习者能够：
1. 通过明确参数和返回值解释一个函数的契约。
2. 区分返回值、打印和外部副作用。
3. 识别默认可变参数共享状态问题并正确修复。
4. 使用模块导入组织一段业务规则，避免星号导入和循环依赖。
5. 说明导入会执行模块顶层语句，并正确使用主入口保护。
6. 在合成采购例子中拆分“纯计算规则”与外部数据/写入动作。
7. 明确示例代码未执行，不将其描述为运行验证。

## 12. 面试问题

**问：函数没有写 return 时会发生什么？**  
答：函数执行结束后返回 `None`。打印结果不等于返回结果；需要让调用方继续使用数据时，应返回它。

**问：为什么不建议用可变对象作为默认参数？**  
答：默认表达式在函数定义时求值一次，多个调用可能共用同一个列表或字典，带来跨调用状态污染。用 `None` 哨兵并在函数内创建新对象。

**问：为什么要写主入口保护？**  
答：同一文件可被直接运行也可被导入。将命令行演示放在入口保护中，可以避免导入时意外执行流程。它不能替代权限或安全控制。

## 13. 参考资料

- Python 官方教程：函数定义、参数、返回值与文档字符串：https://docs.python.org/3/tutorial/controlflow.html#defining-functions
- Python 官方教程：模块、导入、模块执行与 `__main__`：https://docs.python.org/3/tutorial/modules.html
- Python 标准库参考：import 系统与模块加载：https://docs.python.org/3/reference/import.html

资料用于核对语言行为和导入机制；本篇代码在本轮未运行，尚未在目标项目环境验证。后续需按项目使用的 Python 版本重新核对。
