---
rule: consecutive-blanks
category: whitespace
type: fix
difficulty: basic
description: 限制连续空行数量
tags: [whitespace, formatting, basic]
---

# Consecutive Blank Lines 规则示例

## 规则说明

`consecutive-blanks` 规则限制文档中连续空行的数量，默认最多允许 1 个空行。这有助于保持文档的紧凑性和一致性。

## 输入示例 (格式化前)

```markdown
# 标题一



内容段落一



## 标题二



内容段落二




### 标题三



内容段落三
```

## 输出示例 (格式化后)

```markdown
# 标题一

内容段落一

## 标题二

内容段落二

### 标题三

内容段落三
```## 使用方法

### CLI

```bash
# 默认最多 1 个空行
markdown-formatter format example.md --preset standard

# 允许最多 2 个空行
markdown-formatter format example.md --max-consecutive-blank-lines 2

# 写作预设允许 2 个空行
markdown-formatter format example.md --preset writing
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 使用默认配置（最多 1 个空行）
result = engine.format(
    content,
    enabled_rules=["consecutive-blanks"]
)

# 自定义配置（最多 2 个空行）
result = engine.format(
    content,
    enabled_rules=["consecutive-blanks"],
    max_consecutive_blank_lines=2
)
```

## 相关规则

- [trailing-spaces](../basic/01_trailing_spaces.md) - 移除行尾空格
- [eof-newline](../basic/02_eof_newline.md) - 确保文件以换行符结尾
- [heading-blank-lines](../heading/02_heading_blank_lines.md) - 标题周围空行规则

## 不同预设的配置

| 预设 | 最大连续空行数 | 适用场景 |
|------|---------------|---------|
| standard | 1 | 一般文档 |
| documentation | 1 | 技术文档 |
| github | 1 | GitHub 项目 |
| quality | 1 | 质量检查 |
| **writing** | **2** | 散文和创作 |
| strict | 1 | 严格模式 |

## 注意事项

- 此规则不影响代码块内的空行
- 代码块受保护，其内容不会被修改
- 标题周围的空行由 `heading-blank-lines` 规则专门处理
- 列表项之间的空行会被保留（除非列表不连续）

## 技术细节

- **规则ID**: `consecutive-blanks`
- **类别**: `RuleCategory.WHITESPACE`
- **默认启用**: 是
- **自动修复**: 是
- **配置选项**: `max_consecutive_blank_lines` (默认: 1)

## 为什么限制连续空行？

1. **可读性**: 过多的空行会分散注意力
2. **紧凑性**: 保持文档简洁
3. **一致性**: 统一全文档的间距风格
4. **版本控制**: 减少不必要的空白行差异

## 执行顺序

此规则在以下规则**之后**执行：

1. `code-fence-style`
2. `code-fence-spacing`
3. `trailing-spaces`
4. `heading-space`
5. `heading-blank-lines`
6. `list-marker-style`
7. `list-indent`
8. `blockquote-space`

这样可以确保其他规则的修改产生的多余空行被正确清理。
