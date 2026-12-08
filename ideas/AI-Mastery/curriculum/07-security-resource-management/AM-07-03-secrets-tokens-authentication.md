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
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: OWASP Secrets Management Cheat Sheet
    url: https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html
    source_version: "动态页面，not-stated"
    checked_on: 2026-12-08
    source_type: official
  - title: GitHub secret scanning detection scope
    url: https://docs.github.com/en/code-security/reference/secret-security/secret-scanning-scope
    source_version: "动态 GitHub Docs，not-stated"
    checked_on: 2026-12-08
    source_type: official
---

# AM-07-03｜密钥、令牌与认证材料

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：SAFE, TOOLS。前置：[AM-07-01](AM-07-01-least-privilege-capability-inventory.md), [AM-02-03](../02-tools-operations/AM-02-03-http-rest-api-lifecycle.md)。

## 1. 学习目标与前置知识
区分认证、授权、令牌与密钥，设计假凭据、日志脱敏、撤销和泄露应对流程。
前置知识：[AM-07-01](AM-07-01-least-privilege-capability-inventory.md), [AM-02-03](../02-tools-operations/AM-02-03-http-rest-api-lifecycle.md)。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
凭据用于证明身份/授权；密钥是密码学材料；令牌常是持有者可用的秘密。环境变量避免把值写入源文件，但仍可能进入子进程、诊断或日志，不等于秘密保险箱。

## 3. 底层运作原理
凭据生命周期包括生成、受限存储、短时分发、使用、审计、轮换、撤销和销毁。发生暴露时先阻止继续使用，再由发行方撤销/轮换，调查使用记录、日志和历史副本。删除工作树不能保证清除历史。
## 4. 主流工具及技术方案比较
比较交互登录、短时工作负载身份、秘密存储和环境变量：能力和暴露位置不同；产品选择须按官方文档/账户配置核实。GitHub Secret Scanning 仅覆盖受支持模式，未告警不证明没有秘密。
## 5. 贴合学习者需求的应用案例
只用字符串 SYNTHETIC_TOKEN_NOT_A_CREDENTIAL 演示日志规则；不申请、不粘贴任何真实令牌。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
认证说明主体是谁，授权说明主体能做什么。秘密生命周期包括生成、受限存储、短时分发、使用、审计、轮换、撤销和销毁。记录秘密所有者、用途、范围、期限和撤销联系人；日志只保留非敏感状态。GitHub secret scanning/push protection 对支持模式和仓库设置有覆盖限制。
## 7. 回家实践｜实操步骤
### 环境和安全边界
只使用 SYNTHETIC_TOKEN_NOT_A_CREDENTIAL 假值；不创建、粘贴、查询真实凭据，不修改仓库设置。

### 操作步骤
1. 输入：带明显假值的本地配置文本。
   - 预期：值明确标注为无效教学占位。
   - 失败处理：若发现任何真实或来源不明的值，停止复制并通知所有者。
2. 标出不得提交/不得记日志的字段，把输出改为仅报告存在状态、来源名和非敏感错误类别。
   - 预期：输出样例不含秘密字串。
   - 失败处理：如仍回显字串，删除该输出并重写白名单字段。
3. 写泄露响应：停止传播、由发行方撤销/轮换、调查历史和使用范围、更新依赖并复核。
   - 预期：明确负责人和次序。
   - 恢复：撤销渠道未知时保持 HOLD，不猜测凭据是否安全。

### 清理与回退
删除本地假值草稿；没有创建或轮换真实凭据。
## 8. 常见错误及解决方案
错误例：环境变量视为保险箱（→考虑进程/诊断暴露）；只删当前文件（→撤销并查历史）；扫描无告警即安全（→核对覆盖模式和限制）。
- 未执行的练习不得从 not-run 改成 executed-pass；状态以证据日志为准。
## 9. 课后练习、参考答案与验收标准
练习：为假令牌配置写脱敏日志并列出泄露处置步骤。

<details><summary>展开参考答案</summary>

答案：只输出 present、来源名和非敏感错误；不回显值；发现真值就停止传播、联系发行方撤销、检查历史与依赖。

</details>

**最低验收：** 产物可复核、来源和状态明确，不得填写未运行结果。
## 10. 知识延伸及跨领域应用
连接 [AM-02-04](../02-tools-operations/AM-02-04-json-schema-auth.md) 与 [AM-08-03](../08-ai-system-integration/AM-08-03-network-identity-auth.md)。产品资格及秘密存储策略要在实际账户/平台复核。
## 11. 官方参考资料、版本及核实日期
- [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)；动态页面，not-stated。
- [GitHub secret scanning detection scope](https://docs.github.com/en/code-security/reference/secret-security/secret-scanning-scope)；动态 GitHub Docs，not-stated。

OWASP 于 2026-12-08 页面核查；GitHub 文档注明检测范围和模式限制。没有读取或创建真实凭据。
核实日：2026-12-08（Asia/Shanghai）。动态来源在 2027 正式学习前重查；官方资料不证明账户资格或实际执行结果。
### 实验与证据记录
- 检查项：AM-07-03 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
