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
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: Microsoft threat modeling tools
    url: https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool
    source_version: "动态 Microsoft Learn 文档，not-stated"
    checked_on: 2026-12-08
    source_type: official
  - title: NIST AI RMF 1.0
    url: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf
    source_version: "AI 100-1 (2023)"
    checked_on: 2026-12-08
    source_type: official
  - title: NIST Generative AI Profile
    url: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf
    source_version: "AI 600-1 (2024)"
    checked_on: 2026-12-08
    source_type: official
---

# AM-07-08｜风险分级与发布验收

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：SAFE, RESOURCE, TASK。前置：[AM-07-01](AM-07-01-least-privilege-capability-inventory.md), [AM-07-02](AM-07-02-windows-sandbox-safe-lab.md), [AM-07-03](AM-07-03-secrets-tokens-authentication.md), [AM-07-04](AM-07-04-prompt-injection-untrusted-content.md), [AM-07-05](AM-07-05-data-boundaries-sap-synthetic.md), [AM-07-06](AM-07-06-api-cloud-local-costs.md), [AM-07-07](AM-07-07-quality-speed-cost-evaluation.md)。

## 1. 学习目标与前置知识
按影响、可逆性和证据强度为模拟变更分级，定义人审、阻断、回滚与复验条件。
前置知识：[AM-07-01](AM-07-01-least-privilege-capability-inventory.md), [AM-07-02](AM-07-02-windows-sandbox-safe-lab.md), [AM-07-03](AM-07-03-secrets-tokens-authentication.md), [AM-07-04](AM-07-04-prompt-injection-untrusted-content.md), [AM-07-05](AM-07-05-data-boundaries-sap-synthetic.md), [AM-07-06](AM-07-06-api-cloud-local-costs.md), [AM-07-07](AM-07-07-quality-speed-cost-evaluation.md)。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
风险等级用于优先排序，并非精确概率。验收标准须连接可观察证据和未覆盖风险。

## 3. 底层运作原理
变更按数据、权限、影响、可逆性和证据检查；经授权批准后才可在受控环境验证。未知来源、敏感资料、费用、生产连接和无回滚属于停止条件。NIST AI RMF 是治理思考框架，本课不声称组织合规。
## 4. 主流工具及技术方案比较
风险矩阵便于排序但不能精确预测；定性评级易解释但需规则一致；硬阻断清单清楚且不可被低分覆盖。
## 5. 贴合学习者需求的应用案例
未来 AM-P08 涉及家庭 PC/NAS/GitHub/AI 服务。未知 NAS 型号/UGOS 时不假定功能；不启用公网入口、生产连接或自动部署。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
风险矩阵用于排序，不是精准概率。验收应同时检查数据、权限、影响、可逆性、来源证据、审批和回滚。硬性阻断如敏感资料、未授权费用、生产操作和未经批准的外部写入不能被低风险分抵消。
## 7. 回家实践｜实操步骤
### 环境和安全边界
使用虚构的 AI 摘要同步家庭 NAS 场景；不配置服务、网络端口、账户或生产连接。

### 操作步骤
1. 输入：NAS 型号/系统版本、数据分类或恢复状态未知的假设。
   - 预期：未知项明确列入风险登记。
   - 失败处理：不得假设某 SKU/UGOS 能力；维持 HOLD。
2. 列资产、主体、权限、网络、副作用、影响、证据和责任人。
   - 预期：每条风险均有可追溯依据。
   - 失败处理：遇企业数据、未授权费用或生产依赖即停止并请所有者决定。
3. 写阻断条件、批准点、回滚步骤及复验标准。
   - 预期：回滚明确数据/动作/负责人；未演练仍 not-run。
   - 恢复：恢复证据或平台条件未知时保持 HOLD，不声称发布。
4. 产出风险登记表和门控清单。
   - 预期：纸面设计，不是发布结果。

### 清理与回退
没有系统变更；只保留合成设计文档。
## 8. 常见错误及解决方案
错误例：低风险分覆盖硬阻断（→单列红线）；回滚只写恢复备份（→列责任人/数据/验证）；没复验仍标接受（→维持 HOLD）。
- 未执行的练习不得从 not-run 改成 executed-pass；状态以证据日志为准。
## 9. 课后练习、参考答案与验收标准
练习：对合成的 AI 摘要同步 NAS 方案提交风险登记、阻断条件和回滚责任。

<details><summary>展开参考答案</summary>

答案：设备版本、数据分类、权限和恢复证据未知时 HOLD；先做合成纸面设计，不声称部署。

</details>

**最低验收：** 产物可复核、来源和状态明确，不得填写未运行结果。
## 10. 知识延伸及跨领域应用
为 [AM-08-08](../08-ai-system-integration/AM-08-08-personal-ai-system-capstone.md) 提供风险验收框架。实际部署、生产操作和公网暴露不在授权内。
## 11. 官方参考资料、版本及核实日期
- [Microsoft threat modeling tools](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool)；动态 Microsoft Learn 文档，not-stated。
- [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)；AI 100-1 (2023)。
- [NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)；AI 600-1 (2024)。

Microsoft SDL 与 NIST AI RMF 用作风险分析框架参考；本课没有进行正式组织合规评估。
核实日：2026-12-08（Asia/Shanghai）。动态来源在 2027 正式学习前重查；官方资料不证明账户资格或实际执行结果。
### 实验与证据记录
- 检查项：AM-07-08 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
