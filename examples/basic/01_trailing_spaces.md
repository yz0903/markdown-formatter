---
rule: trailing-spaces
category: whitespace
type: fix
difficulty: basic
description: 移除行尾多余空格
tags: [whitespace, formatting, basic]
---

# Trailing Spaces 规则示例

## 规则说明

`trailing-spaces` 规则会自动删除每行末尾的空格和制表符。这是最基本的格式化规则之一，确保文档的清洁和一致性。

## 输入示例 (格式化前)

```markdown
# 文档标题

这是第一行内容。
第二行也有空格。


## 列表示例

- 项目一
- 项目二
- 项目三
```

## 输出示例 (格式化后)

```markdown
# 文档标题

这是第一行内容。
第二行也有空格。


## 列表示例

- 项目一
- 项目二
- 项目三
```## 使用方法

### CLI

```bash
# 使用 standard 预设（包含 trailing-spaces）
markdown-formatter format example.md --preset standard

# 仅启用此规则
markdown-formatter format example.md --enable trailing-spaces
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

# 创建引擎并注册所有规则
engine = FormatEngine()
register_all_rules(engine)

# 格式化内容
with open("example.md", "r", encoding="utf-8") as f:
    content = f.read()

result = engine.format(
    content,
    enabled_rules=["trailing-spaces"]
)

# 保存结果
with open("example.md", "w", encoding="utf-8") as f:
    f.write(result.formatted)
```

## 相关规则

- [eof-newline](../basic/02_eof_newline.md) - 确保文件以换行符结尾
- [consecutive-blanks](../basic/03_consecutive_blanks.md) - 限制连续空行数
- [whitespace_combined](../basic/04_whitespace_combined.md) - 所有空白规则组合

## 注意事项

- 此规则会删除所有行尾的空白字符（空格和制表符）
- 在大多数情况下，这是安全操作，不会影响文档的渲染效果
- 某些特殊情况下（如代码块内的特定格式），行尾空格可能有特殊含义
- 该规则在所有预设中默认启用
- 修改的行号会记录在 `FormatResult.changed_lines` 中

## 技术细节

- **规则ID**: `trailing-spaces`
- **类别**: `RuleCategory.WHITESPACE`
- **默认启用**: 是
- **自动修复**: 是
- **检查报告**: 否（仅修复，不生成警告）

## 为什么移除行尾空格？

1. **版本控制**: 行尾空格会导致不必要的 diff 差异
2. **一致性**: 团队协作时保持统一的代码风格
3. **清洁**: 避免隐藏的格式问题
4. **最佳实践**: 大多数 Markdown 风格指南都建议移除行尾空格
