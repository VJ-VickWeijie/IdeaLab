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
Microsoft Learn 明确指出 Windows Sandbox 默认启用网络和剪贴板重定向。网络可能访问内网；剪贴板能在宿主与访客间共享内容。自定义配置可显式禁用网络/剪贴板并将合成输入目录映射为只读。配置文件草案不能代替实际设备验证。
## 7. 回家实践｜实操步骤
### 环境和安全边界
不启用 Windows 功能、不改 BIOS、不运行未知程序。设备版本和 Sandbox 资格未验证。

### 操作步骤
1. 输入：SYN-P07-ATTACK-001 合成文本和下方配置草案。2. 在离线文本编辑器写 .wsb，显式设 Networking 与 ClipboardRedirection 为 Disable。3. 若需映射目录，确认只含合成资料并设 ReadOnly=true。4. 检查点：网络默认开启已列为风险；路径或设备资格未知则停止启动。5. 产物：边界图、配置草案和启动前清单。失败分支：版本或配置不确定时只保留纸面设计，标 needs-platform-validation。未来如获授权，另行实测启动和网络状态。预期结果是文档，不是隔离通过。

### 清理与回退
本次不启用功能。未来实例使用后关闭并确认销毁，不删除未知宿主路径。
## 8. 常见错误及解决方案
配置草案：

<Configuration><Networking>Disable</Networking><ClipboardRedirection>Disable</ClipboardRedirection></Configuration>

错误例：默认启动后假定离网（→显式禁用并核实）；写权限映射（→只读）；设备不支持仍运行（→停止并转纸面方案）。
- 未执行的练习不得从 not-run 改成 executed-pass；状态以证据日志为准。
## 9. 课后练习、参考答案与验收标准
交付一张实验边界图和检查表。参考答案：首选纯静态审查；若另获授权执行，则使用一次性实例、只读映射、无凭据并关闭不必要通道。通过条件：说清版本、网络和共享限制。
参考答案要点：交付一张实验边界图和检查表。参考答案：首选纯静态审查；若另获授权执行，则使用一次性实例、只读映射、无凭据并关闭不必要通道。通过条件：说清版本、网络和共享限制。  
最低验收：产物包含明确输入、权限/边界、证据状态和限制；不得填写虚构实测结果。课程内容审查不改变实践证据状态。

## 10. 知识延伸及跨领域应用
迁移到本地测试和 AM-08 服务隔离。Sandbox 不能取代补丁、端点权限和恶意软件分析。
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
