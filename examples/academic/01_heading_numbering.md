---
rule: heading-numbering
category: academic
type: check
difficulty: intermediate
description: 学术论文标题编号验证
tags: [academic, heading, check, ieee, acm, apa]
---

# Heading Numbering 规则示例

## 规则说明

`heading-numbering` 规则验证学术论文中的标题编号格式是否符合规范。这是一个检查规则，支持 IEEE、ACM 和 APA 三种格式。

## 输入示例 (IEEE 格式)

```markdown
# Research Paper Title

## I. Introduction

### A. Background

### B. Related Work

## II. Methodology

## III. Experiments

### A. Setup

## IV. Results

## V. Conclusion
```

## 检查结果（格式错误示例）

```markdown
# ❌ 错误的编号格式

## 1. Introduction          # 应该是罗马数字
## II Methodology           # 缺少点号
### 1. Background           # 应该是大写字母
### B Related Work         # 缺少点号

## ⚠️ 检查结果
Line 3: Invalid IEEE heading format: "## 1. Introduction"
Line 4: Invalid IEEE heading format: "## II Methodology"
Line 5: Invalid IEEE heading format: "### 1. Background"
Line 6: Invalid IEEE heading format: "### B Related Work"
```

## 使用方法

### CLI

```bash
# IEEE 格式检查
markdown-formatter format paper.md --preset ieee

# ACM 格式检查
markdown-formatter format paper.md --preset acm

# APA 格式检查
markdown-formatter format paper.md --preset apa

# 自定义格式
markdown-formatter format paper.md --citation-style ieee
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# IEEE 格式
result = engine.format(
    content,
    enabled_rules=["heading-numbering"],
    citation_style="ieee"
)

# ACM 格式
result = engine.format(
    content,
    enabled_rules=["heading-numbering"],
    citation_style="acm"
)

# APA 格式
result = engine.format(
    content,
    enabled_rules=["heading-numbering"],
    citation_style="apa"
)
```

## 不同格式的标题编号规则

### IEEE 格式

```markdown
# Paper Title (无编号)

## I. First Level
### A. Second Level
#### 1) Third Level
##### a) Fourth Level

## II. First Level
### A. Second Level
### B. Second Level
```

**规则说明：**
- 一级标题：罗马数字 + 点号（`I.` `II.` `III.`）
- 二级标题：大写字母 + 点号（`A.` `B.` `C.`）
- 三级标题：数字 + 右括号（`1)` `2)` `3)`）
- 四级标题：小写字母 + 右括号（`a)` `b)` `c)`）

### ACM 格式

```markdown
# Paper Title (无编号)

## 1. First Level
### 1.1. Second Level
#### 1.1.1. Third Level

## 2. First Level
### 2.1. Second Level
```

**规则说明：**
- 一级标题：数字 + 点号（`1.` `2.` `3.`）
- 二级标题：数字.数字 + 点号（`1.1.` `2.1.`）
- 三级标题：数字.数字.数字 + 点号（`1.1.1.`）

### APA 格式

```markdown
# Paper Title (无编号)

## 1. First Level
### 1.1 Second Level (无点号)
#### 1.1.1 Third Level

## 2. First Level
### 2.1 Second Level
```

**规则说明：**
- 一级标题：数字 + 点号（`1.` `2.` `3.`）
- 二级标题：数字.数字 + 空格（无点号）（`1.1` `2.1`）
- 三级标题：数字.数字.数字 + 点号（`1.1.1.`）

## 预设配置

| 预设 | citation_style | 说明 |
|------|---------------|------|
| standard | - | 不启用 |
| documentation | - | 不启用 |
| **ieee** | **ieee** | IEEE 论文格式 |
| **acm** | **acm** | ACM 论文格式 |
| **apa** | **apa** | APA 论文格式 |

## 相关规则

- [figure-caption-format](../academic/02_figure_caption.md) - 图表标题格式
- [citation-format](../academic/04_citation_format_ieee.md) - 引用格式
- [ieee-paper](../academic/10_ieee_paper.md) - IEEE 完整论文示例

## 注意事项

- **仅检查，不修改**: 这是一个检查规则
- **层级一致性**: 标题编号应该连续且符合层级
- **跳号检查**: 检测编号跳跃（如 I, III 缺少 II）
- **格式严格性**: 每种格式都有特定的标点符号要求

## 技术细节

- **规则ID**: `heading-numbering`
- **类别**: `RuleCategory.ACADEMIC`
- **默认启用**: 是（在 ieee/acm/apa 预设中）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.ERROR`
- **配置选项**: `citation_style` (ieee/acm/apa)

## 完整示例

### IEEE 格式论文

```markdown
# Deep Learning for Natural Language Processing

## I. Introduction

### A. Background

Natural language processing (NLP) has evolved significantly...

### B. Motivation

The motivation for this research...

## II. Related Work

### A. Traditional Methods

#### 1) Rule-based Systems
#### 2) Statistical Models

### B. Deep Learning Approaches

## III. Methodology

## IV. Experiments

### A. Dataset

### B. Evaluation Metrics

## V. Results

## VI. Conclusion
```

### ACM 格式论文

```markdown
# Deep Learning for Natural Language Processing

## 1. Introduction

### 1.1. Background

Natural language processing (NLP) has evolved...

### 1.2. Motivation

## 2. Related Work

### 2.1. Traditional Methods

#### 2.1.1. Rule-based Systems
#### 2.1.2. Statistical Models

### 2.2. Deep Learning Approaches

## 3. Methodology

## 4. Experiments

### 4.1. Dataset
### 4.2. Evaluation Metrics

## 5. Results

## 6. Conclusion
```

### APA 格式论文

```markdown
# Deep Learning for Natural Language Processing

## 1. Introduction

### 1.1 Background

Natural language processing (NLP) has evolved...

### 1.2 Motivation

## 2. Related Work

### 2.1 Traditional Methods

#### 2.1.1 Rule-based Systems

## 3. Methodology

## 4. Experiments

### 4.1 Dataset
### 4.2 Evaluation Metrics

## 5. Results

## 6. Conclusion
```

## 验证检查表

### IEEE 格式

- [ ] 一级标题：罗马数字 + 点号（`I.` `II.`）
- [ ] 二级标题：大写字母 + 点号（`A.` `B.`）
- [ ] 三级标题：数字 + 右括号（`1)` `2)`）
- [ ] 四级标题：小写字母 + 右括号（`a)` `b)`）
- [ ] 编号连续，无跳号

### ACM 格式

- [ ] 一级标题：数字 + 点号（`1.` `2.`）
- [ ] 二级标题：数字.数字 + 点号（`1.1.` `2.1.`）
- [ ] 三级标题：数字.数字.数字 + 点号（`1.1.1.`）
- [ ] 编号连续，层级正确

### APA 格式

- [ ] 一级标题：数字 + 点号（`1.` `2.`）
- [ ] 二级标题：数字.数字（无点号）（`1.1` `2.1`）
- [ ] 三级标题：数字.数字.数字 + 点号（`1.1.1.`）
- [ ] 编号连续，格式一致

## 常见错误

### 错误 1: 标点符号错误

```markdown
# ❌ IEEE 格式错误
## I Introduction       # 缺少点号
### A. Background       # 格式正确
#### 1) Setup           # 格式正确

# ✅ 正确
## I. Introduction
### A. Background
#### 1) Setup
```

### 错误 2: 编号不连续

```markdown
# ❌ 编号跳跃
## I. Introduction
## III. Methodology      # 跳过了 II

# ✅ 正确
## I. Introduction
## II. Related Work
## III. Methodology
```

### 错误 3: 层级混乱

```markdown
# ❌ 层级错误
## I. Introduction
### 1. Background       # IEEE 应该用 A. 而不是 1.
#### A) Detail           # 应该用 1) 而不是 A)

# ✅ 正确
## I. Introduction
### A. Background
#### 1) Detail
```

## 工作流程

```bash
# 1. 检查 IEEE 格式
markdown-formatter format paper.md --check --citation-style ieee

# 2. 查看详细报告
markdown-formatter format paper.md --check --format markdown

# 3. 修复错误（手动）

# 4. 再次检查
markdown-formatter format paper.md --check --citation-style ieee
```
