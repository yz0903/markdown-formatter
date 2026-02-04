---
rule: table-caption-format
category: academic
type: check
difficulty: intermediate
description: 表格标题格式验证
tags: [academic, table, check, ieee, acm, apa]
---

# Table Caption Format 规则示例

## 规则说明

`table-caption-format` 规则验证学术论文中的表格标题格式是否符合规范。

## 输入示例

```markdown
# Research Paper

## Experimental Results

| Model | Accuracy | F1-Score |
|-------|----------|----------|
| Baseline | 85.2% | 0.82 |
| Ours | 92.7% | 0.91 |

Table 1: Performance comparison on test dataset.

## Analysis

| Dataset | Size | Source |
|---------|------|--------|
| Train | 10,000 | ImageNet |
| Test | 2,000 | ImageNet |

Table 2: Dataset statistics.
```

## 检查结果

```
✅ Line 10: Valid table caption: "Table 1:"
✅ Line 19: Valid table caption: "Table 2:"
```

## 不同格式的表格标题规范

### IEEE 格式

```markdown
| Header1 | Header2 |
|---------|---------|
| Data1   | Data2   |

Table 1: This is the table caption. Note the colon after the number.
```

**格式规范：**
- 前缀：`Table `（大写 T）
- 编号：数字（`1`, `2`, `3`）
- 分隔：冒号 + 空格（`: `）
- 内容：描述文字，首字母大写
- 示例：`Table 1: Performance metrics`

### ACM 格式

```markdown
| Header1 | Header2 |
|---------|---------|
| Data1   | Data2   |

Table 1. This is the table caption. Note the period after the number.
```

**格式规范：**
- 前缀：`Table `（大写 T）
- 编号：数字（`1`, `2`, `3`）
- 分隔：点号 + 空格（`. `）
- 内容：描述文字，首字母大写
- 示例：`Table 1. Performance metrics`

### APA 格式

```markdown
| Header1 | Header2 |
|---------|---------|
| Data1   | Data2   |

Table 1 This is the table caption. Note no punctuation after number.
```

**格式规范：**
- 前缀：`Table `（大写 T）
- 编号：数字（`1`, `2`, `3`）
- 分隔：单个空格（` `）
- 内容：描述文字，斜体，左对齐
- 示例：`Table 1 *Performance metrics*`

## 使用方法

### CLI

```bash
# IEEE 格式
markdown-formatter format paper.md --preset ieee

# ACM 格式
markdown-formatter format paper.md --preset acm

# APA 格式
markdown-formatter format paper.md --preset apa

# 自定义格式
markdown-formatter format paper.md --table-format "Table 1:"
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

engine = FormatEngine()
register_all_rules(engine)

# 使用预设
result = engine.format(content, **get_preset("ieee"))

# 自定义格式
result = engine.format(
    content,
    enabled_rules=["table-caption-format"],
    table_format="Table 1:"
)
```

## 预设配置

| 预设 | table_format | 说明 |
|------|-------------|------|
| ieee | `Table 1:` | 冒号分隔 |
| acm | `Table 1.` | 点号分隔 |
| apa | `Table 1` | 空格分隔 |

## 相关规则

- [figure-caption-format](../academic/02_figure_caption.md) - 图表标题格式
- [figure-reference](../academic/08_figure_reference.md) - 图表引用检查

## 注意事项

- **仅检查，不修改**: 这是一个检查规则
- **编号顺序**: 检查表格编号是否按顺序
- **格式一致性**: 所有表格应使用相同格式
- **位置**: 表格标题通常在表格上方

## 技术细节

- **规则ID**: `table-caption-format`
- **类别**: `RuleCategory.ACADEMIC`
- **默认启用**: 是（在学术预设中）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.ERROR`
- **配置选项**: `table_format`

## 完整示例

### IEEE 格式

```markdown
## Experimental Results

### Performance Comparison

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| SVM | 85.2% | 84.1% | 86.3% | 0.85 |
| RF | 88.7% | 87.5% | 89.2% | 0.88 |
| CNN | 91.3% | 90.8% | 91.7% | 0.91 |
| **Ours** | **94.6%** | **93.9%** | **95.2%** | **0.94** |

Table 1: Performance comparison of different models on test dataset.

### Ablation Study

| Variant | Accuracy | F1-Score |
|---------|----------|----------|
| Full model | 94.6% | 0.94 |
| w/o attention | 92.1% | 0.92 |
| w/o LSTM | 90.8% | 0.91 |
| w/o CNN | 93.2% | 0.93 |

Table 2: Ablation study results.
```

### ACM 格式

```markdown
## Experimental Results

### Performance Comparison

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| SVM | 85.2% | 84.1% | 86.3% | 0.85 |
| RF | 88.7% | 87.5% | 89.2% | 0.88 |
| CNN | 91.3% | 90.8% | 91.7% | 0.91 |
| **Ours** | **94.6%** | **93.9%** | **95.2%** | **0.94** |

Table 1. Performance comparison of different models on test dataset.
```

### APA 格式

```markdown
## Experimental Results

### Performance Comparison

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| SVM | 85.2% | 84.1% | 86.3% | 0.85 |
| RF | 88.7% | 87.5% | 89.2% | 0.88 |
| CNN | 91.3% | 90.8% | 91.7% | 0.91 |
| **Ours** | **94.6%** | **93.9%** | **95.2%** | **0.94** |

Table 1 *Performance Comparison of Different Models on Test Dataset*

Note. Results show mean performance across 5-fold cross-validation.
```

## 常见错误

### 错误 1: 格式不一致

```markdown
# ❌ 错误
Table 1: First caption
table 2: Second caption  # 小写 t
Table 3: Third caption

# ✅ 正确
Table 1: First caption
Table 2: Second caption
Table 3: Third caption
```

### 错误 2: 分隔符错误

```markdown
# ❌ IEEE 格式错误
Table 1 - First caption    # 应该用冒号
Table 2. Second caption    # 应该用冒号

# ✅ 正确
Table 1: First caption
Table 2: Second caption
```

### 错误 3: 编号混乱

```markdown
# ❌ 编号混乱
Table 1: First table
Figure 1: First figure
Table 3: Third table    # 跳过了 Table 2

# ✅ 正确
Table 1: First table
Figure 1: First figure
Table 2: Second table    # 表格编号独立
Table 3: Third table
```

## 注意：图表编号独立

表格和图表通常有**独立的编号系统**：

```markdown
As shown in Table 1 and Figure 1...

Table 1: Performance metrics

| Metric | Value |
|--------|-------|
| Accuracy | 95% |

Figure 1: System architecture

![Architecture](arch.png)

Table 2: Comparison table

| Method | Accuracy |
|--------|----------|
| Ours | 95% |
```

## 表格位置建议

### 建议 1: 表格标题在表格上方

```markdown
Table 1: Experimental results

| Column1 | Column2 |
|---------|---------|
| Data1   | Data2   |
```

### 建议 2: 表格在首次引用后

```markdown
The experimental results are summarized in Table 1.

Table 1: Performance comparison on test set

| Model | Accuracy |
|-------|----------|
| Ours  | 94.6%    |
```

### 建议 3: 表格靠近相关内容

```markdown
## Results

### Performance

The performance of our method is shown in Table 1.

Table 1: Performance metrics

| Metric | Value |
|--------|-------|
| Acc    | 94.6% |
| F1     | 0.94  |

### Efficiency

Table 2 shows the computational efficiency.

Table 2: Efficiency comparison

| Method | Time (ms) |
|--------|-----------|
| Ours   | 12.5      |
```

## 验证检查表

### IEEE 格式

- [ ] 前缀：`Table `（大写 T）
- [ ] 编号：数字，顺序递增
- [ ] 分隔：`: `（冒号 + 空格）
- [ ] 位置：在表格上方
- [ ] 编号独立：与图表编号分开

### ACM 格式

- [ ] 前缀：`Table `（大写 T）
- [ ] 编号：数字，顺序递增
- [ ] 分隔：`. `（点号 + 空格）
- [ ] 位置：在表格上方
- [ ] 编号独立：与图表编号分开

### APA 格式

- [ ] 前缀：`Table `（大写 T）
- [ ] 编号：数字，顺序递增
- [ ] 分隔：` `（单个空格）
- [ ] 位置：在表格上方，斜体
- [ ] 编号独立：与图表编号分开

## 最佳实践

1. **编号连续**: 表格编号按出现顺序递增
2. **格式一致**: 所有表格使用相同格式
3. **描述准确**: 表格标题应清晰描述表格内容
4. **位置正确**: 标题在表格上方（APA 特殊要求）
5. **独立编号**: 表格和图表各自独立编号

## 工作流程

```bash
# 1. 检查表格标题格式
markdown-formatter format paper.md --check --preset ieee

# 2. 查看详细报告
markdown-formatter format paper.md --check --format markdown

# 3. 修复格式问题（手动）

# 4. 检查图表引用
markdown-formatter format paper.md --check --enable figure-reference

# 5. 再次验证
markdown-formatter format paper.md --check --preset ieee
```
