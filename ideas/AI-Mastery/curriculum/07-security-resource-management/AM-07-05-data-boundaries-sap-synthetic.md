---
id: AM-07-05
title: 企业数据边界与 SAP 合成案例
module: "07"
lesson: "05"
prerequisites: [AM-07-01, AM-07-03, AM-07-04]
capability_tags: [SAFE, ABAP]
reading_minutes: 30
practice_minutes: 45
practice_environment: personal-windows
content_status: reviewed
evidence_status: not-run
last_verified: 2026-12-08
sources:
  - title: NIST AI RMF 1.0
    url: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf
    source_version: "AI 100-1 (2023)"
    checked_on: 2026-12-08
    source_type: official
  - title: SAP synthetic shared README
    url: https://github.com/VJ-VickWeijie/IdeaLab/blob/main/ideas/AI-Mastery/projects/sap-abap-synthetic/README.md
    source_version: "IdeaLab main 实时文件"
    checked_on: 2026-12-08
    source_type: project
  - title: SAP synthetic run log
    url: https://github.com/VJ-VickWeijie/IdeaLab/blob/main/ideas/AI-Mastery/projects/sap-abap-synthetic/evidence/run-log.md
    source_version: "IdeaLab main 实时文件"
    checked_on: 2026-12-08
    source_type: project
---

# AM-07-05｜企业数据边界与 SAP 合成案例

> 理论阅读约 30 分钟；个人实操约 45 分钟。能力映射：SAFE, ABAP, KNOW。前置：[AM-07-01](AM-07-01-least-privilege-capability-inventory.md), [AM-07-03](AM-07-03-secrets-tokens-authentication.md), [AM-07-04](AM-07-04-prompt-injection-untrusted-content.md)。

## 1. 学习目标与前置知识
按来源/敏感性/用途分级，解释共享 SAP 样例中静态 lint、参考向量和目标平台验证的证据边界。
前置知识：[AM-07-01](AM-07-01-least-privilege-capability-inventory.md), [AM-07-03](AM-07-03-secrets-tokens-authentication.md), [AM-07-04](AM-07-04-prompt-injection-untrusted-content.md)。无需额外账户；Windows Sandbox 或外部服务仅作来源说明，实际资格需后续核对。

## 2. 基本概念与专业术语
数据分类应由所有者和组织政策定义。公开不等于无许可限制；个人/内部/敏感资料不能因脱敏而自动允许外发。真正合成素材须由教学作者虚构，不能只给真实数据改名。

## 3. 底层运作原理
数据经来源、处理、工具、输出和日志流动，每一跳都要核目的与许可。共享 SAP 素材三层证据为 abaplint 静态检查、Python参考实现/向量、获批 SAP 环境测试；不能互相推导。lock-only 也不是安装或测试。
## 4. 主流工具及技术方案比较
生产样本关联性高但本任务禁止；真正合成样本可控但不代表业务；脱敏资料仍可能重识别或暴露商业规则，未经许可不能用。
## 5. 贴合学习者需求的应用案例
引用共享目录 ../../projects/sap-abap-synthetic/README.md。其 SYN-MAT 标识和教学点数均为虚构；日志明确 Python/abaplint 未运行，SAP 环境需平台验证。
所有教学输入均为作者构造的合成材料；不含企业源码、真实客户数据或凭据。

## 6. 公司阅读｜理论部分
沿数据流标记来源、分类、用途、处理位置、工具、日志与保留期限。共享 SAP 素材分为 abaplint 静态检查、Python 参考实现/向量、获批 SAP 平台验证三层；一层证据不推导另一层通过。lock-only 依赖解析不是安装、lint 或代码测试。
## 7. 回家实践｜实操步骤
### 环境和安全边界
只读共享合成目录的 README、规则、向量和 run-log；不复制企业资料、不安装依赖、不运行程序、不连接 SAP。

### 操作步骤
1. 输入：实时 main 上共享素材 README、evidence/run-log.md、decision table 和 vectors。
   - 预期：仅读取项目作者构造的合成材料。
   - 失败处理：路径不存在时检查当前 main；遇到企业资料立即停止并移除副本。
2. 填数据分类表，并列出 abaplint、Python vectors、SAP 平台三层的状态/可支持/不能支持。
   - 预期：每个结论引用对应日志。
   - 失败处理：证据缺失则标 not-run 或 needs-platform-validation，不推断通过。
3. 将 lock-only 解析单独列为依赖元数据结果，检查矩阵状态与实时日志一致。
   - 预期：产出允许/禁止处理表和证据矩阵。
   - 恢复：如 main 日志更新，使用最新记录重做矩阵；本课不修改共享素材。

### 清理与回退
删除私人笔记副本；不更改共享素材。
## 8. 常见错误及解决方案
错误例：真实业务规则换名后上传（→重新独立构造）；Python 结果推成 ABAP 通过（→分层陈述）；旧日志覆盖 main 新状态（→重读实时文件）。
- 未执行的练习不得从 not-run 改成 executed-pass；状态以证据日志为准。
## 9. 课后练习、参考答案与验收标准
练习：用共享 README/run-log 填数据边界表和三层证据矩阵。

<details><summary>展开参考答案</summary>

答案：按当前 main 记录：abaplint not-run、Python vectors not-run、SAP needs-platform-validation；lock-only 仅依赖元数据解析。

</details>

**最低验收：** 产物可复核、来源和状态明确，不得填写未运行结果。
## 10. 知识延伸及跨领域应用
连接 [AM-04-04](../04-knowledge-data-management/AM-04-04-knowledge-metadata-source-version.md) 和 [AM-08-06](../08-ai-system-integration/AM-08-06-end-to-end-workflow.md)。真实 SAP release/行为需要获批平台验证。
## 11. 官方参考资料、版本及核实日期
- [NIST AI RMF 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)；AI 100-1 (2023)。
- [SAP synthetic shared README](https://github.com/VJ-VickWeijie/IdeaLab/blob/main/ideas/AI-Mastery/projects/sap-abap-synthetic/README.md)；IdeaLab main 实时文件。
- [SAP synthetic run log](https://github.com/VJ-VickWeijie/IdeaLab/blob/main/ideas/AI-Mastery/projects/sap-abap-synthetic/evidence/run-log.md)；IdeaLab main 实时文件。

共享 SAP 文件于 2026-12-08 从实时 main 核查；其内容是项目教学素材，不是 SAP 官方验证。实验未运行。
核实日：2026-12-08（Asia/Shanghai）。动态来源在 2027 正式学习前重查；官方资料不证明账户资格或实际执行结果。
### 实验与证据记录
- 检查项：AM-07-05 课程练习
- 状态：not-run
- 日期：未运行；来源核实日 2026-12-08
- 环境/版本：未运行
- 操作或命令：未执行
- 预期结果：见第 9 节
- 实际结果：未运行
- 证据位置与限制：仅教材静态编写；无目标系统、云服务、SAP、Sandbox 运行证据
