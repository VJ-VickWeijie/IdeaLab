# LLM-02｜Transformer 与 Attention

> 前置：向量、矩阵乘法、概率分布与 LLM-01 Token。本文以概念解释为主，不要求手推训练代码。

## 学习目标
能说明 Transformer 如何用注意力混合上下文信息，区分 self-attention、cross-attention 和 causal mask，理解编码器/解码器与 decoder-only LLM 的关系，并识别“注意力像人类理解”这类错误类比。

## 1. 从 token 到向量
文本先由 tokenizer 转为 token ID，再通过 embedding 映射为向量。模型需要位置或顺序信息，因为仅看 token 集合无法区分顺序。Transformer 层通常组合注意力、前馈网络、残差连接和归一化，逐层形成上下文相关表示。具体模型在归一化位置、位置编码和注意力变体上可能不同。

## 2. Self-attention 的直觉
输入中每个位置产生 Query、Key、Value 向量。Query 与各 Key 的相似度形成权重，归一化后对 Values 加权汇总。简化公式为 Attention(Q,K,V)=softmax(QKᵀ/√dₖ)V。除以维度平方根用于控制点积尺度，避免 softmax 过度饱和。该操作让位置根据当前表示从其他位置聚合信息，但权重不等于人类可读的因果解释。

多头注意力使用多个投影子空间并行计算，再合并表示。它增加可表达关系的方式，不保证每个头都对应稳定、可解释的语言概念。前馈子层对每个位置进行非线性变换；残差和归一化帮助深层网络优化。Transformer 不只是 attention。

## 3. Mask 与架构类型
- Encoder self-attention 通常允许关注输入序列多个位置，适合双向表示任务。
- Decoder causal self-attention 屏蔽未来位置，确保生成第 t 个 token 时不能读取 t 之后的目标 token。
- Cross-attention 让一个序列查询另一序列表示，经典 encoder-decoder 翻译架构使用它。
- Decoder-only LLM 通过 causal attention 逐 token 预测后续内容；训练时可并行计算已知序列位置，推理生成仍按 token 逐步推进。

Padding mask 用于忽略补齐位置，causal mask 用于限制未来位置，两者目的不同。实现中 mask 的形状和语义需遵循框架约定，否则模型会看到不该看到的输入或丢失有效上下文。

## 4. 位置表示与上下文限制
原始注意力本身对排列不敏感，模型需额外注入位置/顺序信息。常见位置编码及其扩展方式各有上下文长度和泛化特性；不同模型不能简单互换。增加窗口长度也不必然让模型可靠使用远处信息，训练分布、注意力机制、计算成本和数据质量都会影响长上下文表现。

标准全注意力随序列长度增长的计算/显存成本显著增加，具体优化方案包含缓存、稀疏/分块等变体。不同推理引擎和模型版本实际性能需测量，不应只依据理论复杂度推断 SLA。

## 5. 业务视角：为何与 FDE 有关
理解架构有助于判断能力边界：模型根据上下文预测 token，不是数据库或规则引擎。它可能生成貌似合理但错误的文本；需要 RAG 或工具调用提供证据与数据，并通过权限检查、输出校验和评测控制风险。Attention 不自动产生事实核验、业务授权或记忆。

## 6. 常见误解
- “attention 权重大就代表模型解释”：权重不是可靠的人类因果解释。
- “Transformer 一次并行生成所有答案”：训练可并行处理已知 token，标准自回归解码逐步生成。
- “窗口大就一定记住全文”：上下文容量不等于有效检索或忠实使用。
- “只有注意力层”：前馈、残差、归一化、位置表示等共同组成网络。
- “mask 相同”：padding mask 和 causal mask 约束不同。

## 7. 练习与答案
练习：聊天模型生成回答时为何不能看到答案未来 token？工具 schema、系统消息和历史是否也会影响计算？
答案：自回归训练/推理使用 causal mask，位置只能基于当前及之前 token 预测下一个 token，避免泄露目标未来。系统/用户消息、工具定义、对话历史会以模型特定模板转成输入序列并消耗上下文；权限语义仍需应用程序保障，模型看到指令不等于后端已执行授权。

## 验收标准
- 能复述 Q/K/V 加权汇总的基本过程与缩放注意力公式。
- 能区分 self-attention、cross-attention、causal 与 padding mask。
- 能解释位置表示、训练并行和逐 token 解码的区别。
- 不把注意力类比成理解、事实核验或权限控制。

## 参考资料
- Vaswani et al., Attention Is All You Need：https://arxiv.org/abs/1706.03762
- Google Research 论文页：https://research.google/pubs/attention-is-all-you-need/
- 示例公式为教学性简化；实际模型可能采用不同注意力和位置编码变体。
