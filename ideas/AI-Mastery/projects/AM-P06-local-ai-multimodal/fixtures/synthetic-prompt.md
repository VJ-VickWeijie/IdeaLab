# SYN-P06-PROMPT-001｜纯合成提示词

## 正向 prompt（计划文本；未提交模型）

> A clean flat editorial illustration of a fictional blank shop receipt on a pale blue desk, simple geometric shapes, two small abstract item icons, clear margins, soft even light, no logo, no person, no readable text, no barcode, no QR code, no watermark. Square composition.

## 负向 prompt（可选；尚未选择模型）

> real brand logos, identifiable people, readable personal information, phone number, address, bank card, QR code, barcode, watermark, photographic receipt, legible text

## 使用说明

- 文字为人工编写的合成 prompt，基于 [`synthetic-ticket.json`](synthetic-ticket.json) 的虚构票据概念；它不包含票据上的真实交易信息。
- 该 prompt 故意要求 `no readable text`。本练习不以生成准确票据数字为目标，避免把生成图当账单/凭证。文字渲染正确性不作为图像生成真实性证明。
- Prompt 风格与负向提示词只是计划输入；未交给模型、未生成任何图片。
- 若模型 policy/license 对某些概念限制更严格，以模型条款和用户安全边界为准；不通过改写提示绕过限制。

