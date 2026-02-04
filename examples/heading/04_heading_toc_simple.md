---
rule: heading-toc
category: heading
type: fix
difficulty: intermediate
description: 生成目录（简单风格）
tags: [heading, toc, auto-generation]
toc_style: simple
---

# Heading TOC（简单风格）示例

## 规则说明

`heading-toc` 规则自动在文档开头生成目录。简单风格使用 `-` 作为列表标记，生成带有链接的目录。

## 输入示例 (格式化前)

```markdown
# 项目文档

## 概述

本项目是一个...

## 功能特性

### 核心功能

功能描述...

### 扩展功能

功能描述...

## 安装指南

安装步骤...

## 使用说明

使用方法...
```

## 输出示例 (格式化后)

```markdown
## Table of Contents

- [项目文档](#项目文档)
  - [概述](#概述)
  - [功能特性](#功能特性)
    - [核心功能](#核心功能)
    - [扩展功能](#扩展功能)
  - [安装指南](#安装指南)
  - [使用说明](#使用说明)

# 项目文档

## 概述

本项目是一个...

## 功能特性

### 核心功能

功能描述...

### 扩展功能

功能描述...

## 安装指南

安装步骤...

## 使用说明

使用方法...
```## 使用方法

### CLI

```bash
# 使用默认配置（简单风格）
markdown-formatter format example.md --preset standard

# 自定义配置
markdown-formatter format example.md \
  --toc-min-headings 3 \
  --toc-max-depth 3 \
  --toc-style simple \
  --toc-title "## 目录"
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
    toc_min_headings=3,
    toc_max_depth=3,
    toc_style="simple",
    toc_title="## 目录",
    toc_position="start",
    toc_include_links=True
)
```

## 配置选项

| 选项 | 默认值 | 说明 |
|------|--------|------|
| `toc_min_headings` | 3 | 最少标题数量才生成 TOC |
| `toc_max_depth` | 3 | 目录最大深度 |
| `toc_style` | simple | 目录风格：simple 或 numbered |
| `toc_title` | "## Table of Contents" | 目录标题 |
| `toc_position` | start | 位置：start 或 after-first-heading |
| `toc_include_links` | true | 是否包含链接 |

## TOC 位置

### 位置: start（默认）

目录放在文档开头：

```markdown
# 标题

## Table of Contents
...

## 第一节
```

### 位置: after-first-heading

目录放在第一个标题之后：

```markdown
# 标题

## Table of Contents
...

## 第一节
```

## 不同预设的配置

| 预设 | min_headings | max_depth | style |
|------|-------------|-----------|-------|
| standard | 3 | 3 | simple |
| documentation | 3 | 3 | simple |
| github | - | - | 不启用 |
| quality | - | - | 不启用 |

## 相关规则

- [heading-toc-numbered](../heading/05_heading_toc_numbered.md) - 编号风格目录
- [heading-hierarchy](../heading/03_heading_hierarchy.md) - 标题层级检查

## 示例对比

### 简单风格 vs 编号风格

**简单风格** (此示例):

```markdown
## Table of Contents

- [概述](#概述)
- [功能](#功能)
  - [功能一](#功能一)
```

**编号风格**:

```markdown
## Table of Contents

1. [概述](#概述)
2. [功能](#功能)
   1. [功能一](#功能一)
```

## 链接格式

GitHub 风格的锚点链接：
- 移除特殊字符
- 空格替换为 `-`
- 中文标题直接使用

示例：
- `## Feature Overview` → `#feature-overview`
- `## 功能概述` → `#功能概述`

## 技术细节

- **规则ID**: `heading-toc`
- **类别**: `RuleCategory.HEADING`
- **默认启用**: 是（在 standard 和 documentation 预设中）
- **自动修复**: 是
- **执行顺序**: 在所有标题相关规则之后执行

## 注意事项

1. **现有 TOC**: 如果检测到已有的 TOC（相同标题），会被替换
2. **标题数量**: 少于 `min_headings` 时不会生成 TOC
3. **代码块标题**: 代码块内的标题不会被包含在 TOC 中
4. **更新**: 重新格式化时会自动更新 TOC

## 自定义 TOC 模板

通过 `toc_title` 自定义目录标题：

```python
# 中文
toc_title="## 目录"

# 其他语言
toc_title="## Índice"  # 西班牙语
toc_title="## 目次"    # 日语
```

## 最佳实践

1. **一致的位置**: 在整个项目中使用相同的 TOC 位置
2. **合理的深度**: 2-3 层深度通常足够，过深会难以阅读
3. **配合层级检查**: 结合 `heading-hierarchy` 使用确保结构合理
4. **大型文档**: 对于很长的文档，考虑增加 `max_depth`

## 完整示例

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset

engine = FormatEngine()
engine.register_all()

# 中文技术文档配置
result = engine.format(
    content,
    **get_preset("documentation"),
    toc_title="## 目录",
    toc_position="after-first-heading",
    toc_max_depth=4
)

print(result.formatted)
```

## 故障排除

### TOC 未生成

可能原因：
1. 标题数量少于 `toc_min_headings`
2. 文档中没有标题
3. 规则未启用

### 链接无法跳转

可能原因：
1. 特殊字符处理问题
2. Markdown 渲染器不支持锚点
3. 标题包含特殊格式
