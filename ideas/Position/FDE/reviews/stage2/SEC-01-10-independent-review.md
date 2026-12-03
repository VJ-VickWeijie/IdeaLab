# SEC-01～10 独立审查、修订与复验记录

- 审查日期：2026-12-03
- 分支：`fde-kb-v1-stage2-review-20261203`
- 首轮审查者：学习者/编辑、资深 FDE/交付、AI/软件/安全；三方首轮独立完成，互未查看其他角色结论。
- 正文范围：SEC-01～10；首轮均只读，未运行代码、命令、红队或评测。
- 严重度：沿用 Blocker、Major、Minor、Suggestion。
- 首轮结论：未发现 Blocker/Major；若干来源版本、练习闭环和术语建议，决定在首轮记录提交后统一修订。

## 逐篇独立结论

| ID | 原文 blob SHA | 学习者/编辑 | FDE/交付 | 技术/安全 |
|---|---|---|---|---|
| SEC-01 | `1df21f6fdc3e7c5aab2b359d48dca3f38a88f06c` | 通过 | 通过；OWASP 来源版本 Suggestion | 通过 |
| SEC-02 | `3413259f2d969fd178adf6c824fbc5a825839db9` | 通过 | 通过；OWASP 来源版本 Suggestion | 通过 |
| SEC-03 | `dfde37fad872a1d1bb3997c5bbfda27af6587f19` | 通过 | 通过；NIST 更新页及 OWASP 版本 Suggestion | 通过 |
| SEC-04 | `0d4ea0f4d0d3195357c54967b92dd76a38297ad9` | 通过 | 通过；OWASP 来源版本 Suggestion | 通过 |
| SEC-05 | `0bec079795121695af3a814797f1b986a68ec8b6` | 通过；JSON 代码围栏 Suggestion | 通过；OWASP 来源版本 Suggestion | 通过 |
| SEC-06 | `c60b7ab76cdd8bcb75300c12b1ea9f61c33b616f` | 通过；Evals 来源 Suggestion | 通过；Evals 来源 Minor | 通过；Evals 来源 Suggestion |
| SEC-07 | `588713d4373f40d12488625e5c6716a9be1a60fa` | 通过；CI 练习闭环与 Evals 链接 Suggestion | 通过；Evals 来源 Minor | 通过；Evals 来源及 Azure SDK 版本标签 Suggestion |
| SEC-08 | `89797001f4e1806dafd9b69af50ee08767d1c7a0` | 通过 | 通过 | 通过 |
| SEC-09 | `1ca6146baa0849344835ea6445657c6f3c5255e7` | 通过 | 通过 | 通过 |
| SEC-10 | `419834cc06ffdd5ccd54382b0256dd7d6a5a366a` | 通过 | 通过；成本指标术语 Suggestion | 通过；Evals 来源 Suggestion |

## 发现与处理决定

1. **SEC-01～05｜Suggestion｜OWASP GenAI Top 10 版本**  
   交付角色指出通用 OWASP LLM Top 10 链接目前指向 2025 版，审查日已有 2026 版。文章用它作为威胁分类参考，不依赖旧分类得出安全结论。处理：将链接标注为明确的 2026 当前版，并保留需要时查历史版本的提示。涉及 SEC-01、02、03、04、05。  
   核源：[OWASP LLM Top 10 2025](https://genai.owasp.org/llm-top-10/)、[OWASP LLM Top 10 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/)。

2. **SEC-03｜Suggestion｜NIST SP 800-53 页面更新**  
   交付角色指出 AC-6 最小权限所引 NIST 页面可能没有显示后续控制目录更新。处理决定是保留控制编号和原则，同时核对并链接 NIST 当前正式出版页；本条不声称 AC-6 原理已改变。核源：[NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)。

3. **SEC-06、SEC-07、SEC-10｜Minor（交付）/Suggestion（技术/学习者）｜OpenAI Evals 旧链接**  
   交付角色认为链接标签将读者引向已退役产品属于 Minor；技术和学习者角色认为文章正文不依赖该平台，属于来源 Suggestion。主审核对官方页面确认，截至 2026-12-03，OpenAI Evals API/dashboard 于 2026-11-30 关闭，旧链接已导向迁移说明。严重度差异保留，不以投票裁决；处理按 Minor 的可用来源准确度要求执行：替换成当前通用评测最佳实践，必要时另注历史产品迁移页。核源：[OpenAI Evals 迁移说明](https://developers.openai.com/api/docs/guides/evals)、[OpenAI Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)、[API deprecations](https://developers.openai.com/api/docs/deprecations)。

4. **SEC-07｜Suggestion｜统计学习目标与练习闭环**  
   学习者指出目标含“解释误差与置信区间”，正文/验收提到区间和不确定性，但原练习只算 precision、recall、accuracy。处理：增加一题读取成对评测差值的置信区间、解释区间含零的含义，并保留“不据此单独作上线决定”边界。原练习计算核对正确：TP=8、FN=2、FP=9、TN=81；precision≈47.1%、recall=80%、accuracy=89%。

5. **SEC-07｜Suggestion｜Microsoft Azure SDK 文档版本标签**  
   技术角色核对后发现原 Azure AI Studio 文档重定向至 Foundry classic 文档，可能被理解为当前接口。处理：改链并标明当前 Microsoft Foundry 云端评测文档。核源：[Microsoft Foundry cloud evaluation](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/cloud-evaluation)。

6. **SEC-05｜Suggestion｜JSON 示例格式**  
   学习者发现案例中的 JSON 片段未用围栏，可能被 Markdown 渲染为普通段落。处理：加 JSON 代码围栏；不改变示例语义。

7. **SEC-10｜Suggestion｜成本指标名称**  
   交付角色指出“每单位业务节省 = 总拥有成本 / 经验证的节省量”名称可误读；公式表示的是“每单位经验证节省对应成本”。处理：改为准确的成本/节省量名称并保留公式及括号示例。

## 逐篇通过依据

- **SEC-01｜威胁建模：**范围、资产、数据流、威胁、风险排序和可验证控制有完整教学链；练习要求资产、信任边界、威胁情境及控制证据，验收对应。未声称生产安全评估。
- **SEC-02｜数据分类与脱敏：**覆盖原始与派生数据、用途/授权、embedding、缓存、日志、评测副本及删除传播；没有把脱敏等同匿名化，也没有擅自作法律结论。
- **SEC-03｜最小权限：**身份、资源、动作、环境逐层约束，模型/客户端字段不可提升权限；SAP 只读需真实接口与授权证明；权限服务失败关闭。
- **SEC-04｜提示注入与工具滥用：**直接/间接攻击与防御层次清楚；不夸大提示词或检测器，将服务端授权、工具收窄、参数和出站网络边界作为控制。
- **SEC-05｜输出校验：**区分语法、结构、语义、授权、事实、呈现和执行检查；模型建议不代表审批，执行端再次校验。
- **SEC-06｜评测数据集：**开发/验证/保留/回归集、覆盖、标注、防泄漏和访问治理区分清楚；练习类别及可观察判定与验收一致。
- **SEC-07｜指标与统计：**定义有分子/分母、窗口、阈值与负责人；指标计算和不确定性、分层、相关性说明通过技术复核。练习闭环需按上项补齐。
- **SEC-08｜人工评审：**审批不能代替访问控制；对象、参数、版本绑定，执行时复核；拒绝、升级、职责分离与队列负荷均有覆盖。
- **SEC-09｜红队与回归：**要求书面授权、目标范围、费用/负载限制、停止条件、证据治理和修复复测。案例为假设情境，没有声称实际测试。
- **SEC-10｜成本质量联合验收：**安全硬门槛不被平均分或成本抵消；成本包括失败重试、人工审核和持续运营；决策、风险接受和重验有记录。

## 修订、复验与残余风险

本节在首轮报告提交后填写。每篇修改文章独立提交并回读；由未参与写作的角色复验。无修改文章以首轮多角色独立通过完成。
