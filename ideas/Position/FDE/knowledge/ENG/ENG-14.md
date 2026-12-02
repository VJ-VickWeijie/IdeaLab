# ENG-14｜TypeScript 与前端接口

> 适用对象：需要为 FDE PoC、内部工具或业务门户构建前端的工程师。前置：基本 JavaScript、HTTP/REST、JSON 与 ENG-05 类型校验。示例采用现代 TypeScript 语法，须按项目 tsconfig 与运行环境复核。

## 学习目标
理解 TypeScript 类型检查与 JavaScript 运行时的边界；定义 API 请求/响应类型；处理加载、成功、空结果和错误状态；掌握浏览器 CORS、凭据与敏感数据边界。

## 1. TypeScript 的作用和边界
TypeScript 为 JavaScript 添加静态类型系统，编译器帮助发现拼写、接口使用及类型不一致问题。类型会在编译时擦除，不能在运行时验证来自网络的 JSON。类型断言只是告诉编译器“按此类型看待”，不是数据校验。因此 response.json() 结果应先作为 unknown，再经 schema 校验或显式检查。

类型设计应描述业务契约，不应把数据库内部行结构直接暴露到浏览器。区分必需字段、可空字段和可选字段；避免到处使用 any。联合类型可表达状态，泛型可复用分页响应，类型收窄应基于实际检查。

## 2. API 契约与客户端边界
服务端 OpenAPI/schema 是接口事实来源之一，前端类型可从契约生成，但仍需保持生成器版本和 schema 同步。前端发请求时考虑：
- HTTP method、路径、query、请求体和内容类型。
- 成功状态、无内容响应、分页以及错误响应结构。
- 超时、取消、重试、重复提交和幂等性。
- 身份凭据如何传递、刷新和清除。
- 版本兼容、日期/时区和数字精度问题。
浏览器客户端不应持有服务端 API 密钥或 SAP 凭据。高权限操作必须由服务端授权，不能依赖隐藏按钮或前端路由保护。

## 3. 安全地读取 JSON

    type PurchaseOrder = {
      poNumber: string;
      status: "open" | "closed";
      vendorName?: string;
    };

    async function fetchOrder(id: string): Promise<PurchaseOrder> {
      const response = await fetch(
        "/api/purchase-orders/" + encodeURIComponent(id),
        { headers: { Accept: "application/json" } }
      );
      if (!response.ok) {
        throw new Error("订单查询失败，HTTP " + response.status);
      }
      const raw: unknown = await response.json();
      return parsePurchaseOrder(raw);
    }

parsePurchaseOrder 必须在运行时检查对象形状、字段类型及允许值；TypeScript 编译通过不能替代此校验。错误信息对用户保持简洁，诊断细节写到受控日志且脱敏。生产代码还应通过 AbortController 或客户端库设置超时/取消，并区分网络失败、HTTP 错误、解析错误和业务拒绝。

## 4. UI 状态与可访问性
接口页面至少表达 loading、success、empty、error、unauthorized 状态；避免把“空数据”和“加载失败”混成空白页面。分页应显示当前范围，并防止旧请求覆盖新查询结果。对搜索输入使用取消或请求序号避免竞态。按钮提交期间应防止用户无意重复操作，但后端仍要处理重试和幂等。

键盘操作、焦点顺序、标签及错误提示应可访问。不要仅用颜色表达状态。错误提示提供用户可执行的下一步，但不要把内部堆栈、数据库 SQL 或令牌展示出来。

## 5. CORS、身份与浏览器限制
同源策略限制浏览器脚本读取不同 origin 的响应。服务器可通过 CORS 响应头允许指定 origin；跨域复杂请求可能先发 OPTIONS preflight。CORS 是浏览器读取响应的机制，不是身份认证或服务端授权。将所有来源设为通配符，尤其与凭据混用，可能既不符合浏览器要求也扩大暴露面。开发代理可以简化本地同源调用，但生产 CORS 仍应由服务端或网关正确配置。不要用 no-cors 作为通用修复，它会使响应成为脚本不可读的 opaque response。

若使用 cookie 会话，处理 SameSite、Secure、HttpOnly、CSRF 防护和 CORS credentials 的组合；token 存储策略需评估 XSS 风险和威胁模型，避免将长期高权限秘密随意放进浏览器存储。依赖 HTTPS 并限制来源、方法、头和凭据。

## 6. 企业案例
内部采购看板显示用户授权范围内的订单。前端调用自有后端，不直接访问 SAP；后端通过受控服务账号连接 SAP，并按当前用户、组织和字段策略授权。前端处理 401/403、空列表、服务超时和分页；只呈现必要字段。验收同时检查浏览器网络面板无秘密、服务端逐请求授权、CORS 精确来源、错误提示脱敏及键盘可操作。

## 7. 常见排障
- 编译通过但接口运行报错：网络 JSON 未经运行时 schema 校验，或部署契约不一致。
- 浏览器 CORS 报错：查看 OPTIONS 和响应头，核对 origin、方法、headers、credentials；不是添加 no-cors。
- 请求结果错乱：检查并发请求顺序，取消旧请求或忽略过期响应。
- 类型被 any 绕过：缩小边界，在解析网络输入时用 unknown 和验证函数。
- 前端隐藏了功能但接口仍可调用：授权必须在服务端执行。
- 日期或金额不同：明确时区、货币、精度和序列化约定，避免浮点数承担金额精确计算。

## 练习与答案
练习：订单列表接口可能返回 200 空数组、401、403、500，且记录字段新增。前端应如何设计类型、运行时校验和 UI？
答案：定义明确的响应类型，但网络 JSON 先当 unknown 并按 schema 校验；200 空数组显示 empty，401 导向登录或会话恢复，403 显示无权限，500 显示安全的重试提示并保留 request ID。新字段可按契约兼容性决定是否必需；不要将整个响应盲目断言为类型。授权由服务端复核，UI 无秘密，失败请求可观测且不泄露敏感内容。

## 验收标准
- 解释类型擦除及静态类型与运行时校验差别。
- 为接口设计请求、响应和错误状态类型。
- 处理 JSON 校验、加载/空/错误、取消和竞态。
- 正确理解 CORS 不等于认证授权。
- 不在浏览器暴露 SAP 凭据、服务端密钥或未授权数据。

## 参考资料
- TypeScript Handbook：https://www.typescriptlang.org/docs/handbook/intro.html
- TypeScript Everyday Types：https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
- MDN Fetch API：https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch
- MDN CORS：https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS
- 示例未在项目中执行；编译与运行时校验依项目工具链确定。
