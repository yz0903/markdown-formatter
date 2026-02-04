---
rule: figure-reference
category: academic
type: check
difficulty: intermediate
description: 图表引用检查
tags: [academic, figure, reference, check]
---

# Figure Reference 规则示例

## 规则说明

`figure-reference` 规则检查文档中的图表引用是否正确，确保所有引用的图表都存在，且编号正确。

## 输入示例

```markdown
# Research Paper

## Introduction

The system architecture is shown in Figure 1. As we can see from the figure,
the design consists of three main components.

## Methodology

Our proposed method is illustrated in Figure 2. The algorithm流程 is
shown in Figure 3.

Compared to the baseline in Figure 4, our approach achieves better
performance.

## Results

The experimental results are presented in Figure 5 and Figure 6.

## Figures

![System Architecture](images/arch.png)

Figure 1: System architecture shows the main components.

![Method Flowchart](images/flow.png)

Figure 2: Proposed method flowchart.

![Algorithm Details](images/algo.png)

Figure 3: Algorithm implementation details.

![Baseline Comparison](images/compare.png)

Figure 4: Performance comparison with baseline.

![Results Chart](images/results.png)

Figure 5: Experimental results on test set.

![Accuracy Graph](images/accuracy.png)

Figure 6: Accuracy over training epochs.
```

## 检查结果

```
✅ Line 5: Reference to Figure 1 exists
✅ Line 8: Reference to Figure 2 exists
✅ Line 9: Reference to Figure 3 exists
✅ Line 12: Reference to Figure 4 exists
✅ Line 15: References to Figure 5, Figure 6 exist

✅ All figure references are valid
```

## 错误示例

```markdown
# ❌ 错误 1: 引用不存在的图表

As shown in Figure 7...

# ⚠️ Warning: Figure 7 referenced but not found

# ❌ 错误 2: 图表存在但未引用

![Unused Figure](images/unused.png)

Figure 8: This figure is not referenced anywhere.

# ⚠️ Warning: Figure 8 defined but never referenced

# ❌ 错误 3: 引用格式错误

The results are shown in figure 1...  # 小写 f
The results are shown in Fig. 1...   # 缩写
The results are shown in Fig1...     # 缺少空格

# ✅ 正确格式
The results are shown in Figure 1...
```

## 使用方法

### CLI

```bash
# 使用学术预设（包含图表引用检查）
markdown-formatter format paper.md --preset ieee
markdown-formatter format paper.md --preset acm
markdown-formatter format paper.md --preset apa

# 仅检查图表引用
markdown-formatter format paper.md --check --enable figure-reference
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(
    content,
    enabled_rules=["figure-reference"]
)

# 查看引用问题
for issue in result.lint_results:
    if issue.rule_id == "figure-reference":
        print(f"Line {issue.line}: {issue.message}")
```

## 引用格式规范

### 推荐格式

```markdown
# ✅ 句中引用（大写 F）
As shown in Figure 1, the system...

# ✅ 括号内引用
The results (Figure 2) show that...

# ✅ 句尾引用
The architecture is illustrated in Figure 3.

# ✅ 多个图表
The results are shown in Figures 4 and 5.
The comparison is presented in Figures 6-8.
```

### 不推荐格式

```markdown
# ⚠️ 小写开头
figure 1 shows that...

# ⚠️ 缩写
Fig. 1 illustrates...

# ⚠️ 缺少空格
Figure1 demonstrates...
```

## 不同格式的引用

### IEEE 格式

```markdown
Figure 1 shows the system architecture.
As illustrated in Fig. 2, the method...
The results are presented in Figs. 3 and 4.
```

**注意**: IEEE 允许使用 `Fig.` 缩写

### ACM 格式

```markdown
Figure 1 shows the system architecture.
The results are shown in Figures 2 and 3.
```

**注意**: ACM 使用完整的 `Figure`

### APA 格式

```markdown
As shown in Figure 1, the system...
The results (Figure 2) indicate...
```

**注意**: APA 使用完整的 `Figure`

## 预设配置

| 预设 | 是否检查 | 格式要求 |
|------|---------|---------|
| ieee | ✅ | Figure/Fig. 都可 |
| acm | ✅ | 推荐 Figure |
| apa | ✅ | 必须 Figure |

## 相关规则

- [figure-caption-format](../academic/02_figure_caption.md) - 图表标题格式
- [table-caption-format](../academic/03_table_caption.md) - 表格标题格式
- [citation-format](../academic/04_citation_format_ieee.md) - 引用格式检查

## 注意事项

- **图表和表格分开检查**: 图表编号和表格编号独立
- **首次引用**: 图表应该在首次引用前定义
- **引用位置**: 通常在段落中引用图表
- **编号顺序**: 检查编号是否按引用顺序

## 技术细节

- **规则ID**: `figure-reference`
- **类别**: `RuleCategory.ACADEMIC`
- **默认启用**: 是（在学术预设中）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.WARNING`

## 常见问题检查

### 问题 1: 孤立图表

```markdown
# ❌ 图表未被引用

![Some Chart](images/chart.png)

Figure 5: This chart is never referenced in the text.

# ✅ 解决方案：添加引用或删除

The performance is shown in Figure 5.

![Performance Chart](images/chart.png)

Figure 5: Performance over time.
```

### 问题 2: 缺失图表

```markdown
# ❌ 引用的图表不存在

As shown in Figure 10, the system...

# ⚠️ Warning: Figure 10 not found

# ✅ 解决方案：添加图表或修正引用

As shown in Figure 1, the system...

![System Diagram](images/system.png)

Figure 1: System architecture.
```

### 问题 3: 引用位置不当

```markdown
# ⚠️ 不推荐：在引用前定义图表

![System Architecture](images/arch.png)

Figure 1: System architecture.

The architecture is shown in Figure 1.

# ✅ 推荐：先引用后定义

The architecture is shown in Figure 1.

![System Architecture](images/arch.png)

Figure 1: System architecture.
```

## 完整示例

### 正确的引用顺序

```markdown
## Introduction

The overall system architecture is presented in Figure 1. The system
consists of three main modules: data processing, model training, and
result visualization.

## System Architecture

![System architecture diagram](images/arch.png)

Figure 1: System architecture showing three main modules.

## Methodology

Our proposed approach is illustrated in Figure 2. The algorithm flow
includes data preprocessing, feature extraction, and model inference.

![Method flowchart](images/flow.png)

Figure 2: Method flowchart showing the complete pipeline.

## Experimental Results

The performance comparison is shown in Figure 3. Our method achieves
significant improvements over baseline approaches.

![Performance comparison chart](images/results.png)

Figure 3: Performance comparison on test dataset.
```

## 验证检查表

- [ ] 所有引用的图表都存在
- [ ] 所有定义的图表都被引用
- [ ] 图表编号连续且正确
- [ ] 引用使用正确格式（Figure/Fig.）
- [ ] 图表在首次引用前定义
- [ ] 图表编号与引用编号一致

## 最佳实践

1. **先引用后定义**: 在正文中先引用图表
2. **靠近引用位置**: 图表定义靠近引用位置
3. **描述性引用**: 不仅引用编号，还要描述内容
4. **编号独立**: 图表和表格各自独立编号
5. **标题准确**: 图表标题清晰描述内容

## 描述性引用示例

```markdown
# ❌ 简单引用
See Figure 1.

# ✅ 描述性引用
As shown in Figure 1, the system architecture consists of three
main components.

# ✅ 引用多个图表
Figures 2 and 3 compare the performance of different methods.

# ✅ 引用图表范围
The results in Figures 4-6 demonstrate consistent improvement.
```

## 工作流程

```bash
# 1. 检查图表引用
markdown-formatter format paper.md --check --preset ieee

# 2. 查看详细报告
markdown-formatter format paper.md --check --format markdown

# 3. 修复引用问题（手动）

# 4. 验证图表标题格式
markdown-formatter format paper.md --check --enable figure-caption-format

# 5. 最终检查
markdown-formatter format paper.md --check --preset ieee
```
