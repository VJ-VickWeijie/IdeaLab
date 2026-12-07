---
id: AM-07-02
title: Windows 沙盒与安全实验区
module: "07"
lesson: "02"
prerequisites: [AM-07-01, AM-02-02]
capability_tags: [SAFE, TOOLS]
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

# AM-07-02｜Windows 沙盒与安全实验区

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：SAFE, TOOLS。前置：AM-07-01, AM-02-02。

## 1. 学习目标与前置知识
设计一次性、最少共享通道的实验区，并说明宿主、文件映射、剪贴板和网络的隔离边界。
前置知识：AM-07-01, AM-02-02。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
沙盒是隔离执行环境；虚拟机提供独立操作系统边界；临时目录本身不隔离进程、权限或网络。隔离只能降低风险，不能证明未知程序安全。

## 3. 底层运作原理
共享剪贴板、映射目录、网络和设备会形成跨界通道。Microsoft 文档说明 Windows Sandbox 的支持版本、网络等行为会随配置和版本变化；默认网络需核查。

## 4. 主流工具及技术方案比较
比较 Windows Sandbox 的轻量/临时特征、完整 VM 的控制与维护负担、普通临时目录缺少隔离的限制。核对学习时 Windows 版本和编辑版；未知则只做架构设计。
比较限于官方规范和文件资料；本课没有运行性能比较。

## 5. 贴合学习者需求的应用案例
用自造文本 SYN-INJECTION-01.md 进行静态阅读即可；不运行未知代码。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
画宿主、沙盒、只读映射、剪贴板和网络边界；关闭非必要通道；仅映射合成文件；定义销毁和停止规则。无管理员操作，不启用 Windows 功能，不运行程序。
本节只阅读理论，无需登录账号、使用公司数据或访问生产环境。

## 7. 回家实践｜实操步骤
### 环境和安全边界
本文是设计练习，不要求管理员权限、BIOS 改动或虚拟化操作。未来执行前重查设备和组织策略；结束时只销毁获准的临时实例。
本课提交的是练习设计，不会自动配置账户、安装工具、发起网络请求或连接 SAP。

### 清理与回退
删除本课临时合成笔记；不改动系统、仓库权限、账户或共享素材。若发现真实企业数据/凭据，立即停止相关步骤并安全报告。

## 8. 常见错误及解决方案
- 把 temp 叫沙盒（→改称临时目录）；网络未核查（→不执行）；把隔离当绝对防护（→列剩余风险和停止条件）。
- 把教材状态误当运行结果：核对逐项日志；无执行证据则保持 not-run。
- 超出任务范围或授权未知：停止相关步骤，记录具体阻断，不自行绕过。

## 9. 课后练习、参考答案与验收标准
交付一张实验边界图和检查表。参考答案：首选纯静态审查；若另获授权执行，则使用一次性实例、只读映射、无凭据并关闭不必要通道。通过条件：说清版本、网络和共享限制。
参考答案要点：交付一张实验边界图和检查表。参考答案：首选纯静态审查；若另获授权执行，则使用一次性实例、只读映射、无凭据并关闭不必要通道。通过条件：说清版本、网络和共享限制。  
最低验收：产物包含明确输入、权限/边界、证据状态和限制；不得填写虚构实测结果。课程内容审查不改变实践证据状态。

## 10. 知识延伸及跨领域应用
关联 AM-05-08 的审批回退。Windows 功能和账户资格在正式学习时动态复核；当前设备未验证。

## 11. 官方参考资料、版本及核实日期
- [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), AI 100-1 (2023)；[NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), AI 600-1 (2024)。
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) 与 [OWASP GenAI Security Project](https://genai.owasp.org/)；动态网页，版本以页面当前发布为准。
- [Microsoft Learn: Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-overview)；动态文档，版本 not-stated。
- [GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)；动态文档，版本 not-stated。
- 本课直接来源于上述官方规范/产品文档；核实日 2026-12-08（Asia/Shanghai）。不代表已执行或认证；2027 正式学习前重查动态页面和账户资格。

### 实验与证据记录
- 检查项：AM-07-02 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
