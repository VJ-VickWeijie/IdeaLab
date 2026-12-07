---
id: AM-07-07
title: 质量、速度与成本对照评测
module: "07"
lesson: "07"
prerequisites: [AM-01-08, AM-03-04, AM-07-06]
capability_tags: [RESOURCE, TASK]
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

# AM-07-07｜质量、速度与成本对照评测

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：RESOURCE, TASK。前置：AM-01-08, AM-03-04, AM-07-06。

## 1. 学习目标与前置知识
设计公平、可复现且不过度外推的评测协议，预先定义数据、版本、指标、失败类型和停止条件。
前置知识：AM-01-08, AM-03-04, AM-07-06。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
基准评测在固定设置下比较表现；离线评测不等于真实用户效果。质量、时延、成本、隐私是不同维度，不应被单一综合分数掩盖。

## 3. 底层运作原理
冻结输入、提示和工具版本；预定义指标；一致执行；记录环境、失败和人工评分规则；报告样本量与限制。选择样本、随机性、版本漂移会影响结果。

## 4. 主流工具及技术方案比较
规则检查容易复现但范围窄；人工评分能检查语义但有主观成本；模型评审可扩量但会引入评审模型偏差。可组合但注明盲点。
比较限于官方规范和文件资料；本课没有运行性能比较。

## 5. 贴合学习者需求的应用案例
以共享 SAP 的合成向量拟定 Python reference 与人工答案比较协议，但项目当前 Python harness 未运行。不得填写准确率、延迟、性能数字。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
评测应先定义可证伪问题、冻结输入/提示/版本，再设质量、资源指标和失败分类。报告样本规模、分布和限制；单一均值可能遮盖失败。小型合成集只支持有限探索性结论。
## 7. 回家实践｜实操步骤
### 环境和安全边界
只写评测协议，不安装模型、不发云请求、不运行 Python 或 SAP。

### 操作步骤
1. 输入：固定的一组合成向量和候选输出规范。2. 定可证伪问题并记录候选版本、环境和数据摘要。3. 规定质量量表、资源指标、失败分类和计时起止。4. 制作空结果表，指定人工复核方式。5. 检查点：同一输入用于所有候选、结果栏为空。失败分支：样本/版本/授权缺失则标 HOLD；未运行禁止填写分数。预期产物：协议和空表，不是测试结果。

### 清理与回退
无运行环境需清理；删除本地草稿即可。
## 8. 常见错误及解决方案
错误例：候选使用不同输入（→冻结输入和提示）；只报均值（→呈现失败分布）；把预期写成观测值（→留空直到实测）。
- 未执行的练习不得从 not-run 改成 executed-pass；状态以证据日志为准。
## 9. 课后练习、参考答案与验收标准
交付一页协议和空白结果表。验收：条件可复现、至少一个质量指标/资源指标、结果全空且限制清楚。
参考答案要点：交付一页协议和空白结果表。验收：条件可复现、至少一个质量指标/资源指标、结果全空且限制清楚。  
最低验收：产物包含明确输入、权限/边界、证据状态和限制；不得填写虚构实测结果。课程内容审查不改变实践证据状态。

## 10. 知识延伸及跨领域应用
用于 AM-P06 和 AM-P08 方案筛选。硬件或版本不同的结果不可直接比较。
## 11. 官方参考资料、版本及核实日期
- [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), AI 100-1 (2023)；[NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), AI 600-1 (2024)。
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) 与 [OWASP GenAI Security Project](https://genai.owasp.org/)；动态网页，版本以页面当前发布为准。
- [Microsoft Learn: Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-overview)；动态文档，版本 not-stated。
- [GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)；动态文档，版本 not-stated。
- 本课直接来源于上述官方规范/产品文档；核实日 2026-12-08（Asia/Shanghai）。不代表已执行或认证；2027 正式学习前重查动态页面和账户资格。

### 实验与证据记录
- 检查项：AM-07-07 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
