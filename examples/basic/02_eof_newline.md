## Table of Contents

- [EOF Newline 规则示例](#eof-newline-规则示例)
  - [规则说明](#规则说明)
  - [输入示例 (格式化前)](#输入示例-格式化前)
- [文档标题](#文档标题)
  - [输出示例 (格式化后)](#输出示例-格式化后)
- [文档标题](#文档标题)
  - [使用方法](#使用方法)
    - [CLI](#cli)
- [使用 standard 预设（包含 eof-newline）](#使用-standard-预设包含-eof-newline)
- [检查模式（不修改文件）](#检查模式不修改文件)
  - [Python API](#python-api)
  - [相关规则](#相关规则)
  - [注意事项](#注意事项)
  - [为什么文件应该以换行符结尾？](#为什么文件应该以换行符结尾)
  - [技术细节](#技术细节)
  - [边界情况](#边界情况)

---
rule: eof-newline
category: whitespace
type: fix
difficulty: basic
description: 确保文件以单个换行符结尾
tags: [whitespace, formatting, basic]
---

# EOF Newline 规则示例

## 规则说明

`eof-newline` 规则确保文件以正好一个换行符结尾。这是 POSIX 标准的要求，也是大多数文本编辑器和工具的最佳实践。

## 输入示例 (格式化前)

``` markdown

# 文档标题

这是一个没有结尾换行的文档```

## 输出示例 (格式化后)

```

# 文档标题

这是一个没有结尾换行的文档
```

> 注意：文件末尾现在有一个换行符

## 使用方法

### CLI

```

# 使用 standard 预设（包含 eof-newline）

markdown-formatter format example.md --preset standard

# 检查模式（不修改文件）

markdown-formatter format example.md --check

```

### Python API

```

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

with open("example.md", "r", encoding="utf-8") as f:
    content = f.read()

result = engine.format(
    content,
    enabled_rules=["eof-newline"]
)

if result.has_changes:
    print("文件已添加结尾换行符")

```

## 相关规则

- [trailing-spaces](../basic/01_trailing_spaces.md) - 移除行尾空格
- [consecutive-blanks](../basic/03_consecutive_blanks.md) - 限制连续空行数

## 注意事项

- 文件末尾**恰好**添加一个换行符
- 如果文件末尾已有多个换行符，会配合 `consecutive-blanks` 规则处理
- 这是所有 Unix/Linux 工具的期望格式
- 某些 Windows 编辑器可能不显示末尾换行符，但文件仍然包含它

## 为什么文件应该以换行符结尾？

1. **POSIX 标准**: POSIX 定义行以换行符结尾
2. **工具兼容性**: `cat`、`wc`、`grep` 等命令期望文件以换行符结尾
3. **版本控制**: Git 等工具处理以换行符结尾的文件更可靠
4. **一致性**: 多行文件应该统一以换行符结尾

## 技术细节

- **规则ID**: `eof-newline`
- **类别**: `RuleCategory.WHITESPACE`
- **默认启用**: 是
- **自动修复**: 是
- **检查报告**: 否（仅修复）

## 边界情况

| 输入 | 输出 | 说明 |
|------|------|------|
| `text` | `text\n` | 无换行符 → 添加一个 |
| `text\n` | `text\n` | 已有一个换行符 → 保持不变 |
| `text\n\n\n` | `text\n` | 多个换行符 → 合并为一个（配合 consecutive-blanks） |
| 空文件 | 无变化 | 空文件保持为空 |
