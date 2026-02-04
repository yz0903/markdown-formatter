---
rule: abstract-format, keywords-format
category: academic
type: check
difficulty: intermediate
description: 摘要和关键词格式验证
tags: [academic, abstract, keywords, check]
---

# Abstract and Keywords Format 规则示例

## 规则说明

`abstract-format` 和 `keywords-format` 规则验证学术论文的摘要和关键词格式是否符合规范。

## 摘要格式要求

### IEEE 格式

```markdown
## Abstract

This paper presents a novel approach for deep learning based natural
language processing. The proposed method achieves state-of-the-art
performance on multiple benchmarks. Experimental results demonstrate
significant improvements over existing baselines.

**Index Terms**—Machine learning, natural language processing, deep
neural networks, attention mechanism.
```

**格式要求：**
- 二级标题 `## Abstract`
- 摘要内容 150-250 词
- Index Terms 在摘要后
- 关键词用 `**Index Terms**—` 前缀
- 关键词用逗号分隔

### ACM 格式

```markdown
## ABSTRACT

This paper presents a novel approach for deep learning based natural
language processing. The proposed method achieves state-of-the-art
performance on multiple benchmarks. Experimental results demonstrate
significant improvements over existing baselines.

**CCS Concepts** • Computing methodologies → Artificial intelligence;
    Natural language processing; Machine learning.

**Keywords** natural language processing, deep learning, attention
mechanism, neural networks.
```

**格式要求：**
- 二级标题 `## ABSTRACT`（全大写）
- CCS Concepts 和 Keywords
- Keywords 用 `**Keywords**` 前缀

### APA 格式

```markdown

## Abstract

This paper presents a novel approach for deep learning based natural
language processing. The proposed method achieves state-of-the-art
performance on multiple benchmarks. Experimental results demonstrate
significant improvements over existing baselines. The contributions
of this work include a new architecture and training strategy.

**Keywords:** deep learning, natural language processing, attention
mechanism, neural networks, artificial intelligence
```

**格式要求：**
- 二级标题 `## Abstract`
- 单独的关键词段落
- `**Keywords:**` 前缀（注意冒号）
- 关键词用逗号分隔

## 输入示例

```markdown
# Research Paper Title

## Abstract

This paper proposes a novel deep learning framework for natural language
processing tasks. Our approach combines transformer architectures with
new attention mechanisms to achieve better performance. We evaluate on
multiple benchmarks including GLUE and SQuAD.

**Keywords:** deep learning, natural language processing, transformer,
attention mechanism, BERT, GLUE, SQuAD

## I. Introduction

Natural language processing has seen significant advances...
```

## 检查结果

```
✅ Line 3: Valid abstract heading
✅ Abstract is present
✅ Line 9: Valid keywords format
✅ Keywords are present
```

## 使用方法

### CLI

```bash
# IEEE 格式
markdown-formatter format paper.md --preset ieee

# ACM 格式
markdown-formatter format paper.md --preset acm

# APA 格式
markdown-formatter format paper.md --preset apa

# 仅检查摘要和关键词
markdown-formatter format paper.md --check \
  --enable abstract-format \
  --enable keywords-format
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset

engine = FormatEngine()
engine.register_all()

# 使用预设
result = engine.format(content, **get_preset("ieee"))

# 查看检查结果
for issue in result.lint_results:
    if issue.rule_id in ["abstract-format", "keywords-format"]:
        print(f"Line {issue.line}: {issue.message}")
```

## 不同格式对比

| 特性 | IEEE | ACM | APA |
|------|------|-----|-----|
| 标题 | `## Abstract` | `## ABSTRACT` | `## Abstract` |
| 关键词前缀 | `**Index Terms**—` | `**Keywords**` | `**Keywords:**` |
| CCS Concepts | ❌ | ✅ | ❌ |
| 摘要位置 | 引言前 | 引言前 | 标题后 |
| 关键词位置 | 摘要后 | 摘要后 | 摘要后 |

## 预设配置

| 预设 | abstract-format | keywords-format |
|------|----------------|-----------------|
| ieee | ✅ | ✅ |
| acm | ✅ | ✅ |
| apa | ✅ | ✅ |

## 相关规则

- [citation-format](../academic/04_citation_format_ieee.md) - 引用格式
- [heading-numbering](../academic/01_heading_numbering.md) - 标题编号

## 注意事项

- **仅检查，不修改**: 这是检查规则
- **格式一致性**: 使用一致的格式
- **内容长度**: 摘要长度建议 150-250 词
- **关键词数量**: 建议 4-8 个关键词

## 技术细节

- **规则ID**: `abstract-format`, `keywords-format`
- **类别**: `RuleCategory.ACADEMIC`
- **默认启用**: 是（在学术预设中）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.ERROR`

## 完整示例

### IEEE 格式完整论文开头

```markdown
# Deep Learning for Natural Language Processing

## Abstract

This paper presents a novel deep learning framework for natural language
processing tasks. Our approach combines transformer architectures with
new attention mechanisms to achieve better performance on various
benchmarks. We evaluate our method on GLUE, SQuAD, and several other
datasets. Experimental results demonstrate significant improvements
over existing baselines. The contributions of this work include a new
positional encoding scheme and an efficient training strategy.

**Index Terms**—Deep learning, natural language processing, transformer,
attention mechanism, BERT, language modeling.

## I. Introduction

Natural language processing (NLP) has evolved significantly with the
advent of deep learning...
```

### ACM 格式完整论文开头

```markdown
# Deep Learning for Natural Language Processing

## ABSTRACT

This paper presents a novel deep learning framework for natural language
processing tasks. Our approach combines transformer architectures with
new attention mechanisms to achieve better performance. We evaluate on
multiple benchmarks and demonstrate significant improvements.

**CCS Concepts** • Computing methodologies → Artificial intelligence;
    Natural language processing; Machine learning algorithms;
    Neural networks.

**Keywords** natural language processing, deep learning, transformer,
attention mechanism, neural networks, language models.

## 1. Introduction

Natural language processing has evolved significantly...
```

### APA 格式完整论文开头

```markdown
# Deep Learning for Natural Language Processing

## Abstract

This paper presents a novel deep learning framework for natural language
processing tasks. Our approach combines transformer architectures with
new attention mechanisms. The proposed method achieves state-of-the-art
performance on multiple benchmarks including GLUE and SQuAD.
Experimental results demonstrate significant improvements over existing
baselines. This work contributes a new positional encoding scheme and
an efficient training strategy for transformer models.

**Keywords:** deep learning, natural language processing, transformer,
attention mechanism, BERT, language modeling, artificial intelligence,
neural networks


## Introduction

Natural language processing (NLP) has evolved significantly with the
advent of deep learning...
```

## 常见错误

### 错误 1: 缺少摘要或关键词

```markdown
# ❌ 缺少摘要

## I. Introduction
...

# ⚠️ Error: Abstract not found

# ❌ 缺少关键词

## Abstract

This is the abstract...

## I. Introduction
...

# ⚠️ Error: Keywords not found
```

### 错误 2: 格式不正确

```markdown
# ❌ IEEE 格式错误

## abstract        # 应该大写 A
This is the abstract.

**index terms**    # 应该加粗且首字母大写
machine learning

# ✅ 正确

## Abstract
This is the abstract.

**Index Terms**—Machine learning
```

### 错误 3: 摘要过短或过长

```markdown
# ❌ 过短（少于 150 词）

## Abstract

We propose a new method. It works well.

# ⚠️ Warning: Abstract too short (13 words, recommended: 150-250)

# ❌ 过长（超过 400 词）

## Abstract

[400+ words of abstract...]

# ⚠️ Warning: Abstract too long (420 words, recommended: 150-250)
```

## 摘要写作指南

### 结构要素

1. **背景/问题** (1-2 句)
   - 研究领域的背景
   - 要解决的问题

2. **方法** (2-3 句)
   - 提出的方法
   - 技术细节

3. **结果** (2-3 句)
   - 主要发现
   - 性能提升

4. **结论/影响** (1-2 句)
   - 研究贡献
   - 实际意义

### 示例结构

```markdown
## Abstract

[Background] Natural language processing has become increasingly
important in many applications. However, existing methods struggle
with long-range dependencies.

[Method] This paper proposes a novel transformer-based architecture
with a new attention mechanism. Our approach incorporates efficient
positional encoding and multi-head attention.

[Results] Experiments on GLUE and SQuAD benchmarks show that our
method achieves 15% improvement over baselines. Ablation studies
confirm the effectiveness of each component.

[Conclusion] The proposed architecture advances the state-of-the-art
in NLP and can be applied to various sequence modeling tasks.
```

## 关键词选择指南

### 原则

1. **相关性**: 与研究内容直接相关
2. **具体性**: 使用具体术语而非宽泛概念
3. **标准性**: 使用领域标准术语
4. **数量**: 4-8 个关键词

### 示例

```markdown
# ❌ 太宽泛
**Keywords:** computer science, algorithms, data

# ✅ 具体
**Keywords:** deep learning, natural language processing, transformer,
attention mechanism, BERT

# ❌ 太多
**Keywords:** deep, learning, NLP, transformer, attention, BERT, GPT,
model, training, inference, neural, network (12 keywords)

# ✅ 合适数量
**Keywords:** deep learning, natural language processing, transformer,
attention mechanism (4 keywords)
```

## 验证检查表

### 摘要

- [ ] 包含 `## Abstract` 标题
- [ ] 长度在 150-250 词之间
- [ ] 包含问题、方法、结果、结论
- [ ] 无拼写和语法错误
- [ ] 独立完整（不依赖正文）

### 关键词

- [ ] 包含关键词部分
- [ ] 格式符合要求（Index Terms/Keywords）
- [ ] 4-8 个关键词
- [ ] 关键词与内容相关
- [ ] 使用标准术语
- [ ] 按重要性或字母排序

## 最佳实践

1. **最后写摘要**: 完成论文后再写摘要
2. **包含关键信息**: 问题、方法、结果、结论
3. **独立完整**: 摘要应独立于正文
4. **关键词精选**: 选择最具代表性的关键词
5. **格式一致**: 使用一致的格式风格

## 工作流程

```bash
# 1. 检查摘要和关键词格式
markdown-formatter format paper.md --check --preset ieee

# 2. 查看详细报告
markdown-formatter format paper.md --check --format markdown

# 3. 修复格式问题（手动）

# 4. 检查全文格式
markdown-formatter format paper.md --check --preset ieee

# 5. 最终验证
markdown-formatter format paper.md --check --preset ieee
```
