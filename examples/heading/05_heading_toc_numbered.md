---
rule: heading-toc
category: heading
type: fix
difficulty: intermediate
description: 生成目录（编号风格）
tags: [heading, toc, auto-generation]
toc_style: numbered
---

# Heading TOC（编号风格）示例

## 规则说明

`heading-toc` 规则的编号风格使用数字列表标记，更适合学术和技术文档，提供更清晰的层级结构。

## 输入示例 (格式化前)

```markdown
# 技术报告

## 1. 引言

研究背景...

## 2. 相关工作

### 2.1 深度学习

相关研究...

### 2.2 自然语言处理

相关研究...

## 3. 方法

### 3.1 模型架构

架构描述...

#### 3.1.1 编码器

编码器细节...

#### 3.1.2 解码器

解码器细节...

### 3.2 训练策略

训练细节...

## 4. 实验

实验设计...

## 5. 结论

总结...
```

## 输出示例 (格式化后)

```markdown
## Table of Contents

- [技术报告](#技术报告)
  - [1. 引言](#1-引言)
  - [2. 相关工作](#2-相关工作)
    - [2.1 深度学习](#21-深度学习)
    - [2.2 自然语言处理](#22-自然语言处理)
  - [3. 方法](#3-方法)
    - [3.1 模型架构](#31-模型架构)
    - [3.2 训练策略](#32-训练策略)
  - [4. 实验](#4-实验)
  - [5. 结论](#5-结论)

# 技术报告

## 1. 引言

研究背景...

## 2. 相关工作

### 2.1 深度学习

相关研究...

### 2.2 自然语言处理

相关研究...

## 3. 方法

### 3.1 模型架构

架构描述...

#### 3.1.1 编码器

编码器细节...

#### 3.1.2 解码器

解码器细节...

### 3.2 训练策略

训练细节...

## 4. 实验

实验设计...

## 5. 结论

总结...
```## 使用方法

### CLI

```bash
# 使用编号风格
markdown-formatter format report.md \
  --toc-style numbered \
  --toc-max-depth 3

# 学术文档配置
markdown-formatter format thesis.md \
  --preset ieee \
  --toc-style numbered \
  --toc-title "## 目 录"
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(
    content,
    enabled_rules=["heading-toc"],
    toc_style="numbered",
    toc_max_depth=4,
    toc_title="## 目 录"
)
```

## 编号风格特点

### 优势

1. **层级清晰**: 数字编号更直观地显示层级关系
2. **引用方便**: 可以用 "参见第 3.1 节" 这样的引用
3. **学术风格**: 符合学术论文和报告的习惯
4. **结构感强**: 更适合复杂的多层级文档

### 适用场景

- 学术论文
- 技术报告
- 产品文档
- 用户手册
- 长篇教程

## 配置选项

| 选项 | 建议值（编号风格） | 说明 |
|------|-------------------|------|
| `toc_style` | numbered | 编号风格 |
| `toc_max_depth` | 3-4 | 编号风格适合更深层级 |
| `toc_title` | "## 目 录" | 中文文档常用 |
| `toc_min_headings` | 3 | 与简单风格相同 |

## 编号规则

### 层级结构

```
1. 一级
   1. 二级
      1. 三级
         1. 四级
2. 一级
   1. 二级
```

### 缩进

- 每层缩进 3 个空格
- 保持视觉层级清晰

## 相关规则

- [heading-toc-simple](../heading/04_heading_toc_simple.md) - 简单风格目录
- [heading-numbering](../academic/01_heading_numbering.md) - 标题编号验证

## 与学术预设结合

### IEEE 论文

```python
from markdown_formatter.presets.definitions import get_preset

result = engine.format(
    content,
    **get_preset("ieee"),
    toc_style="numbered",
    toc_max_depth=4
)
```

### ACM 论文

```python
result = engine.format(
    content,
    **get_preset("acm"),
    toc_style="numbered",
    toc_title="## Table of Contents"
)
```

## 中文学术文档

```python
result = engine.format(
    content,
    **get_preset("documentation"),
    toc_style="numbered",
    toc_title="## 目 录",
    toc_max_depth=4
)
```

## 示例对比

### 简单风格

```markdown
- [第一章](#第一章)
- [第二章](#第二章)
  - [2.1 节](#21-节)
```

### 编号风格

```markdown
1. [第一章](#第一章)
2. [第二章](#第二章)
   1. [2.1 节](#21-节)
```

编号风格更适合：
- 需要引用章节号
- 层级较深（4 层以上）
- 正式文档和论文

## 技术细节

- **规则ID**: `heading-toc`
- **类别**: `RuleCategory.HEADING`
- **自动修复**: 是
- **配置**: `toc_style="numbered"`

## 最佳实践

1. **配合标题编号**: 标题本身包含编号时，TOC 也使用编号风格
2. **一致的风格**: 整个文档使用统一的 TOC 风格
3. **合理深度**: 编号风格可以处理更深的层级
4. **引用规范**: 使用章节编号进行交叉引用

## 完整示例：中文学术论文

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 中文学术论文配置
result = engine.format(
    thesis_content,
    enabled_rules=[
        "heading-space",
        "heading-blank-lines",
        "heading-hierarchy",
        "heading-toc",
        "consecutive-blanks"
    ],
    toc_style="numbered",
    toc_title="## 目 录",
    toc_position="after-first-heading",
    toc_max_depth=4,
    toc_min_headings=5,
    max_consecutive_blank_lines=1
)
```

## 故障排除

### 编号对齐问题

如果编号缩进不正确，检查：
1. 是否使用了等宽字体
2. 渲染器是否正确处理空格

### 链接跳转失败

编号标题的锚点：
- `## 1. 引言` → `#1-引言`
- `### 2.1 深度学习` → `#21-深度学习`
