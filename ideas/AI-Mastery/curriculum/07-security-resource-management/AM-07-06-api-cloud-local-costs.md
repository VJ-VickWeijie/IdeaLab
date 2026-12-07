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
列同一工作负载的路径；把固定/变动/人工变量分开；价格注明来源日期，未查则填 not-verified；用变量分析规模变化。
本节只阅读理论，无需登录账号、使用公司数据或访问生产环境。

## 7. 回家实践｜实操步骤
### 环境和安全边界
不访问计费页账户，不产生云端请求。后续学习前重新查官方价格并明确币种/地区。
本课提交的是练习设计，不会自动配置账户、安装工具、发起网络请求或连接 SAP。

### 清理与回退
删除本课临时合成笔记；不改动系统、仓库权限、账户或共享素材。若发现真实企业数据/凭据，立即停止相关步骤并安全报告。

## 8. 常见错误及解决方案
- 只算 token（→加重试和人工）；把旧价格当现价（→官方复核并标日期）；精确数字缺依据（→用变量/区间）。
- 把教材状态误当运行结果：核对逐项日志；无执行证据则保持 not-run。
- 超出任务范围或授权未知：停止相关步骤，记录具体阻断，不自行绕过。

## 9. 课后练习、参考答案与验收标准
练习：写 Ccloud(n)、Clocal(n)、Chuman(n) 公式，保留费率变量。验收：单位一致、来源日明确或 not-verified，呈现不确定性。
参考答案要点：练习：写 Ccloud(n)、Clocal(n)、Chuman(n) 公式，保留费率变量。验收：单位一致、来源日明确或 not-verified，呈现不确定性。  
最低验收：产物包含明确输入、权限/边界、证据状态和限制；不得填写虚构实测结果。课程内容审查不改变实践证据状态。

## 10. 知识延伸及跨领域应用
关联 AM-06-01、AM-07-07。所有现价与账号额度 2026-12-08 未核实，本课不提供价格。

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
