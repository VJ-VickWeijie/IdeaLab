---
id: AM-07-06
title: API、云端与本地资源成本
module: "07"
lesson: "06"
prerequisites: [AM-01-07, AM-02-03, AM-06-01]
capability_tags: [RESOURCE]
reading_minutes: 30
practice_minutes: 45
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: OpenAI API Pricing
    url: https://developers.openai.com/api/docs/pricing
    source_version: "动态官方价目页面，not-stated"
    checked_on: 2026-12-08
    source_type: official
  - title: NIST AI RMF 1.0
    url: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf
    source_version: "AI 100-1 (2023)"
    checked_on: 2026-12-08
    source_type: official
---

# AM-07-06｜API、云端与本地资源成本

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：RESOURCE, SAFE。前置：[AM-01-07](../01-foundations/AM-01-07-model-selection.md), [AM-02-03](../02-tools-operations/AM-02-03-http-rest-api-lifecycle.md), [AM-06-01](../06-local-multimodal/AM-06-01.md)。

## 1. 学习目标与前置知识
建立含云调用、本地硬件、维护和人工复核的透明成本模型；缺少当前来源时保留变量而不造价格。
前置知识：[AM-01-07](../01-foundations/AM-01-07-model-selection.md), [AM-02-03](../02-tools-operations/AM-02-03-http-rest-api-lifecycle.md), [AM-06-01](../06-local-multimodal/AM-06-01.md)。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
总拥有成本（TCO）包含固定成本、按量费用、失败重试、维护、许可、电力和人工。必须注明时间范围、单位、币种和排除项。

## 3. 底层运作原理
对同一工作负载记录调用量、输入/输出、重试、人工复核时间和设备使用。云端计当前费率，本地计设备/能耗/维护，人工计工时。将假设与实测分开并做敏感性分析。
## 4. 主流工具及技术方案比较
云 API 易扩展但有按量费和数据路径要求；本地减少外传但有硬件/维护；人工可控但耗时。缺少同任务数据时不比较质量/速度。
## 5. 贴合学习者需求的应用案例
使用虚构的每月120次任务和每次2分钟人工复核作为公式输入，不代表实际使用或费率；不购买服务、不发请求。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
统一工作负载后再估算：云端按量费率、本地硬件/电力/维护、人工流程的工时，以及失败重试和人工复核。成本公式示例 Ccloud=固定费+任务量×单位费+重试+人工复核；Clocal=设备/电力/维护+人工复核。费率未知时留空并标 not-verified。
## 7. 回家实践｜实操步骤
### 环境和安全边界
使用纸面公式或本地空表；不登录账单、不发送 API 请求、不购买服务。

### 操作步骤
1. 输入：虚构月任务量 10、100、1000 次。
   - 预期：仅作为敏感性场景，不代表实际使用量。
   - 失败处理：不得把假设写成观测数据。
2. 列云端、本地、人工路径的固定与变量成本及单位，费率/币种/地区来源留 not-verified。
   - 预期：所有待测变量有单位和来源字段。
   - 失败处理：价格或能耗数据缺失时留空，不估填金额。
3. 用符号公式比较任务量变化，产出成本假设表。
   - 预期：公式完整但金额栏空白。
   - 恢复：发现单位不一致时先统一周期和币种，再重做比较。

### 清理与回退
删除临时表格；无订阅或服务需取消。
## 8. 常见错误及解决方案
错误例：只计 token 费（→加入失败、人工和维护）；旧价格当当前报价（→重查官方页并记日期）；假数据算精确总额（→保留变量/区间）。
- 未执行的练习不得从 not-run 改成 executed-pass；状态以证据日志为准。
## 9. 课后练习、参考答案与验收标准
练习：以符号变量比较云、本地和人工成本，并填写来源日期/未核实状态。

<details><summary>展开参考答案</summary>

答案：保留 Ccloud/Clocal/Chuman 公式，价格、币种和能耗未核实就留空，不购买服务或发送请求。

</details>

**最低验收：** 产物可复核、来源和状态明确，不得填写未运行结果。
## 10. 知识延伸及跨领域应用
连接 [AM-06-01](../06-local-multimodal/AM-06-01.md) 和 [AM-07-07](AM-07-07-quality-speed-cost-evaluation.md)。2027 正式学习前需重查当前官方价格、地区和账户额度。
## 11. 官方参考资料、版本及核实日期
- [OpenAI API Pricing](https://developers.openai.com/api/docs/pricing)；动态官方价目页面，not-stated。
- [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)；AI 100-1 (2023)。

OpenAI 官方 API 价目页面于 2026-12-08 浏览；本课不引用金额、不购买服务、不发送 API 请求。费率在 2027 学习时重新核实。
核实日：2026-12-08（Asia/Shanghai）。动态来源在 2027 正式学习前重查；官方资料不证明账户资格或实际执行结果。
### 实验与证据记录
- 检查项：AM-07-06 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
