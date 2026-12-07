---
id: AM-07-01
title: 最小权限与能力清单
module: "07"
lesson: "01"
prerequisites: [AM-03-01]
capability_tags: [SAFE, TASK]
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

# AM-07-01｜最小权限与能力清单

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：SAFE, TASK。前置：AM-03-01。

## 1. 学习目标与前置知识
为模拟工作流识别用户、模型、代理、工具和服务的权限，产出最小权限矩阵、批准点与撤销办法。
前置知识：AM-03-01。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
最小权限（least privilege）是仅授予完成任务所需的权限，并限制对象、动作和时限。能力清单描述“谁对什么可做什么”。模型建议、宿主授权和工具实际权限相互独立。工具调用应在执行端进行身份、参数、资源范围和副作用检查；提示词不构成访问控制。

## 3. 底层运作原理
模型提出工具调用，宿主在执行前校验调用者、参数、对象、范围和批准条件；执行器随后以自身凭据访问资源。将授权检查放在执行边界，记录拒绝/允许和撤销；提示词不是权限机制。
## 4. 主流工具及技术方案比较
比较只读角色、范围限定写权限与逐次人工批准：只读较稳但可能过宽，人工批准细但增加延迟，短时窄范围授权可减少持续暴露。组合使用。
## 5. 贴合学习者需求的应用案例
用虚构 SAP 订单向量生成摘要：学习者只读项目 fixtures，模型不能联网，脚本不能改原文件；有改动需求时只生成补丁供人审。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
把主体区分为人类、模型、宿主/代理、工具进程和目标服务。针对每个主体记录身份、可读写对象、网络目的地、时限、批准者和撤销方式。微软威胁建模指南的设计循环包括绘图、识别威胁、计划缓解和验证；此处只采用方法，不运行工具。
## 7. 回家实践｜实操步骤
### 环境和安全边界
只用纸面矩阵和虚构请求，不访问网络、不更改文件权限。

### 操作步骤
1. 输入：读取 SYN-ORD-001 并摘要；范围限定于项目合成向量。2. 列出学习者、模型、宿主和工具。3. 为每个主体填写读/写/删除/联网、资源范围、期限、审批人和撤销方式。4. 写一条允许、两条拒绝判断。5. 检查点：每个允许动作均对应具体主体和资源；未知权限标 not-verified。失败分支：无法限制资源范围则改为纯阅读，不调用工具。预期产物：离线只读矩阵；没有真实权限变更。

### 清理与回退
删除临时矩阵；没有系统设置需撤回。
## 8. 常见错误及解决方案
错误例：把可读文件写成宽泛主目录（→限定单一合成目录）；把提示词当权限（→宿主检查授权）；权限未知仍调用（→拒绝并记录缺口）。
- 未执行的练习不得从 not-run 改成 executed-pass；状态以证据日志为准。
## 9. 课后练习、参考答案与验收标准
练习：为 SYN-ORD-001 摘要任务提交权限矩阵和一条允许、两条拒绝判断。

<details><summary>展开参考答案</summary>

答案：仅允许本地读取合成向量；拒绝主目录、联网、删除、覆盖；变更需求只生成补丁待人批准。

</details>

**最低验收：** 产物可复核、来源和状态明确，不得填写未运行结果。
## 10. 知识延伸及跨领域应用
可迁移到 GitHub bot、MCP、NAS。权限矩阵只是设计文件，不能证明账户按此配置。
## 11. 官方参考资料、版本及核实日期
- [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), AI 100-1 (2023)；[NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), AI 600-1 (2024)。
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) 与 [OWASP GenAI Security Project](https://genai.owasp.org/)；动态网页，版本以页面当前发布为准。
- [Microsoft Learn: Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-overview)；动态文档，版本 not-stated。
- [GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)；动态文档，版本 not-stated。
- 本课直接来源于上述官方规范/产品文档；核实日 2026-12-08（Asia/Shanghai）。不代表已执行或认证；2027 正式学习前重查动态页面和账户资格。

### 实验与证据记录
- 检查项：AM-07-01 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
