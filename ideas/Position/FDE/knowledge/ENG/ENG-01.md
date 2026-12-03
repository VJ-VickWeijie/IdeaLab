# ENG-01｜Python 类型与控制流

状态：Draft（独立审查、修订与复验已完成，待项目所有者验收）。适用 Python 3.11+ 的常见语法；本文代码为教学示例，未在本轮解释器中执行。案例数据为虚构。

## 学习目标与前置知识

读完后应能解释 Python 变量与对象的关系、常见内置类型、可变与不可变对象、真假值判断、条件分支和迭代；能够写出安全处理企业记录的基本程序，并识别隐式类型转换、浮点精度、空值和无限循环等问题。

前置知识仅需会使用终端或编辑器保存文本文件。本文不讲函数、模块、异常处理、类型注解、Pydantic、数据库或 API；这些主题分别由后续文章处理。

## 1. 变量名指向对象

Python 变量是名称绑定（name binding），不是预先声明类型的内存盒。执行 `quantity = 3` 后，名称 `quantity` 指向一个整数对象。随后可以重新绑定到其他类型的对象，例如 `quantity = "3"`；解释器不会因第一次赋值而永久锁定类型。工程代码仍应让同一变量保持清楚、稳定的语义，避免这种随意改型。

```python
quantity = 3
quantity = quantity + 2
print(quantity)  # 5

quantity = "5"
print(quantity)  # 字符串 5，不是整数
```

赋值符号 `=` 表示绑定或重新绑定；相等比较使用 `==`。理解这一点有助于避免把“同一个变量”误认为“同一个对象”。

## 2. 常用内置类型

| 类型 | 示例 | 常见用途 | 需要注意 |
|---|---|---|---|
| `int` | `42`、`-3` | 数量、索引、计数 | 整数运算可精确表示任意大小的整数，受可用内存限制 |
| `float` | `3.14`、`1e-6` | 近似连续数值 | 二进制浮点通常不能精确表示十进制小数 |
| `bool` | `True`、`False` | 条件结果 | 是逻辑类型；不要把它和业务状态字符串混用 |
| `str` | `"PO-1001"` | 文本、标识符 | 不可变；数字样式的字符串仍是文本 |
| `NoneType` | `None` | 缺失或无结果 | `None` 与 0、空字符串、`False` 都不同 |
| `list` | `[1, 2, 3]` | 有序、可修改的序列 | 可变；支持重复元素 |
| `tuple` | `("1000", "A")` | 固定结构的有序组合 | 元组本身不可变，但其中可嵌套可变对象 |
| `dict` | `{"plant": "1000"}` | 键值映射 | 键唯一；按键访问，不应假设所有外部 JSON 字段都存在 |
| `set` | `{"A", "B"}` | 唯一元素及集合运算 | 不保留面向业务的稳定顺序 |

使用 `type(value)` 可以查看具体类型；`isinstance(value, int)` 可判断类型兼容关系。注意 `bool` 是 `int` 的子类，所以 `isinstance(True, int)` 为真；若数量字段不接受布尔值，应在类型校验中显式排除 `bool`，并按字段契约验证输入。业务输入验证不应只靠打印类型，还要检查值是否符合字段语义，例如工厂代码虽由数字组成，也常应作为字符串处理，以保留前导零。

```python
plant = "0010"
quantity = 12
print(type(plant).__name__)     # str
print(isinstance(quantity, int))  # True
```

### 类型转换是显式操作

`int("12")`、`str(12)` 和 `float("2.5")` 会创建或得到相应类型的值。转换可能失败，也可能改变含义：`int(3.9)` 得到 3，是向零截断，不是四舍五入。不要把未经校验的用户输入直接当作数字。

```python
raw_quantity = "12"
quantity = int(raw_quantity)
assert quantity == 12

# int("12.5") 会引发 ValueError；应先定义业务允许的格式和处理方式。
```

当金额需要精确的十进制规则时，不宜直接用 `float` 累加。可使用标准库 `decimal.Decimal` 并明确精度与舍入规则。本文的流程计数示例使用整数，不涉及金额计算。

## 3. 可变性、别名与复制

整数、浮点数、布尔值、字符串和元组通常不可变；列表、字典和集合可变。把一个列表赋给另一个名称时，通常只是创建第二个指向同一列表的引用，并没有复制数据。

```python
orders = ["PO-1", "PO-2"]
selected = orders
selected.append("PO-3")
print(orders)  # ["PO-1", "PO-2", "PO-3"]
```

若要独立修改浅层列表，可用 `orders.copy()` 或 `list(orders)`。浅拷贝只复制外层容器；如果元素本身是字典或列表，内层对象仍可能共享。需要深层隔离时，应先明确对象结构，再考虑 `copy.deepcopy`、序列化往返或更合适的数据模型，而不是默认深拷贝。

```python
original = [{"po": "PO-1", "status": "open"}]
shallow = original.copy()
shallow[0]["status"] = "closed"
print(original[0]["status"])  # closed：内层字典仍共享
```

这在批量处理 ERP 记录时很关键：若为了筛选而修改共享字典，后续步骤可能读到被意外改变的数据。偏向创建新结果，或明确由哪个环节负责修改。

## 4. 比较、真假值与缺失值

比较运算符包括 `==`、`!=`、`<`、`<=`、`>`、`>=`。相等比较判断值是否相等；`is` 判断是否为同一对象。判断空值应写 `value is None`，不应写 `value == None`，更不能写 `if not value` 来替代空值检查。

许多内置值有真假值规则：`False`、`None`、数值零、空字符串和空容器会被视为假；非空字符串（包括 `"False"`）、非空容器和非零数值通常为真。真假值用于简洁控制流，但要区分“未提供”“数量为零”和“空列表”这些业务含义。

```python
requested_quantity = 0

if requested_quantity is None:
    print("数量未提供")
elif requested_quantity == 0:
    print("数量为零")
else:
    print("数量已提供")
```

`and` 与 `or` 会短路求值，并返回其中一个操作数，而不一定返回布尔值。把这点用于默认值时要小心：`value or default` 会把 0、`False`、空字符串等也替换掉。如果只有缺失时才用默认值，应显式判断 `is None`。

## 5. 条件分支

`if / elif / else` 根据条件选择一条路径；缩进表示代码块。每条分支的条件应表达业务规则，并让边界清楚可读。遇到多个独立条件，避免堆叠复杂的单行三元表达式。

```python
status = "open"
remaining_quantity = 4

if status != "open":
    action = "忽略非开放订单"
elif remaining_quantity <= 0:
    action = "无需催交"
else:
    action = "进入逾期检查"
```

上述示例尚未判断交期是否逾期。真实流程应先定义状态、数量、交期、时区和取消/退货等规则。不要从“有欠交数量”直接推断“已逾期”，也不要让生成式模型代替确定性的日期和数量判断。

### 字符串比较与规范化

字符串比较区分大小写，也不自动去除空白。对代码、状态字段或用户输入，是否需要去空格、统一大小写，应由接口契约决定；不要在数据库键或可能区分大小写的标识符上随意规范化。

```python
raw_status = " open "
status = raw_status.strip().lower()
if status == "open":
    print("可继续处理")
```

这里假设状态值不区分大小写且允许外围空白。若业务系统有严格代码表，应保留原值并拒绝不在允许清单中的值，而不是擅自修正。

## 6. 迭代与循环控制

`for` 循环逐项遍历可迭代对象，适合处理已有记录；它不只是“按整数计数”。`range(start, stop, step)` 生成整数序列，停止边界 `stop` 不包含在内。步长不能为零。若不需要索引，直接遍历元素更清楚；需要序号时可用 `enumerate`。

```python
order_ids = ["PO-1001", "PO-1002", "PO-1003"]

for order_id in order_ids:
    print(order_id)

for position, order_id in enumerate(order_ids, start=1):
    print(position, order_id)
```

`while` 在条件为真时重复执行，适用于循环次数事先不确定但有明确退出条件的场景。每次循环都必须能推进到终止状态；网络重试、轮询任务还需设置超时或最大次数，不能依赖人工中断。

```python
attempt = 0
max_attempts = 3

while attempt < max_attempts:
    attempt += 1
    print(f"模拟第 {attempt} 次尝试")
```

此代码只演示边界控制，不执行网络请求。生产重试还须判定哪些错误可重试、退避间隔、幂等性和总时限。

- `break` 立即结束最近一层循环。
- `continue` 跳过本轮余下语句，进入下一轮。
- 循环的 `else` 在循环正常耗尽、且没有执行 `break` 时运行；它属于循环，不属于内部的 `if`。
- `return` 会退出函数；异常也会中断正常循环。本文暂不展开函数和异常。

```python
target = "PO-1002"
found = False

for order_id in order_ids:
    if order_id == target:
        found = True
        break
else:
    print("完整遍历后仍未找到")

print(found)
```

遇到 `break` 时循环 `else` 不运行；如果循环正常遍历完且没找到，则会运行。这种结构适合“遍历查找”场景。若团队不熟悉此写法，使用显式标志变量也可以，但要保持语义清楚。

## 7. 综合案例：筛选可供人工复核的订单

下面用内存中的合成数据展示条件和循环。此逻辑仅按示例字段筛选；它不等同于 SAP 的真实欠交或逾期计算，也未考虑单位转换、退货、交货容差、计划行、时区、删除标记、权限及系统定制。实际口径必须由业务负责人确认，并通过受控接口获取授权数据。

```python
orders = [
    {"po": "PO-1001", "status": "open", "due_days": -2, "remaining": 5},
    {"po": "PO-1002", "status": "open", "due_days": 3, "remaining": 2},
    {"po": "PO-1003", "status": "closed", "due_days": -5, "remaining": 0},
    {"po": "PO-1004", "status": "open", "due_days": -1, "remaining": 0},
]

review_queue = []

for order in orders:
    if order["status"] != "open":
        continue

    if order["remaining"] <= 0:
        continue

    if order["due_days"] < 0:
        review_queue.append(order["po"])

print(review_queue)  # ['PO-1001']
```

阅读顺序：先排除关闭订单，再排除无未交数量订单，最后只保留 `due_days < 0` 的订单。规则采用“负数代表已过期”的虚构约定。清晰的早期 `continue` 能减少嵌套，但若条件数量不断增加，应把规则拆成命名函数或明确的验证层（后续文章介绍）。

### 输入形状检查

如果数据来自 JSON/API，字段可能缺失、类型错误或为 `None`。在进入业务规则前必须校验数据形状；否则 `order["remaining"]` 可能引发 `KeyError`，或与文本比较导致 `TypeError`。本入门篇不完整实现异常处理与 schema 验证；实际接口应使用后续的异常处理、类型注解与 Pydantic 章节设计可靠边界。

```python
required_fields = {"po", "status", "due_days", "remaining"}

for index, order in enumerate(orders):
    missing = required_fields - order.keys()
    if missing:
        print(f"第 {index} 条记录缺字段：{sorted(missing)}")
        continue

    if not isinstance(order["po"], str):
        print(f"第 {index} 条记录 po 类型错误")
        continue
```

此检查只是教学演示，不涵盖字段取值范围、授权、重复键或异常恢复。不要把“字段存在”当作“数据可信”。

## 8. 常见错误与排查

| 现象 | 常见原因 | 处理 |
|---|---|---|
| `"10" + 2` 报错 | 字符串与整数不能直接相加 | 先按字段契约验证并显式转换 |
| `int("10.5")` 报错 | 字符串不符合整数文本格式 | 先定义允许格式；小数业务用明确的 Decimal 规则 |
| 条件把 0 当成缺失 | 使用了 `if not value` | 区分 `None`、0、空字符串和空集合 |
| 改了一个列表，另一个位置也变化 | 两个名称指向同一个可变对象 | 明确共享所有权，必要时浅/深拷贝 |
| 循环永不结束 | `while` 条件没有被推进，或边界永远成立 | 检查状态更新，添加最大迭代/超时边界 |
| 筛选结果少了合法记录 | 顺序、状态、时区或边界口径理解错误 | 用边界样例逐项验证，先让业务负责人签认定义 |
| 金额累加出现微小误差 | 直接使用二进制 `float` 表示十进制金额 | 使用 Decimal 与明确的精度/舍入规则 |
| 订单代码前导零消失 | 将标识符误转为整数 | 标识符保留字符串类型 |

## 9. 实操练习

给定以下数据，写一个循环，找出需要人工复核的开放订单：状态为 `open`、未交数量大于零、逾期天数小于零。要求：忽略关闭订单和无未交数量订单；输出订单号；同时统计被跳过的记录数。再补充三条边界样例：逾期天数为0、数量为0、状态为空字符串。

## 10. 参考答案

```python
orders = [
    {"po": "PO-A", "status": "open", "overdue_days": -1, "remaining": 3},
    {"po": "PO-B", "status": "closed", "overdue_days": -4, "remaining": 2},
    {"po": "PO-C", "status": "open", "overdue_days": 0, "remaining": 5},
    {"po": "PO-D", "status": "open", "overdue_days": -2, "remaining": 0},
    {"po": "PO-E", "status": "", "overdue_days": -3, "remaining": 2},
]

review = []
skipped = 0

for order in orders:
    if order["status"] != "open":
        skipped += 1
        continue
    if order["remaining"] <= 0:
        skipped += 1
        continue
    if order["overdue_days"] < 0:
        review.append(order["po"])
    else:
        skipped += 1

print(review)   # ['PO-A']
print(skipped) # 4
```

这里沿用练习约定：`overdue_days < 0` 表示已经逾期，0 表示到期日当天，正数表示尚未到期。真实系统可能采用完全不同的字段定义，必须由数据契约与业务负责人确认，并为三类边界分别准备测试案例。

## 11. 验收标准

学习者能够：
1. 说明名称绑定与对象、类型转换和可变对象共享的关系。
2. 正确区分 `None`、零、空字符串、空列表及其真假值。
3. 解释 `for`、`range`、`while`、`break`、`continue` 和循环 `else` 的行为。
4. 用清楚的分支筛选合成业务记录，并指出哪些字段规则仍需业务确认。
5. 为输入缺失、边界值、单位/日期口径和无效数据提出验证方案。
6. 明确演示代码未执行，不将其称为生产验证结果。

## 12. 面试问题

**问：Python 是动态类型，是否代表不需要类型管理？**

答：不代表。运行时允许名称重新绑定不同类型，但工程系统仍应在边界校验输入、使用稳定的数据契约和类型注解，并用测试覆盖边界。动态特性提升表达灵活度，也使隐式类型错误需要更早发现。

**问：为什么金额不直接用 float？**

答：二进制浮点无法精确表示许多十进制小数，可能产生累计误差。金额通常用 Decimal 或整数最小货币单位，并按业务规则定义精度和舍入；选择取决于接口与会计口径。

**问：`if not quantity` 有什么风险？**

答：它会同时把 None、0、False、空字符串和空容器视为假。若零是合法业务值，必须显式判断 `quantity is None` 或 `quantity == 0`。

## 13. 参考资料

- Python 官方教程：数据类型与序列入门：https://docs.python.org/3/tutorial/introduction.html
- Python 官方教程：控制流工具（条件、循环、range、break/continue、循环 else）：https://docs.python.org/3/tutorial/controlflow.html
- Python 标准库 Decimal 文档：https://docs.python.org/3/library/decimal.html

上述官方文档用于核对语法和标准库行为；本篇未复制官方示例作为实测，也未在目标项目环境运行代码。后续需按项目采用的 Python 版本再次核对。
