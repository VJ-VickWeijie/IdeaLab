---
id: AM-07-08
title: 风险分级与发布验收
module: "07"
lesson: "08"
prerequisites: [AM-07-01, AM-07-02, AM-07-03, AM-07-04, AM-07-05, AM-07-06, AM-07-07]
capability_tags: [SAFE, RESOURCE, TASK]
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

# AM-07-08｜风险分级与发布验收

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：SAFE, RESOURCE, TASK。前置：AM-07-01, AM-07-02, AM-07-03, AM-07-04, AM-07-05, AM-07-06, AM-07-07。

## 1. 学习目标与前置知识
按影响、可逆性和证据强度为模拟变更分级，定义人审、阻断、回滚与复验条件。
前置知识：AM-07-01, AM-07-02, AM-07-03, AM-07-04, AM-07-05, AM-07-06, AM-07-07。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
风险等级用于优先排序，并非精确概率。验收标准须连接可观察证据和未覆盖风险。

## 3. 底层运作原理
变更申请→分类数据/权限/影响→核证据→批准→受控验证→监控→回滚或关闭。涉及企业敏感材料、付费服务、生产系统、外部写入或未知权限时暂停相关步骤并升级。

## 4. 主流工具及技术方案比较
定性等级透明但依赖规则一致；风险矩阵便于排序却可能制造精确错觉；阻断清单便于门控但需维护。始终保留判断依据。
比较限于官方规范和文件资料；本课没有运行性能比较。

## 5. 贴合学习者需求的应用案例
未来 AM-P08 涉及家庭 PC/NAS/GitHub/AI 服务。未知 NAS 型号/UGOS 时不假定功能；不启用公网入口、生产连接或自动部署。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
对虚构工作流写目的、数据类别、影响、可逆性、证据、批准人、停止条件、回退和复验。只做桌面推演，不发布系统。
本节只阅读理论，无需登录账号、使用公司数据或访问生产环境。

## 7. 回家实践｜实操步骤
### 环境和安全边界
硬阻断条件：真实企业数据/凭据、未经授权的费用、生产访问、外部副作用、关键来源或恢复方式未知。课程练习不授予执行授权。
本课提交的是练习设计，不会自动配置账户、安装工具、发起网络请求或连接 SAP。

### 清理与回退
删除本课临时合成笔记；不改动系统、仓库权限、账户或共享素材。若发现真实企业数据/凭据，立即停止相关步骤并安全报告。

## 8. 常见错误及解决方案
- 低分就自动放行（→列硬阻断项）；回滚只写恢复备份（→列数据、步骤和验证证据）；证据缺失（→HOLD）。
- 把教材状态误当运行结果：核对逐项日志；无执行证据则保持 not-run。
- 超出任务范围或授权未知：停止相关步骤，记录具体阻断，不自行绕过。

## 9. 课后练习、参考答案与验收标准
练习：评估向家庭 NAS 同步 AI 摘要。答案当前为 HOLD：数据分类/设备版本/权限/恢复证据未知；可先交合成纸面设计。验收要能解释责任人和解除阻断条件。
参考答案要点：练习：评估向家庭 NAS 同步 AI 摘要。答案当前为 HOLD：数据分类/设备版本/权限/恢复证据未知；可先交合成纸面设计。验收要能解释责任人和解除阻断条件。  
最低验收：产物包含明确输入、权限/边界、证据状态和限制；不得填写虚构实测结果。课程内容审查不改变实践证据状态。

## 10. 知识延伸及跨领域应用
为 AM-08-08 提供风险登记。所有生产、费用和敏感数据边界保持本项目限制。

## 11. 官方参考资料、版本及核实日期
- [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), AI 100-1 (2023)；[NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), AI 600-1 (2024)。
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) 与 [OWASP GenAI Security Project](https://genai.owasp.org/)；动态网页，版本以页面当前发布为准。
- [Microsoft Learn: Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-overview)；动态文档，版本 not-stated。
- [GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)；动态文档，版本 not-stated。
- 本课直接来源于上述官方规范/产品文档；核实日 2026-12-08（Asia/Shanghai）。不代表已执行或认证；2027 正式学习前重查动态页面和账户资格。

### 实验与证据记录
- 检查项：AM-07-08 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
