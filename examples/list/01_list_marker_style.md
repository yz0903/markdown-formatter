## Table of Contents

- [List Marker Style 规则示例](#list-marker-style-规则示例)
  - [规则说明](#规则说明)
  - [输入示例 (格式化前)](#输入示例-格式化前)
- [功能列表](#功能列表)
  - [输出示例 (格式化后)](#输出示例-格式化后)
- [功能列表](#功能列表)
  - [使用方法](#使用方法)
    - [CLI](#cli)
- [使用 standard 预设（默认使用 -）](#使用-standard-预设默认使用)
- [指定使用 * 作为标记](#指定使用-作为标记)
- [指定使用 + 作为标记](#指定使用-作为标记)
  - [Python API](#python-api)
- [使用 - 作为标记（默认）](#使用---作为标记默认)
- [使用 * 作为标记](#使用-作为标记)
  - [标记符号对比](#标记符号对比)
  - [不同预设的配置](#不同预设的配置)
  - [相关规则](#相关规则)
  - [注意事项](#注意事项)
  - [技术细节](#技术细节)
  - [最佳实践](#最佳实践)
  - [为什么推荐使用 `-`？](#为什么推荐使用)
  - [示例对比](#示例对比)
    - [输入（混合标记）](#输入混合标记)
    - [输出（统一为 `-`）](#输出统一为)
  - [嵌套列表示例](#嵌套列表示例)
    - [输入](#输入)
    - [输出](#输出)
  - [有序列表不受影响](#有序列表不受影响)
- [输入](#输入)
- [输出（无变化）](#输出无变化)
  - [完整工作流示例](#完整工作流示例)
- [1. 检查当前列表标记使用情况](#1-检查当前列表标记使用情况)
- [2. 格式化为统一标记](#2-格式化为统一标记)
- [3. 验证结果](#3-验证结果)
- [4. 批量处理整个项目](#4-批量处理整个项目)
  - [故障排除](#故障排除)
    - [问题：列表项被修改为普通文本](#问题列表项被修改为普通文本)
    - [问题：嵌套列表缩进错误](#问题嵌套列表缩进错误)
  - [技术规范](#技术规范)
  - [推荐配置](#推荐配置)
- [推荐配置](#推荐配置)

---
rule: list-marker-style
category: list
type: fix
difficulty: basic
description: 统一无序列表标记
tags: [list, formatting, basic]
---

# List Marker Style 规则示例

## 规则说明

`list-marker-style` 规则统一文档中的无序列表标记，确保使用一致的符号（`-`、`*` 或 `+`）。

## 输入示例 (格式化前)

``` markdown

# 功能列表

主要功能：
* 功能一
+ 功能二
- 功能三

支持的平台：
* Linux
* macOS
- Windows

注意事项：
+ 注意点一
* 注意点二

```

## 输出示例 (格式化后)

``` markdown

# 功能列表

主要功能：
- 功能一
- 功能二
- 功能三

支持的平台：
- Linux
- macOS
- Windows

注意事项：
- 注意点一
- 注意点二

```## 使用方法

### CLI

``` bash

# 使用 standard 预设（默认使用 -）

markdown-formatter format example.md --preset standard

# 指定使用 * 作为标记

markdown-formatter format example.md --list-marker "*"

# 指定使用 + 作为标记

markdown-formatter format example.md --list-marker "+"

```

### Python API

``` python

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 使用 - 作为标记（默认）

result = engine.format(
    content,
    enabled_rules=["list-marker-style"],
    list_marker="-"
)

# 使用 * 作为标记

result = engine.format(
    content,
    enabled_rules=["list-marker-style"],
    list_marker="*"
)

```

## 标记符号对比

| 符号 | 优点 | 缺点 | 推荐场景 |
|------|------|------|---------|
| `-` | 简洁、最常用 | 视觉上较轻 | **推荐**：一般文档 |
| `*` | 醒目、易读 | 可能与强调混淆 | 强调列表项 |
| `+` | 清晰 | 较少见 | 需要区分时 |

## 不同预设的配置

| 预设 | 列表标记 | 说明 |
|------|---------|------|
| standard | `-` | 标准配置 |
| documentation | `-` | 技术文档 |
| github | `-` | GitHub 风格 |
| quality | `-` | 质量检查 |
| writing | `-` | 写作 |
| strict | `-` | 严格模式 |
| ieee | `-` | IEEE 论文 |
| acm | `-` | ACM 论文 |
| apa | `-` | APA 论文 |

## 相关规则

- [list-indent](../list/02_list_indent.md) - 列表缩进
- [nested-lists](../list/03_nested_lists.md) - 嵌套列表
- [mixed-lists](../list/04_mixed_lists.md) - 混合列表

## 注意事项

- **仅处理无序列表**: 不影响有序列表（1. 2. 3.）
- **保留嵌套结构**: 子列表的缩进不会被改变
- **代码块内不生效**: 代码块受保护
- **列表间空行**: 多个列表之间会保留空行

## 技术细节

- **规则ID**: `list-marker-style`
- **类别**: `RuleCategory.LIST`
- **默认启用**: 是
- **自动修复**: 是
- **配置选项**: `list_marker` (默认: `-`)

## 最佳实践

1. **选择一种符号**: 建议使用 `-`（最通用）
2. **保持一致**: 整个文档/项目使用相同符号
3. **考虑渲染**: 某些渲染器对 `*` 的处理可能有特殊含义
4. **编辑器配置**: 配置编辑器自动使用选定符号

## 为什么推荐使用 `-`？

1. **最常用**: 大多数 Markdown 风格指南推荐
2. **无歧义**: 不会与强调（`*text*`）或删除线（`~~text~~`）混淆
3. **清晰**: 视觉上足够明显
4. **兼容性**: 所有 Markdown 解析器都支持

## 示例对比

### 输入（混合标记）

``` markdown

* 项目一
+ 项目二
- 项目三
* 项目四

```

### 输出（统一为 `-`）

``` markdown

- 项目一
- 项目二
- 项目三
- 项目四

```

## 嵌套列表示例

### 输入

``` markdown

* 一级项一
  * 二级项一
    * 三级项一
+ 一级项二
  + 二级项二
- 一级项三
  - 二级项三

```

### 输出

``` markdown

- 一级项一
  - 二级项一
    - 三级项一
- 一级项二
  - 二级项二
- 一级项三
  - 二级项三

```

## 有序列表不受影响

``` markdown

# 输入

1. 第一项
2. 第二项
3. 第三项

# 输出（无变化）

1. 第一项
2. 第二项
3. 第三项

```

## 完整工作流示例

``` bash

# 1. 检查当前列表标记使用情况

grep -E '^\s*[\*\+\-]\s' example.md

# 2. 格式化为统一标记

markdown-formatter format example.md --list-marker "-"

# 3. 验证结果

markdown-formatter format example.md --check

# 4. 批量处理整个项目

markdown-formatter format **/*.md --list-marker "-"

```

## 故障排除

### 问题：列表项被修改为普通文本

可能原因：
- 列表标记后缺少空格（`-item` 而非 `- item`）
- 这不是 `list-marker-style` 规则的问题，而是语法错误

### 问题：嵌套列表缩进错误

解决方案：
- 使用 `list-indent` 规则统一缩进
- 子列表应该缩进 2 个空格（默认）

## 技术规范

Markdown 列表语法要求：
- 标记符号后必须有空格
- 子列表相对于父列表缩进
- 相同缩进级别的项目使用相同标记

## 推荐配置

``` python

# 推荐配置

config = {
    "list_marker": "-",
    "list_indent_size": 2,
    "enabled_rules": [
        "list-marker-style",
        "list-indent"
    ]
}

```
