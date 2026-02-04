---
rule: figure-caption-format
category: academic
type: check
difficulty: intermediate
description: 图表标题格式验证
tags: [academic, figure, check, ieee, acm, apa]
---

# Figure Caption Format 规则示例

## 规则说明

`figure-caption-format` 规则验证学术论文中的图表标题格式是否符合规范。

## 输入示例

```markdown
# Research Paper

## Introduction

![System Architecture](images/arch.png)

Figure 1: System architecture shows the main components.

## Methodology

![Algorithm Flowchart](images/flow.png)

Figure 2: Algorithm flowchart demonstrates the process.
```

## 检查结果

```
✅ Line 6: Valid figure caption: "Figure 1:"
✅ Line 12: Valid figure caption: "Figure 2:"
```

## 不同格式的图表标题规范

### IEEE 格式

```markdown
![Figure Description](path/to/image.png)

Figure 1: This is the figure caption. Note the colon after the number.
```

**格式规范：**
- 前缀：`Figure `（大写 F）
- 编号：数字（`1`, `2`, `3`）
- 分隔：冒号 + 空格（`: `）
- 内容：描述文字，首字母大写
- 示例：`Figure 1: System architecture`

### ACM 格式

```markdown
![Figure Description](path/to/image.png)

Figure 1. This is the figure caption. Note the period after the number.
```

**格式规范：**
- 前缀：`Figure `（大写 F）
- 编号：数字（`1`, `2`, `3`）
- 分隔：点号 + 空格（`. `）
- 内容：描述文字，首字母大写
- 示例：`Figure 1. System architecture`

### APA 格式

```markdown
![Figure Description](path/to/image.png)

Figure 1 This is the figure caption. Note no punctuation after number.
```

**格式规范：**
- 前缀：`Figure `（大写 F）
- 编号：数字（`1`, `2`, `3`）
- 分隔：单个空格（` `）
- 内容：描述文字，首字母大写，斜体
- 示例：`Figure 1 *System architecture*`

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
markdown-formatter format paper.md --figure-format "Figure 1:"
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 使用预设
result = engine.format(
    content,
    **get_preset("ieee")
)

# 自定义格式
result = engine.format(
    content,
    enabled_rules=["figure-caption-format"],
    figure_format="Figure 1:"
)
```

## 预设配置

| 预设 | figure_format | 说明 |
|------|--------------|------|
| ieee | `Figure 1:` | 冒号分隔 |
| acm | `Figure 1.` | 点号分隔 |
| apa | `Figure 1` | 空格分隔 |

## 相关规则

- [table-caption-format](../academic/03_table_caption.md) - 表格标题格式
- [figure-reference](../academic/08_figure_reference.md) - 图表引用检查
- [ieee-paper](../academic/10_ieee_paper.md) - IEEE 完整示例

## 注意事项

- **仅检查，不修改**: 这是一个检查规则
- **编号顺序**: 检查图表编号是否按顺序
- **格式一致性**: 所有图表应使用相同格式
- **标题内容**: 不检查标题内容的语法，只检查格式

## 技术细节

- **规则ID**: `figure-caption-format`
- **类别**: `RuleCategory.ACADEMIC`
- **默认启用**: 是（在学术预设中）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.ERROR`
- **配置选项**: `figure_format`

## 完整示例

### IEEE 格式

```markdown
## Experimental Results

### System Architecture

The proposed system consists of three main components:

![System architecture showing the data flow from input to output](images/arch.png)

Figure 1: System architecture illustrates the overall design.

### Performance Comparison

![Performance chart comparing our method with baselines](images/perf.png)

Figure 2: Performance comparison shows significant improvements.
```

### ACM 格式

```markdown
## Experimental Results

### System Architecture

The proposed system consists of three main components:

![System architecture showing the data flow from input to output](images/arch.png)

Figure 1. System architecture illustrates the overall design.

### Performance Comparison

![Performance chart comparing our method with baselines](images/perf.png)

Figure 2. Performance comparison shows significant improvements.
```

### APA 格式

```markdown
## Experimental Results

### System Architecture

The proposed system consists of three main components:

![System architecture showing the data flow from input to output](images/arch.png)

Figure 1 *System architecture illustrates the overall design.*

### Performance Comparison

![Performance chart comparing our method with baselines](images/perf.png)

Figure 2 *Performance comparison shows significant improvements.*
```

## 常见错误

### 错误 1: 格式不一致

```markdown
# ❌ 错误
Figure 1: First caption
figure 2: Second caption  # 小写 f
Figure 3: Third caption

# ✅ 正确
Figure 1: First caption
Figure 2: Second caption
Figure 3: Third caption
```

### 错误 2: 分隔符错误

```markdown
# ❌ IEEE 格式错误
Figure 1 - First caption    # 应该用冒号
Figure 2. Second caption    # 应该用冒号

# ✅ 正确
Figure 1: First caption
Figure 2: Second caption
```

### 错误 3: 编号重复

```markdown
# ❌ 编号重复
Figure 1: First figure
Figure 1: Second figure    # 重复编号

# ✅ 正确
Figure 1: First figure
Figure 2: Second figure
```

## 验证检查表

### IEEE 格式

- [ ] 前缀：`Figure `（大写 F）
- [ ] 编号：数字，顺序递增
- [ ] 分隔：`: `（冒号 + 空格）
- [ ] 内容：描述文字

### ACM 格式

- [ ] 前缀：`Figure `（大写 F）
- [ ] 编号：数字，顺序递增
- [ ] 分隔：`. `（点号 + 空格）
- [ ] 内容：描述文字

### APA 格式

- [ ] 前缀：`Figure `（大写 F）
- [ ] 编号：数字，顺序递增
- [ ] 分隔：` `（单个空格）
- [ ] 内容：斜体描述文字

## 图表位置建议

### 建议 1: 图表在首次引用后

```markdown
As shown in Figure 1, the system architecture consists of...

![System architecture](images/arch.png)

Figure 1: System architecture with three main components.
```

### 建议 2: 图表靠近相关内容

```markdown
## Results

The performance comparison is shown in Figure 2.

![Performance comparison](images/perf.png)

Figure 2: Performance comparison of proposed method.
```

### 建议 3: 图表在段落之后

```markdown
We propose a novel architecture for the task. The design incorporates
several key components that work together to improve performance.

![Architecture diagram](images/arch.png)

Figure 1: Proposed system architecture.
```

## 最佳实践

1. **编号连续**: 确保图表编号按出现顺序递增
2. **格式一致**: 所有图表使用相同的格式
3. **描述准确**: 图表标题应清晰描述图表内容
4. **首次引用**: 在正文中首次提及图表后再插入图表
5. **交叉引用**: 确保正文中的引用与图表编号一致

## 工作流程

```bash
# 1. 检查图表标题格式
markdown-formatter format paper.md --check --preset ieee

# 2. 查看详细报告
markdown-formatter format paper.md --check --format markdown

# 3. 修复格式问题（手动）

# 4. 检查图表引用
markdown-formatter format paper.md --check --enable figure-reference

# 5. 再次验证
markdown-formatter format paper.md --check --preset ieee
```
