# ENG-04｜异常与日志

状态：Draft（独立审查、修订与复验已完成，待项目所有者验收）。适用 Python 3.11+ 常见异常处理与标准库 logging；代码示例未在本轮解释器中执行。

## 学习目标与前置知识

前置：ENG-01 的控制流、ENG-02 的函数与模块、ENG-03 的容器。学习者应能区分语法错误和运行期异常，按边界捕获预期错误，保留未知故障，使用日志记录排查线索，并避免敏感信息进入日志。

本文不涉及自定义异常类、Web 框架异常响应、分布式追踪、日志采集平台配置、数据库事务回滚和重试库。

## 1. 错误、异常与故障边界

语法错误（SyntaxError）发生在代码无法解析时；程序尚未按预期执行。异常（exception）则在运行期间发生，例如访问缺失字典键得到 KeyError、把文本转整数失败得到 ValueError、除以零得到 ZeroDivisionError。未处理异常会终止当前执行路径并显示 traceback。

Traceback 从调用链展示异常发生位置。排查时先读最后一行的异常类型与信息，再沿调用栈找到应用代码中的首个相关位置。异常文本有助于定位，但不应直接原样返回给终端用户，因为可能包含路径、查询内容或内部实现细节。

异常不是所有“结果不理想”的通用表示。找不到业务记录可能是正常的空结果；权限不足、输入不合法、外部接口超时则需不同处理。优先使用明确返回状态表示预期分支，将异常留给真正无法按当前流程继续的错误。

## 2. try / except 精确捕获

把可能失败且需要由当前层处理的最小语句放入 try 块，捕获预期类型。不同异常采用不同处理：输入格式错误提示重新提交；文件或网络错误可能触发降级；未知异常应向上抛出，交给能作出决策的边界处理。

```python
raw = "12"
try:
    quantity = int(raw)
except ValueError:
    print("数量必须是整数文本")
else:
    print(f"已解析数量：{quantity}")
```

`else` 只在 try 块没有异常时执行，适合放置不应该被前面 except 意外捕获的后续逻辑。不要把整个程序包进一个 try 后只写 `except Exception: pass`；这会隐藏故障并造成看似成功的错误结果。

避免空 except 和过宽捕获：

```python
# 不推荐：既不知道发生了什么，也没有可靠恢复
try:
    process_record(record)
except Exception:
    pass
```

如果仅能在上层恢复，可以记录必要上下文后用 `raise` 保留原异常。使用 `raise err` 可能改变 traceback 的定位；在当前 except 内裸写 `raise` 用于重新抛出当前异常。

## 3. finally 与资源清理

`finally` 无论成功或异常通常都会执行，适合清理必须释放的资源。但文件、锁等资源优先使用 `with` 上下文管理器，它能在离开代码块时触发清理，减少遗漏。

```python
with open("orders.csv", encoding="utf-8") as file:
    first_line = file.readline()
```

即使读取时抛出异常，文件也会被关闭。外部 API 客户端、数据库连接也应按其库提供的上下文管理接口或关闭方式管理。不要在 finally 中写 return、break 或 continue 来覆盖原先的返回或异常；这会让控制流难以理解，甚至吞掉错误。

## 4. raise 与错误传播

使用 `raise` 表示当前代码无法满足继续执行的前提。比如经过校验发现配置缺失，调用方必须决定中止或使用降级。对于同一错误，避免在多个层级反复包装、重复记录同一 traceback。

```python
def require_positive_quantity(value):
    if value <= 0:
        raise ValueError("quantity must be greater than zero")
    return value
```

异常信息应描述哪个契约不满足，不应泄露密钥或整条敏感业务记录。捕获后重新抛出其他异常时可使用 `raise NewError(...) from exc` 保留原因链；是否向用户显示原因链由应用边界决定。

```python
try:
    quantity = int(raw_value)
except ValueError as exc:
    raise ValueError("quantity must be an integer") from exc
```

不要用异常替代普通循环控制或大量预期业务判断；但也不要在每一层捕获后伪造默认成功值。

## 5. 异常边界和流程恢复

一批记录可能包含可独立拒收的坏行，也可能包含必须整体失败的关键错误。应先定义原子性：单条数据错误是否允许继续下一条？部分结果是否可提交？如果流程会产生写操作，错误后的重复重试是否会创建重复业务单据？

```python
invalid_rows = []
valid_rows = []

for line_no, row in enumerate(rows, start=1):
    try:
        quantity = int(row["quantity"])
    except (KeyError, ValueError, TypeError):
        invalid_rows.append(line_no)
        continue

    valid_rows.append((row["po"], quantity))
```

这里明确把部分行失败作为可报告结果，适合教学数据转换；不能直接套用于业务写入。若某批次需要 all-or-nothing，应让上层整体终止，并由事务或补偿机制负责一致性。

重试只对暂时性故障有意义。重试前判断错误类型、最大次数、指数退避、总超时和操作幂等性。对非幂等写入，网络超时并不能证明服务器没执行；盲目重试可能重复下单或重复过账。自动重试不能修复坏数据、越权或业务规则错误。

## 6. logging 基础

标准库 `logging` 提供等级与可配置的 logger。典型级别从低到高为 DEBUG、INFO、WARNING、ERROR、CRITICAL。级别应反映事件严重度和是否需要操作响应，而不是开发者情绪。

```python
import logging

logger = logging.getLogger(__name__)

def parse_quantity(raw_value, record_id):
    try:
        return int(raw_value)
    except ValueError:
        logger.warning(
            "invalid quantity",
            extra={"record_id": record_id, "field": "quantity"},
        )
        raise
```

上例使用模块级 logger 名称；应用入口统一配置 handler、格式、级别和输出目的地。库代码通常只创建 logger，不擅自调用 `basicConfig` 改变整个进程的日志设置。结构化字段是否能被输出取决于 handler/formatter 配置；示例中的 `extra` 不是自动的 JSON 记录。

常用原则：
- DEBUG：诊断开发细节，生产默认可能关闭。
- INFO：正常阶段事件，如批次开始与结束。
- WARNING：当前操作可继续但需关注，如一行被拒绝。
- ERROR：一次操作失败，需要调查或上层恢复。
- CRITICAL：应用或关键功能无法继续。
同一个异常不要在每层重复记录。通常在能够决定响应、降级或中止的边界记录一次；若捕获后重新抛出，下层可以添加上下文而不重复输出多份 traceback。

## 7. 日志安全与可观测性

日志应支持回答“何时、哪个组件、哪个请求/批次、发生何种结果、如何关联上下文”。在企业环境中使用稳定的关联 ID、批次 ID或脱敏记录 ID；记录处理数量和耗时可辅助定位，但应明确字段口径。

不要记录：
- API key、密码、访问令牌、连接字符串。
- 未脱敏的个人信息、完整供应商报价或整条生产记录。
- 模型提示中的敏感原文或整段检索文档，除非有经过批准的目的、权限和保留策略。
- 用户可控的原始字符串直接拼接到日志格式，避免日志伪造或换行注入。

日志也属于数据资产：须有访问控制、保留期限、传输和存储保护。记录足以排查问题的最小上下文，不要为了“以后可能有用”长期保留全部内容。生产日志由客户制度和安全要求决定。

## 8. 制造业案例：订单读取异常

假设只读接口批量返回订单。单条记录数量字段格式错误可进入拒绝清单；接口整体超时则整个批次标为失败；未授权异常应拒绝并告警，不尝试改用管理员账号；写入接口超时则查询幂等键或操作状态后再决定是否重试。

```python
import logging

logger = logging.getLogger(__name__)

def parse_batch(rows, batch_id):
    parsed = []
    rejected = []

    for row_number, row in enumerate(rows, start=1):
        try:
            quantity = int(row["remaining"])
        except (KeyError, TypeError, ValueError):
            rejected.append(row_number)
            logger.warning(
                "row rejected",
                extra={"batch_id": batch_id, "row_number": row_number},
            )
            continue

        parsed.append({"po": row["po"], "remaining": quantity})

    logger.info(
        "batch parsed",
        extra={
            "batch_id": batch_id,
            "accepted_count": len(parsed),
            "rejected_count": len(rejected),
        },
    )
    return parsed, rejected
```

此函数只演示行级格式错误处理；未验证 `po` 字段、权限、单位、重复数据和范围限制。不要把日志中的行号当成可用于授权的用户身份，也不要记录全部 row 内容。

## 9. 常见问题与排查

| 现象 | 常见原因 | 建议 |
|---|---|---|
| 报错却任务仍显示成功 | 捕获异常后静默继续 | 明确标记失败、部分成功或拒绝；传播不可恢复错误 |
| 完整 traceback 重复多次 | 多层都 logger.exception 后继续抛出 | 选一个错误处理边界记录一次 |
| 输入错误被当成接口故障 | try 范围过大，误捕后统统降级 | 缩小 try 块，按异常类型区分 |
| 日志没有上下文 | 只输出“failed” | 添加脱敏的 request/batch ID、字段及阶段 |
| 线上日志泄密 | 输出整条订单或配置 | 数据最小化、脱敏、限制访问和保留期限 |
| 重试产生重复业务动作 | 未确认幂等性和服务端状态 | 设计幂等键、结果查询和人工恢复 |
| 文件/连接未关闭 | 手工清理遗漏异常路径 | 使用 with 或明确 finally 清理 |
| 第三方库日志太多/太少 | 没有统一设置 logger 等级和 handler | 在应用入口统一配置并测试输出格式 |

## 10. 练习

设计一个批处理函数读取合成订单列表：
1. 格式错误的单行记录进入拒绝列表并继续。
2. 不可恢复的来源连接错误必须让整批失败，不能返回空列表冒充成功。
3. 使用 logging 记录批次 ID、成功数和拒绝数，不记录订单明细。
4. 说明接口超时后何时可重试，什么情况下重试可能重复写入。
5. 写出对已捕获异常是继续处理、重新抛出还是转换状态的理由。

## 11. 参考答案要点

可按记录循环，用窄范围 try 捕获 KeyError、TypeError、ValueError；将行号或脱敏记录标识写入拒绝清单。来源连接异常由调用边界捕获并将批次标为失败、记录一次必要上下文后传播或映射为明确错误响应。批次结束时记录 accepted/rejected 计数。

重试前必须知道该操作是只读查询还是有副作用写入。只读请求在确认错误属于暂时性且有超时上限时，通常可在退避后有限重试；写请求需幂等键或服务端状态查询。超时表示未得到响应，不等于服务端未执行。错误的解决方式不能通过无限重试或换用高权限身份。

## 12. 验收标准

学习者能够：
1. 根据 traceback 定位异常类型和相关调用位置。
2. 使用窄范围 try/except/else/finally，区分预期失败与未知故障。
3. 说明空 except、捕获后静默返回及重复记录异常的风险。
4. 使用 logging 等级和脱敏上下文描述流程事件。
5. 解释重试、幂等、超时和业务副作用之间的关系。
6. 设计逐行容错与整批失败的边界，并说明一致性责任归属。
7. 明确示例代码未运行，日志输出配置也未验证。

## 13. 面试问题

**问：为什么不统一捕获 Exception？**  
答：它容易掩盖程序缺陷和意料外错误。只在能恢复或映射响应的边界捕获预期类型；需要上层处理时记录必要上下文后重新抛出。

**问：API 请求超时后能不能直接重试？**  
答：先判断请求是否只读、错误是否暂时、是否有最大重试与总超时；有副作用的写请求必须依赖幂等键、状态查询或人工恢复，不能把超时视为“没执行”。

**问：日志和异常有什么区别？**  
答：异常改变控制流并传递失败；日志提供诊断与审计线索。打印一条错误日志不能替代失败状态、恢复策略或异常传播。

## 14. 参考资料

- Python 官方教程：错误与异常：https://docs.python.org/3/tutorial/errors.html
- Python 官方 Logging HOWTO：https://docs.python.org/3/howto/logging.html
- Python 标准库 logging 参考：https://docs.python.org/3/library/logging.html

上述官方资料用于核对异常语义与 logging 接口。本文代码未在本轮解释器或项目环境运行；生产日志格式、安全策略、重试与事务行为需结合部署平台和业务系统具体验证。
