---
id: AM-07-03
title: 密钥、令牌与认证材料
module: "07"
lesson: "03"
prerequisites: [AM-07-01, AM-02-03]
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

# AM-07-03｜密钥、令牌与认证材料

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：SAFE, TOOLS。前置：AM-07-01, AM-02-03。

## 1. 学习目标与前置知识
区分认证、授权、令牌与密钥，设计假凭据、日志脱敏、撤销和泄露应对流程。
前置知识：AM-07-01, AM-02-03。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
凭据用于证明身份/授权；密钥是密码学材料；令牌常是持有者可用的秘密。环境变量避免把值写入源文件，但仍可能进入子进程、诊断或日志，不等于秘密保险箱。

## 3. 底层运作原理
客户端取得受控凭据后向服务认证；服务按发行方、受众、范围和时效做授权。泄露时先撤销/轮换，再调查使用范围和日志。删除文件不能证明 Git 历史或缓存已清除。

## 4. 主流工具及技术方案比较
比较交互式登录、短时工作负载身份、本机秘密存储、环境变量的前提和残余暴露。GitHub secret scanning/push protection 只覆盖其支持的类型和配置，不替代人工检查。
比较限于官方规范和文件资料；本课没有运行性能比较。

## 5. 贴合学习者需求的应用案例
只用字符串 SYNTHETIC_TOKEN_NOT_A_CREDENTIAL 演示日志规则；不申请、不粘贴任何真实令牌。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
认证说明主体是谁，授权说明主体能做什么。秘密生命周期包括生成、受限存储、短时分发、使用、审计、轮换、撤销和销毁。记录秘密所有者、用途、范围、期限和撤销联系人；日志只保留非敏感状态。GitHub secret scanning/push protection 对支持模式和仓库设置有覆盖限制。
## 7. 回家实践｜实操步骤
### 环境和安全边界
仅使用 SYNTHETIC_TOKEN_NOT_A_CREDENTIAL 假值；不申请、粘贴或查询真实凭据，不修改仓库设置。

### 操作步骤
1. 输入：带假值的本地配置片段。2. 圈出不得提交/不得记入日志的字段。3. 把日志改为仅输出 present=true/false、来源标识和非敏感错误类别。4. 写泄露流程：停止传播、发行方撤销/轮换、调查使用范围及历史、更新依赖、复核。5. 检查点：日志没有凭据值。失败分支：若遇真实值或无法判断真伪，停止复制并通知所有者，按真秘密处理。预期产物：脱敏日志样例和处置清单，无凭据操作。

### 清理与回退
删除假值草稿；没有创建或轮换真实凭据。
## 8. 常见错误及解决方案
错误例：环境变量视为保险箱（→考虑进程/诊断暴露）；只删当前文件（→撤销并查历史）；扫描无告警即安全（→核对覆盖模式和限制）。
- 未执行的练习不得从 not-run 改成 executed-pass；状态以证据日志为准。
## 9. 课后练习、参考答案与验收标准
提交配置示意、脱敏日志与泄露响应流程。答案不得包含值，须写明权限范围/期限和撤销责任。
参考答案要点：提交配置示意、脱敏日志与泄露响应流程。答案不得包含值，须写明权限范围/期限和撤销责任。  
最低验收：产物包含明确输入、权限/边界、证据状态和限制；不得填写虚构实测结果。课程内容审查不改变实践证据状态。

## 10. 知识延伸及跨领域应用
连接 AM-02-04 与 AM-08-03。产品资格及秘密存储策略要在实际账户/平台复核。
## 11. 官方参考资料、版本及核实日期
- [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf), AI 100-1 (2023)；[NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf), AI 600-1 (2024)。
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/) 与 [OWASP GenAI Security Project](https://genai.owasp.org/)；动态网页，版本以页面当前发布为准。
- [Microsoft Learn: Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-overview)；动态文档，版本 not-stated。
- [GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)；动态文档，版本 not-stated。
- 本课直接来源于上述官方规范/产品文档；核实日 2026-12-08（Asia/Shanghai）。不代表已执行或认证；2027 正式学习前重查动态页面和账户资格。

### 实验与证据记录
- 检查项：AM-07-03 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
