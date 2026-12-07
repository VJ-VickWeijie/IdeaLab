---
id: AM-07-05
title: 企业数据边界与 SAP 合成案例
module: "07"
lesson: "05"
prerequisites: [AM-07-01, AM-07-03, AM-07-04]
capability_tags: [SAFE, ABAP, KNOW]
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

# AM-07-05｜企业数据边界与 SAP 合成案例

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：SAFE, ABAP, KNOW。前置：AM-07-01, AM-07-03, AM-07-04。

## 1. 学习目标与前置知识
按来源/敏感性/用途分级，解释共享 SAP 样例中静态 lint、参考向量和目标平台验证的证据边界。
前置知识：AM-07-01, AM-07-03, AM-07-04。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
数据分类应由所有者和组织政策定义。公开不等于无许可限制；个人/内部/敏感资料不能因脱敏而自动允许外发。真正合成素材须由教学作者虚构，不能只给真实数据改名。

## 3. 底层运作原理
逐跳检查数据流：来源、处理位置、工具权限、输出/日志、保留方式。共享 SAP 素材存在三类不同验证：abaplint 静态检查、Python 参考实现/合成向量、获批 SAP 环境验证，任何一层均不替代其他层。

## 4. 主流工具及技术方案比较
真实样本相关性高但有数据边界风险，本任务禁止使用；合成材料安全可控但不能代表业务现实；脱敏材料仍可能重识别或保留敏感规则。
比较限于官方规范和文件资料；本课没有运行性能比较。

## 5. 贴合学习者需求的应用案例
引用共享目录 ../../projects/sap-abap-synthetic/README.md。其 SYN-MAT 标识和教学点数均为虚构；日志明确 Python/abaplint 未运行，SAP 环境需平台验证。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
沿数据流标记来源、分类、用途、处理位置、工具、日志与保留期限。共享 SAP 素材分为 abaplint 静态检查、Python 参考实现/向量、获批 SAP 平台验证三层；一层证据不推导另一层通过。lock-only 依赖解析不是安装、lint 或代码测试。
## 7. 回家实践｜实操步骤
### 环境和安全边界
仅只读共享合成目录的 README、规则、向量和 run-log；不复制企业材料、不安装依赖、不运行工具、不连接 SAP。

### 操作步骤
1. 输入：共享素材 README、evidence/run-log.md、decision table 和 vectors。2. 填数据分类表并说明合成来源。3. 制作三层矩阵：当前状态、可支持结论、不能支持结论。4. 将 lock-only 解析单独列为依赖元数据结果。5. 检查点：状态与实时 main 的日志一致。失败分支：出现企业数据即停止并移除副本；无平台环境标 needs-platform-validation。预期产物：允许/禁止处理表及证据矩阵。

### 清理与回退
不改共享素材；删除私人笔记副本。
## 8. 常见错误及解决方案
错误例：真实业务规则换名后上传（→重新独立构造）；Python 结果推成 ABAP 通过（→分层陈述）；旧日志覆盖 main 新状态（→重读实时文件）。
- 未执行的练习不得从 not-run 改成 executed-pass；状态以证据日志为准。
## 9. 课后练习、参考答案与验收标准
练习：填写证据矩阵。参考状态：abaplint not-run、Python vectors not-run、SAP needs-platform-validation；仅有 lock-only 元数据解析记录。
参考答案要点：练习：填写证据矩阵。参考状态：abaplint not-run、Python vectors not-run、SAP needs-platform-validation；仅有 lock-only 元数据解析记录。  
最低验收：产物包含明确输入、权限/边界、证据状态和限制；不得填写虚构实测结果。课程内容审查不改变实践证据状态。

## 10. 知识延伸及跨领域应用
连接 AM-04-04 和 AM-08-06。真实 SAP release/行为需要获批平台验证。
## 11. 官方参考资料、版本及核实日期
- [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), AI 100-1 (2023)；[NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), AI 600-1 (2024)。
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) 与 [OWASP GenAI Security Project](https://genai.owasp.org/)；动态网页，版本以页面当前发布为准。
- [Microsoft Learn: Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-overview)；动态文档，版本 not-stated。
- [GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)；动态文档，版本 not-stated。
- 本课直接来源于上述官方规范/产品文档；核实日 2026-12-08（Asia/Shanghai）。不代表已执行或认证；2027 正式学习前重查动态页面和账户资格。

### 实验与证据记录
- 检查项：AM-07-05 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
