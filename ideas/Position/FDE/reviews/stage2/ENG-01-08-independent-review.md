# ENG-01～08｜第四组集中独立审查记录

- 审查日期：2026-12-03（Asia/Shanghai）
- 审查组：Knowledge-Index 顺序19–26，ENG-01～ENG-08。
- 审查基线：原文 blob SHA 见逐篇表。学习者/编辑角色直接读取提交 `c56621080b215663de79f66f88564077a52c92fc`；AI/软件/安全角色读取 `0079e49464a7d01a2206d185cc84cf778997cdfb`；资深 FDE/交付角色直接读取该工作分支各篇原文，逐篇提交 SHA 见下表。八篇审查时 blob SHA 完全相同。
- 审查方法：三名独立 Codex 子代理分别直读原文，未先查看其他审查者意见；只读，不改仓库、索引或报告。主代理仅负责汇总、分级和修订，不计入独立审查。代码示例未执行。
- 动态/权威来源核验：Python 官方文档确认 bool 是 int 子类；Microsoft Learn 说明当前目录脚本调用需使用 `.` 相对前缀；IETF RFC 9110 要求生成 401 响应须提供 WWW-Authenticate 挑战；pip 官方文档明确 `pip freeze` 报告已安装内容而不计算 lockfile/依赖求解结果；Requests 官方安全通告记录 CVE-2026-25645（受影响版本 <2.33.0，仅直接调用 `extract_zipped_paths()` 的应用受影响，修复版本 2.33.0）；PyPI 在审查日列出的 Requests 最新发布版为 2.34.2；FastAPI 官方错误处理文档说明自定义验证错误处理器可以回传 body（适用于开发调试，不应未经审查用于生产）。
- 来源：[Python bool](https://docs.python.org/3.12/library/stdtypes.html#boolean-type-bool)、[PowerShell command precedence](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_command_precedence)、[pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/)、[Requests security advisory](https://github.com/psf/requests/security/advisories/GHSA-gc5v-m9x4-r6x2)、[Requests on PyPI](https://pypi.org/project/requests/)、[RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.2)、[FastAPI error handling](https://fastapi.tiangolo.com/tutorial/handling-errors/).

## 逐篇首轮审查结果

### ENG-01｜Python 类型与控制流

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-01.md`
- 原文 blob SHA：`b7818b353c0dbe53806877ac29b5c981f97651ea`
- 学习者/编辑：**Minor**。“常用内置类型”建议用 `isinstance(value, int)`，但 bool 是 int 子类；`isinstance(True, int)` 为真，可能把数量布尔值当作1。建议说明此例外并示范排除 bool 的校验。
- 资深 FDE/交付、AI/软件/安全：未发现内容缺陷；技术审查指出空值、业务字段、权限边界和示例限制清楚。
- 汇总处理决定：按 Minor 修订，补充 bool 子类边界和数量校验注意事项。来源核验：需要，已查 Python 官方文档。

### ENG-02｜函数与模块

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-02.md`
- 原文 blob SHA：`ce0427e2310e876ac1e0777d3a310d495e711c64`
- 学习者/编辑、资深 FDE/交付、AI/软件/安全：均未发现需分级的问题。函数返回值、副作用、可变默认参数、模块导入和主入口保护定义与示例一致；练习、答案和验收匹配。
- 汇总处理决定：无需文章修订；保留未运行代码声明。

### ENG-03｜集合与数据转换

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-03.md`
- 原文 blob SHA：`7ad47956fb4a26504f18da868c9508ad64997f95`
- 学习者/编辑：**Minor**。库存练习出现同键数量5和7；参考答案保留第一条并输出确定工厂汇总，虽在末尾说明需先判断重复记录语义，可能仍令学习者误认汇总为权威值。建议把冲突记录隔离到待裁定项，受影响汇总标为未决，或在题目指定业务聚合规则。
- 资深 FDE/交付、AI/软件/安全：未发现缺陷；认为重复记录答案保留首项并提示业务语义需确认，边界已明确。此为审查者分歧，协调者根据答案具体输出仍显示确定总量，采纳低成本修订以消除歧义，不将其升级为事实错误。
- 汇总处理决定：按 Minor 处理。外部来源核验：不需要，属题目与答案一致性判断。

### ENG-04｜异常与日志

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-04.md`
- 原文 blob SHA：`53140876dad1082a27928189592c80c19f2c766c`
- 三角色均未发现需分级的问题。业务空结果与异常区分、逐行拒收与整批失败、资源清理、重试与幂等、日志脱敏和练习答案一致。
- 汇总处理决定：无需文章修订；示例保持未运行声明。

### ENG-05｜类型注解与 Pydantic

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-05.md`
- 原文 blob SHA：`9b9305334c703599bbd9ab8c6f01d023f1fd2e91`
- 三角色均未发现需分级的问题。静态注解与运行时验证、必需/可空、宽松转换、权限分层和错误脱敏有明确区分；Pydantic 版本与示例未执行状态已说明。
- 汇总处理决定：无需文章修订。

### ENG-06｜虚拟环境与依赖

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-06.md`
- 原文 blob SHA：`4b4371145cbca814646b8dac95abf6979586d016`
- 学习者/编辑发现：
  - **Minor｜PowerShell 激活命令缺少当前目录前缀**。原文列出 `.venv\Scripts\Activate.ps1`；建议改为 `..venv\Scripts\Activate.ps1`，否则照抄可能无法调用当前目录脚本。Microsoft Learn 已核验。
- 资深 FDE/交付发现：
  - **Minor｜代码围栏转义**。多个示例使用字面转义的反引号围栏，Markdown 不会将其渲染为标准代码块。建议统一换成标准三反引号围栏。
  - **Suggestion｜Requests 示例固定版本过旧**。示例 `requests==2.32.3` 早于修复版本2.33.0；官方通告限定仅直接调用 `extract_zipped_paths()` 的代码受 CVE-2026-25645 影响，但示例版本仍可能误导照抄。建议改成审查日官方最新版并明确须按组织批准版本更新，或使用版本占位说明。
- AI/软件/安全发现：
  - **Suggestion｜`requirements-lock.txt` 名称可能暗示正式锁文件**。原文正确说明 `pip freeze` 是环境快照且不是完整复现/安全审计，但文件名易误读。建议改名为 `requirements-snapshot.txt` 或明确它只是示例名。pip 官方文档已核验。
- 汇总处理决定：修复激活命令和围栏；更新并限定 Requests 版本示例；将快照文件名改为不与 lockfile 混淆的名称。严重度：Minor 2、Suggestion 2。

### ENG-07｜HTTP 与 REST

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-07.md`
- 原文 blob SHA：`57f57db856baf86aa25a2a86c894c860325375f5`
- 学习者/编辑、AI/软件/安全：未发现需分级的问题；HTTP 方法语义、授权、超时未知状态、幂等、分页和敏感信息边界明确。
- 资深 FDE/交付发现：
  - **Minor｜401 缺少 WWW-Authenticate 规范要求**。状态码段仅写未认证或认证无效；RFC 9110 §15.5.2 要求生成 401 时必须提供适用挑战。建议补充挑战头要求，或说明具体认证契约必须定义它。
  - **Minor｜代码围栏转义**。HTTP/JSON 代码示例使用字面转义围栏，不能作为标准 Markdown 代码块呈现。建议统一修正。
- 汇总处理决定：按两项 Minor 修复。来源核验：需且已查 RFC 9110。

### ENG-08｜FastAPI

- 路径：`ideas/Position/FDE/knowledge/ENG/ENG-08.md`
- 原文 blob SHA：`0c0e6943089b3af244d1a9f615e24f4b0fe2569a`
- 学习者/编辑、资深 FDE/交付：未发现实质缺陷；请求模型、依赖注入、响应 DTO、认证/授权分离、异步边界和测试策略清楚。
- 资深 FDE/交付发现：
  - **Minor｜代码围栏转义**。示例使用字面转义围栏，不按正常 Markdown 代码块渲染。建议统一修正。
- AI/软件/安全发现：
  - **Suggestion｜验证错误处理器的敏感输入细则可更具体**。正文已说不返回原始验证输入，并提醒日志脱敏；建议补充若覆盖 `RequestValidationError`，生产环境不要回传/日志记录 request body，只暴露允许的错误类别和字段路径。FastAPI 官方文档展示了 body 回传调试示例，支持将生产边界说得更具体。
- 汇总处理决定：修复围栏并增加验证错误 handler 的生产隐私提示。来源核验：需且已查 FastAPI 官方文档。

## 汇总与修订前状态

- Blocker：0；Major：0；Minor：6；Suggestion：3。
- ENG-03 是否构成 Minor、ENG-06/07/08围栏渲染问题，以及技术性细节的严重度存在审查角色差异；上述差异均予以保留。主代理处理决定只记录质量判断，不抹去任何独立意见。
- 此报告先于文章修订创建；第一轮审查结束前没有修改 ENG 文章。文章皆为 Draft，Owner Accepted 未改变。
- 代码和依赖未安装或执行；外部技术行为核对基于官方文件，不等同于目标项目集成测试。


## 修订与复验记录（2026-12-03）

| 文章 | 最终修订提交 SHA | 最终 blob SHA | 复验角色与验证证据 | 结果 |
|---|---|---|---|---|
| ENG-01 | `92e80f8d077e00fab21f91f7a9b1a9f94a4391fa` | `413ced401cf0f6864fe77f75ffda9b53d323cc76` | 学习者/编辑、资深 FDE/交付、AI/软件/安全；明确 bool 是 int 子类，数量字段需要时排除 bool | 通过，无新问题 |
| ENG-03 | `8d963da730a804fdb5ba518ce7816ff13dd28274` | `fd147398f30c1b15dfa672bd4718a1089895aa9d` | 资深 FDE/交付、AI/软件/安全；答案展示两批输入合并；首次出现的工厂初始化，普通记录累计，冲突工厂置 None 后不再累计；示例输出 `{'0010': None, '0020': 4}` 与逐行计算一致 | Minor、Major 均关闭；通过，无新问题 |
| ENG-06 | `92331d6847d59c141c081c703ed5b0ac1dac221a` | `50210f4157325fea3c9712a3e9de0293cddcbe78` | 学习者/编辑、资深 FDE/交付、AI/软件/安全；PowerShell 使用 `..venv\Scripts\Activate.ps1`；Requests 示例为审查日2.34.2且要求按组织安全策略复核；freeze 文件命名为 snapshot 并说明不是 lockfile；所有围栏标准且闭合 | 两项 Minor、两项 Suggestion 均关闭；通过 |
| ENG-07 | `5c2bb6902773df6d363fc76fb149cb2158676061` | `c55b87eb01388bca448f42e7544173eb3cd42f51` | 学习者/编辑、资深 FDE/交付、AI/软件/安全；说明 401 必须带适用的 `WWW-Authenticate` 挑战；RFC 9110 §15.5.2 核验；代码围栏标准且闭合 | 两项 Minor 均关闭；通过 |
| ENG-08 | `b8be58f58013411219eeac9a2fb658cb290846f9` | `1b334d16593f4ab5e9b6e7589b80c7e8bed04dc1` | 学习者/编辑、资深 FDE/交付、AI/软件/安全；代码围栏修复；生产自定义验证异常处理器不回传或记录请求 body，只暴露获准错误类别/字段路径 | Minor、Suggestion 均关闭；通过 |

- ENG-03 复验过程曾发现修订引入的汇总初始化 Major：首次工厂记录因 `dict.get()` 初始值判断而未入总量。修订为“键不存在则初始化，已置为 None 的冲突总量保持未决”；资深交付和技术审查者对最终例子逐条复算，均确认闭合。该中间缺陷记录在此，不隐去。
- ENG-03 的“是否构成 Minor”首轮存在分歧：学习者认为确定汇总容易误导；另两角色认为原文已有保留首条的示意及业务口径提示。协调者先采纳保守澄清，并在复验发现代码问题后继续修正；各角色意见均保留。
- 总发现计数（含复验追补）：Blocker 0；Major 1；Minor 8；Suggestion 3。所有发现已修订并由非作者审查角色复验关闭。最终未解决问题0；文章继续为 Draft，Owner Accepted 未改变。
- 五篇修改文章均逐篇独立提交并从当前分支回读。未安装依赖、未执行代码或连接目标系统；来源核验不等同项目运行验证。
