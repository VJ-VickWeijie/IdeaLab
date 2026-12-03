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

## 修订提交与复验证据

| ID | 修订提交 SHA | 最终文章 blob SHA | 复验角色 / 日期 | 结果 |
|---|---|---|---|---|
| SEC-01 | `217799c7f73edc5bbe66043f3b104bcce7eb1c07` | `45a1fe40511be655f57c4a5512e302de4d9e3f25` | 技术、交付（2026-12-03） | OWASP 2026 引用准确，原控制无回退 |
| SEC-02 | `1fea50b16413ed1f89da532c5c855b212bae2858` | `fe563754f0f369707c72d358eb74a0ce93c56937` | 技术、交付（2026-12-03） | OWASP 2026 引用准确，数据治理仍完整 |
| SEC-03 | `cbe5f85f14c90c206b95d620d5fe0576d90fd6a1` | `b8bbc6fb2fe5da159b2c57d05e61b28d7fc36eb3` | 技术、交付（2026-12-03） | NIST 5.2.0/AC-6 与 OWASP 2026 标注准确 |
| SEC-04 | `c89d274e5914af2a0e5eff259fde159bf2470764` | `5de990a3462e917c06cc4f96f0dafa7984edbc75` | 技术、交付（2026-12-03） | OWASP 2026 引用准确，安全边界无回退 |
| SEC-05 | `94ac497c2012983a50ce894bd35cc4677f616ebd` | `8f3b22c92f877d867234539f770fe92f3884af4d` | 技术、交付、学习者（2026-12-03） | OWASP 2026 引用准确；JSON 围栏提升可读性，字段未变 |
| SEC-06 | `418ef17d9f385010a4068eb86468b710bd7c317f` | `32baae93564f5eb2904827214b24899aa85ff259` | 技术、交付（2026-12-03） | Evals 退役入口已换为当前评测最佳实践；OWASP 2026 引用准确 |
| SEC-07 | `dadbb4bcb8280bc07908596f6ac5ca8dd95480b7` | `f2d26fc8c2a72736f2c881c8d18b822bcfea1b90` | 技术、交付、学习者（2026-12-03） | 当前 OpenAI/Microsoft 来源有效；新增 CI 练习、答案和教学目标一致 |
| SEC-08 | — | `89797001f4e1806dafd9b69af50ee08767d1c7a0` | 首轮学习者、交付、技术（2026-12-03） | 三方通过，无修订需求 |
| SEC-09 | — | `1ca6146baa0849344835ea6445657c6f3c5255e7` | 首轮学习者、交付、技术（2026-12-03） | 三方通过，无修订需求 |
| SEC-10 | `ab1a8c28f85dec8944e811f6c0d2a13733222b91` | `e926808fd5e405f0cea8e595c1cb89a74b125f13` | 技术、交付（2026-12-03） | Evals 来源已更新；单位节省成本名称符合公式 |

- 所有改动文章已从当前工作分支回读确认；每篇文章分别提交。
- 交付角色将 SEC-06/07/10 过时 Evals 链接评为 Minor，技术和学习者评为 Suggestion；严重度分歧保留在首轮意见表。处理按来源可用性要求替换了旧链接，不以投票裁决。
- 交付角色另提出 SEC-01～05 的 OWASP 2025 分类链接版本建议；对应 2026 官方页面已核对并替换。技术/学习者未报告其他冲突。
- 学习者对 SEC-07 的 CI 练习及 SEC-05 的 JSON 围栏完成教学复验；技术/交付复验来源及安全边界。SEC-08/09 未修改，首轮三方均通过。

## 未解决问题与残余风险

- 未解决的 Blocker、Major、Minor 或 Suggestion：0。
- 评测阈值、法规适用、数据分级和安全责任仍需各组织结合业务、司法辖区、产品版本及自身威胁模型确认；正文未代替这些项目决策。
- 红队案例和验证流程是教学设计，未实际执行任何安全测试。文中代码/命令未运行，也未接入外部系统。
- OpenAI 评测页面、OWASP 分类、NIST 控制目录、Microsoft Foundry SDK 等均可能演进；本组记录已标明审查日期和当前版本，后续使用须核对官方更新。
- SEC-01～10 的首轮逐篇意见、修订提交和非作者角色复验证据已保存，可计入独立审查完成数。

