---
name: design-doc
description: 将指定功能的有效 ADR 汇总为结构化技术设计文档。
disable-model-invocation: true
---

# Design Doc

**汇而不决**：只汇总既有 ADR，新产生的架构问题记入未决章节交由用户裁决。

## 流程

1. **收集输入**：确定目标功能范围，读取 `docs/adr/` 中与该功能相关的有效 ADR（排除明确标记为 Draft / Deprecated / Superseded 的条目），并按 `GLOSSARY-MAP.md` 或 `GLOSSARY.md` 加载对应术语表（若存在）。
   - **完成标准**：已列齐目标功能的全部有效 ADR；若无匹配 ADR，立即停止并告知用户。

2. **按模板成稿**：严格按 [TEMPLATE.md](TEMPLATE.md) 的章节编号、标题顺序与格式约束生成文档；若仓库已有设计目录（如 `docs/superpowers/specs/`）则输出到该目录，否则输出到 `docs/`，命名为 `<功能名>-技术设计.md`。
   - **完成标准**：文档已写入，每个关键技术选型/架构决策均标注来源 ADR 编号；若 ADR 间存在矛盾（**冲突即停**），在风险与未决问题章节显式列出矛盾双方，保持原样待用户裁决。

3. **交付评审**：输出文档路径、引用的 ADR 编号清单及未决问题摘要并停止，等待用户评审确认。
