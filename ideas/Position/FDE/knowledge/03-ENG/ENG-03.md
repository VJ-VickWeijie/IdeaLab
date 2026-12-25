# ENG-03｜集合与数据转换

状态：Draft（独立审查、修订与复验已完成，待项目所有者验收）。适用 Python 3.11+ 常用内置容器；示例数据为虚构，代码未在本轮解释器中执行。

## 学习目标与前置知识

前置知识：ENG-01 的基本类型、可变性与循环，以及 ENG-02 的函数与模块。学习后应能为企业数据选择合适的 list、tuple、dict、set；安全地读取、筛选、聚合和转换记录；解释浅拷贝、缺失字段、重复记录和排序边界；用推导式表达简单转换。

本文不覆盖 JSON/API 序列化协议、Pydantic 校验、数据库查询、NumPy/Pandas、生成器和大型数据流处理，这些内容由后续主题处理。

## 1. 先按访问方式选容器

容器选择决定数据如何表示和访问，不只是语法偏好。

| 容器 | 核心性质 | 常见用途 | 业务数据注意事项 |
|---|---|---|---|
| `list` | 有序、可变、允许重复 | 按输入顺序处理记录、生成结果 | 适合保留源记录顺序；线性查找成本随规模增长 |
| `tuple` | 有序、不可变 | 固定位置的简单组合、函数多值返回 | 元素仍可能引用可变对象；字段语义不如命名结构清晰 |
| `dict` | 键到值的映射 | 表示一条记录、按标识快速查找 | 键必须唯一；缺失键要有明确处理策略 |
| `set` | 唯一元素、无序 | 去重、成员检查、集合差异 | 不保留顺序；不能作为排序结果或审计顺序 |

选择前问：是否需要保留顺序？是否允许重复？是否需要按键访问？数据是否会修改？需要多快的成员检查？由容器特性决定的答案会影响正确性和性能。不要为了“看起来方便”把业务记录从列表转成集合，因为这会去重并丢失顺序。

## 2. 列表：顺序记录、筛选和变换

列表可用下标访问，索引从0开始；切片 `items[start:stop]` 的 stop 不包含在结果中。负索引从尾部计数。越界单项索引会报错；切片的边界则会被截取，不等同于业务分页接口。

```python
order_ids = ["PO-1", "PO-2", "PO-3"]
print(order_ids[0])     # PO-1
print(order_ids[-1])    # PO-3
print(order_ids[0:2])   # PO-1、PO-2
```

`append` 在末尾增加一个元素；`extend` 把另一个可迭代对象的元素逐个追加；`insert` 在位置插入。`sort()` 原地修改列表，返回值是 None；`sorted(items)` 则产生新列表。不要写 `items = items.sort()`，否则变量会变成 None。

```python
values = [3, 1, 2]
sorted_values = sorted(values)
values.sort()
print(sorted_values)  # [1, 2, 3]
print(values)         # [1, 2, 3]，原列表也已修改
```

### 推导式

列表推导式把简单的映射与筛选写在一行逻辑中：

```python
orders = [
    {"po": "PO-1", "plant": "0010", "remaining": 4},
    {"po": "PO-2", "plant": "0020", "remaining": 0},
]
open_ids = [order["po"] for order in orders if order["remaining"] > 0]
```

若表达式包含多层条件、多个嵌套循环或重要的业务分支，用普通 `for` 循环更清晰。推导式用于构造新容器，不应承担发邮件、写数据库、打印审计日志等副作用。

## 3. 字典：字段与查找

字典适合表达字段名称到字段值的映射。可用 `record["po"]` 读取必需字段；字段缺失时会抛出 KeyError。若缺失可接受，可用 `record.get("note")`，但不要把缺失与明确的 None 或空值混为一谈。对必须字段，静默默认值可能掩盖数据源错误。

```python
record = {"po": "PO-1", "remaining": 4}
po = record["po"]
note = record.get("note")  # None：字段不存在时返回 None
```

`dict.get(key, default)` 只在键缺失时返回默认值；如果键存在但值为 None，结果仍是 None。需要区分三态（缺失、显式空值、有效值）时，先用 `if key not in record` 判断键是否存在。

字典迭代默认遍历键。用 `items()` 同时取得键和值；用 `values()` 取得值。现代 Python 字典保持插入顺序，但这不表示从外部数据库、JSON 或集合读入的记录天然有业务排序。需要确定顺序时显式排序。

```python
for field, value in record.items():
    print(field, value)
```

若想按订单号查记录，可构造索引字典：

```python
orders_by_id = {order["po"]: order for order in orders}
selected = orders_by_id.get("PO-1")
```

同一个 `po` 重复出现时，字典推导会让后面的值覆盖前面的值。若重复代表数据质量问题，应先检查重复并报告，而不是静默覆盖。

## 4. 元组与解包

元组是有序、不可变的序列，适合简单的固定组合：

```python
plant, storage_location = ("0010", "0001")
```

解包要求元素数量匹配；数量不符会引发错误。逗号才是形成元组的关键：`(value,)` 是单元素元组，`(value)` 只是括号中的 value。多值函数返回常用元组，但若字段较多或需长期维护，应考虑具名数据结构（例如后续类型注解/Pydantic 文章）。

```python
def split_key():
    return "0010", "0001"

plant, storage_location = split_key()
```

不可变只指元组元素绑定不能重新赋值；元组里放入列表时，列表仍可修改。不要把 tuple 误当成深度冻结的对象。

## 5. 集合：去重与成员判断

集合（set）不保存重复项，也不承诺面向用户的顺序。常用成员运算 `in` 以及交、并、差，用于识别重复标识或比较两个集合：

```python
requested = {"PO-1", "PO-2", "PO-3"}
available = {"PO-2", "PO-3", "PO-4"}

print(requested & available)  # 同时存在的ID
print(requested - available)  # 请求中缺失的ID
```

`set([])` 可建立空集合；`{}` 建立的是空字典。对列表调用 `set(values)` 可以去重，但输出顺序不可作为原始先后顺序。若既要去重又保留首次出现顺序，可使用显式逻辑或在确认 Python 版本与输入类型后用保序策略；不要靠集合迭代次序。

集合元素必须可哈希，通常是不可变类型。列表和字典不能直接作为集合元素或字典键。若要按记录去重，先定义稳定唯一键（例如订单号加行号），并处理“重复键但内容不同”的冲突规则。

## 6. 复制与转换

将容器传给另一个名称并不会复制。列表构造器和 `.copy()` 进行浅拷贝；外层容器独立，嵌套字典或列表仍可能共享。

```python
source = [{"po": "PO-1", "tags": ["urgent"]}]
copied = source.copy()
copied[0]["tags"].append("review")
print(source[0]["tags"])  # ["urgent", "review"]
```

常见转换：
- `list(iterable)`：建立列表。
- `tuple(iterable)`：建立元组。
- `set(iterable)`：去重并舍弃顺序语义。
- `dict(pairs)`：从键值对构建字典，重复键后值覆盖前值。
- `sorted(iterable)`：产生排序后的新列表。

转换之前先说明数据契约：哪些字段保留、哪些会丢弃、重复怎么处理、排序按什么键、缺失字段如何表示。机械转换可能造成数据含义丢失。

## 7. 制造业案例：合并两批订单并生成索引

目标：合并从两个只读来源取得的合成订单记录，找出重复订单号，生成便于查找的索引，并按工厂分组。此例不包含数据库访问、权限过滤和写操作。

```python
batch_a = [
    {"po": "PO-1", "plant": "0010", "remaining": 4},
    {"po": "PO-2", "plant": "0010", "remaining": 2},
]
batch_b = [
    {"po": "PO-2", "plant": "0020", "remaining": 2},
    {"po": "PO-3", "plant": "0020", "remaining": 0},
]

all_orders = batch_a + batch_b

seen = set()
duplicates = set()
for order in all_orders:
    po = order["po"]
    if po in seen:
        duplicates.add(po)
    seen.add(po)

orders_by_id = {}
for order in all_orders:
    po = order["po"]
    if po in orders_by_id:
        continue  # 教学示意：实际应报告冲突，不能静默覆盖
    orders_by_id[po] = order

by_plant = {}
for order in all_orders:
    by_plant.setdefault(order["plant"], []).append(order["po"])

print(sorted(duplicates))          # ['PO-2']
print(sorted(orders_by_id))        # ['PO-1', 'PO-2', 'PO-3']
print({k: sorted(v) for k, v in by_plant.items()})
```

两个来源中同一订单号出现不同工厂，是值得调查的冲突，不应仅因主键相同就随便保留一条。例子用 `continue` 演示索引保留先到记录，但生产实现应定义权威来源、更新时间比较、冲突队列与责任人。按工厂聚合时用列表保留记录；要稳定输出则在展示阶段排序。

## 8. 常见问题与排查

| 现象 | 原因 | 建议 |
|---|---|---|
| `list.sort()` 后得到 None | sort 原地修改且不返回新列表 | 直接调用 sort，或用 sorted 取得新列表 |
| 字典键不存在时报错 | 使用方假设字段始终存在 | 明确必需/可选字段并验证输入 |
| 同一订单记录被覆盖 | 字典写入重复键 | 先检测重复并落实冲突规则 |
| 去重后顺序变化 | 使用 set 后仍期待输入顺序 | 保留列表并用 seen set 辅助判重 |
| 列表副本修改影响源记录 | 只做了浅拷贝，内层对象共享 | 明确嵌套结构所有权，避免隐式原地修改 |
| 字典输出顺序不符合业务预期 | 把插入顺序当作交期/优先级顺序 | 按明确业务键排序，处理空值和并列项 |
| `items[0]` 越界 | 空列表或索引误差 | 先定义空结果行为，再访问元素 |
| 集合无法添加记录 | 元素不可哈希，如 dict/list | 选择稳定字段作为键，而非整个可变记录 |

## 9. 实操练习

给出两批合成的库存明细，每项包含物料号、工厂、库存数量。请：
1. 合并两批记录为列表。
2. 找出重复的“物料号+工厂”组合。
3. 将记录按组合键索引到字典，但不允许静默覆盖冲突记录。
4. 按工厂汇总库存数量。
5. 明确说明哪些数据冲突需要业务确认，以及为什么不能依赖 set 的输出顺序。

## 10. 参考答案

```python
batch_a = [
    {"material": "MAT-1", "plant": "0010", "stock": 5},
    {"material": "MAT-2", "plant": "0010", "stock": 2},
]
batch_b = [
    {"material": "MAT-1", "plant": "0010", "stock": 7},
    {"material": "MAT-3", "plant": "0020", "stock": 4},
]
rows = batch_a + batch_b  # 明确展示两批输入的合并步骤

seen = set()
duplicates = set()
index = {}
totals = {}

for row in rows:
    key = (row["material"], row["plant"])
    plant = row["plant"]
    if key in seen:
        duplicates.add(key)
        totals[plant] = None  # 该工厂总量受冲突影响，先标为未决
        continue

    seen.add(key)
    index[key] = row

    if plant not in totals:
        totals[plant] = row["stock"]
    elif totals[plant] is not None:
        totals[plant] += row["stock"]

print(sorted(duplicates))  # [('MAT-1', '0010')]
print(totals)              # {'0010': None, '0020': 4}
```

此答案发现重复组合后保留第一条记录，没有把第二条库存计入汇总。真实系统必须先确定两条是重复快照、分仓明细、不同批次，还是实际冲突。只有在“重复意味着同一物理记录”的定义得到确认后，才能选择覆盖、拒绝、合并或按时间戳取最新值。参考答案演示了检测，不替业务决定口径。

## 11. 验收标准

学习者能够：
1. 按顺序、唯一性、键访问及可变性选择容器并解释理由。
2. 写出清晰的筛选、映射、聚合和索引转换。
3. 区分浅拷贝与嵌套对象共享。
4. 识别 set 去重和 dict 重复键覆盖可能造成的信息损失。
5. 对重复业务键定义检测与升级行为，而不是擅自覆盖。
6. 为排序字段、空值、并列顺序和冲突数据制定明确契约。
7. 说明示例未运行，不把教学代码称为生产验证。

## 12. 面试问题

**问：什么时候用列表，什么时候用集合？**  
答：要保留顺序或重复时用列表；只关心唯一性或成员检查时考虑集合。集合不能替代需要稳定顺序的业务记录列表。

**问：字典中重复键会怎样？**  
答：后续赋值会更新同一键的值，之前值可能被覆盖。对业务数据应先检测并定义冲突处理策略。

**问：`copy()` 是否会复制嵌套字典？**  
答：不会，它是浅拷贝，只复制外层容器。嵌套对象仍共享，需要明确是否需要深拷贝或改成不可变数据流。

## 13. 参考资料

- Python 官方教程：数据结构、列表、推导式、集合和字典：https://docs.python.org/3/tutorial/datastructures.html
- Python 官方语言参考：容器推导式：https://docs.python.org/3/reference/expressions.html#displays-for-lists-sets-and-dictionaries
- Python 官方数据模型：字典顺序与哈希行为：https://docs.python.org/3/reference/datamodel.html

资料用于核对内置容器和语法行为。代码未在本轮解释器或项目环境运行；真实 SAP 业务字段和冲突语义需按具体接口与客户流程确认。
