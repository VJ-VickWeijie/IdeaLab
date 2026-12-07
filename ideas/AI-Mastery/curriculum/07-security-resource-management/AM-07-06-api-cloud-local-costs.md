---
id: AM-07-06
title: API、云端与本地资源成本
module: "07"
lesson: "06"
prerequisites: [AM-01-07, AM-02-03, AM-06-01]
capability_tags: [RESOURCE, SAFE]
reading_minutes: 30
practice_minutes: 45
practice_environment: personal-windows
content_status: draft
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: NIST AI RMF and Generative AI Profile
    url: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf
    source_version: "AI 100-1 (2023); AI 600-1 (2024)"
    checked_on: 2026-12-08
    source_type: official
  - title: OWASP GenAI Security Project
    url: https://genai.owasp.org/
    source_version: "动态；以页面当前发布为准"
    checked_on: 2026-12-08
    source_type: official
  - title: Microsoft Learn Windows Sandbox
    url: https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-overview
    source_version: "动态文档；not-stated"
    checked_on: 2026-12-08
    source_type: official
  - title: GitHub Docs Push protection
    url: https://docs.github.com/en/code-security/concepts/secret-security/push-protection
    source_version: "动态文档；not-stated"
    checked_on: 2026-12-08
    source_type: official
---

# AM-07-06｜API、云端与本地资源成本

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：RESOURCE, SAFE。前置：AM-01-07, AM-02-03, AM-06-01。

## 1. 学习目标与前置知识
建立含云调用、本地硬件、维护和人工复核的透明成本模型；缺少当前来源时保留变量而不造价格。
前置知识：AM-01-07, AM-02-03, AM-06-01。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
总拥有成本（TCO）包含固定成本、按量费用、失败重试、维护、许可、电力和人工。必须注明时间范围、单位、币种和排除项。

## 3. 底层运作原理
先估任务量、输入/输出量、缓存、重试和核验时间，再使用官方当前费率或实测值计算。价格和限额动态变化；本地方案也有电力、维护和设备折旧。

## 4. 主流工具及技术方案比较
比较云端可扩展性/数据传输/额度、本地隐私/硬件/维护、人工可控性/时间。没有同一输入下的实测数据，不排名速度或质量。
比较限于官方规范和文件资料；本课没有运行性能比较。

## 5. 贴合学习者需求的应用案例
使用虚构的每月120次任务和每次2分钟人工复核作为公式输入，不代表实际使用或费率；不购买服务、不发请求。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
统一工作负载后再估算：云端按量费率、本地硬件/电力/维护、人工流程的工时，以及失败重试和人工复核。成本公式示例 Ccloud=固定费+任务量×单位费+重试+人工复核；Clocal=设备/电力/维护+人工复核。费率未知时留空并标 not-verified。
## 7. 回家实践｜实操步骤
### 环境和安全边界
纸面公式或本地空表；不登录账单、不发 API 请求、不购买服务。

### 操作步骤
1. 输入：虚构月任务量 10/100/1000 次。2. 列云、本地、人工路径的固定/变量成本项。3. 为费率、币种、地区和单位填写来源；本课不核价，均保留 not-verified。4. 用符号表达公式并做数量敏感性分析。5. 检查点：单位一致、金额结果为空。失败分支：价格或能耗缺失时不得估填。预期产物：成本假设表和未来测量计划，不产生费用。

### 清理与回退
删除临时表格；没有订阅或服务需取消。
## 8. 常见错误及解决方案
错误例：只计 token 费（→加入失败、人工和维护）；旧价格当当前报价（→重查官方页并记日期）；假数据算精确总额（→保留变量/区间）。
- 未执行的练习不得从 not-run 改成 executed-pass；状态以证据日志为准。
## 9. 课后练习、参考答案与验收标准
练习：写 Ccloud(n)、Clocal(n)、Chuman(n) 公式，保留费率变量。验收：单位一致、来源日明确或 not-verified，呈现不确定性。
参考答案要点：练习：写 Ccloud(n)、Clocal(n)、Chuman(n) 公式，保留费率变量。验收：单位一致、来源日明确或 not-verified，呈现不确定性。  
最低验收：产物包含明确输入、权限/边界、证据状态和限制；不得填写虚构实测结果。课程内容审查不改变实践证据状态。

## 10. 知识延伸及跨领域应用
连接 AM-06-01 和 AM-07-07。2027 正式学习前需重查当前官方价格、地区和账户额度。
## 11. 官方参考资料、版本及核实日期
- [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), AI 100-1 (2023)；[NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), AI 600-1 (2024)。
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) 与 [OWASP GenAI Security Project](https://genai.owasp.org/)；动态网页，版本以页面当前发布为准。
- [Microsoft Learn: Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-overview)；动态文档，版本 not-stated。
- [GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)；动态文档，版本 not-stated。
- 本课直接来源于上述官方规范/产品文档；核实日 2026-12-08（Asia/Shanghai）。不代表已执行或认证；2027 正式学习前重查动态页面和账户资格。

### 实验与证据记录
- 检查项：AM-07-06 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
