---
rule: heading-space
category: heading
type: fix
difficulty: basic
description: 确保 # 后有空格
tags: [heading, formatting, basic]
---

# Heading Space 规则示例

## 规则说明

`heading-space` 规则确保 Markdown 标题的 `#` 符号后有一个空格。这是 Markdown 标准语法要求，缺少空格会导致标题无法正确渲染。

## 输入示例 (格式化前)

```markdown
#这是没有空格的一级标题
##这是二级标题
### 这是有空格的三级标题
####四级标题
```

## 输出示例 (格式化后)

```markdown
# 这是没有空格的一级标题
## 这是二级标题
### 这是有空格的三级标题
#### 四级标题
```## 使用方法

### CLI

```bash
# 使用 standard 预设（包含 heading-space）
markdown-formatter format example.md --preset standard

# 仅启用此规则
markdown-formatter format example.md --enable heading-space
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(
    content,
    enabled_rules=["heading-space"]
)

print(result.formatted)
```

## 修复示例对比

| 输入 | 输出 | 说明 |
|------|------|------|
| `#标题` | `# 标题` | 添加空格 |
| `##标题` | `## 标题` | 添加空格 |
| `### 标题` | `### 标题` | 已有空格，保持不变 |
| `####标题` | `#### 标题` | 添加空格 |
| `#标题 ##` | `# 标题 ##` | 仅在 # 后添加空格 |
| `#  标题` | `#  标题` | 多个空格保持不变 |

## 相关规则

- [heading-blank-lines](../heading/02_heading_blank_lines.md) - 标题周围空行
- [heading-hierarchy](../heading/03_heading_hierarchy.md) - 标题层级验证
- [heading-toc](../heading/04_heading_toc_simple.md) - 目录生成

## 注意事项

- **仅修复 `#` 后缺少空格的情况**：不处理多余的空格
- **不影响行尾闭合的 `#`**：如 `# 标题 ##` 中的尾随 `#`
- **在所有预设中默认启用**：这是最基本和最重要的规则之一
- **代码块内不生效**：代码块受保护

## 为什么需要 # 后的空格？

1. **标准语法**: CommonMark 和 GitHub Flavored Markdown 都要求 `#` 后有空格
2. **渲染正确**: 没有空格会导致标题无法渲染或渲染异常
3. **可读性**: 明确区分标题符号和标题内容
4. **一致性**: 保持文档风格统一

## 技术细节

- **规则ID**: `heading-space`
- **类别**: `RuleCategory.HEADING`
- **默认启用**: 是
- **自动修复**: 是
- **检查报告**: 否（仅修复）
- **正则模式**: `^(#{1,6})[^\s#]`

## 常见错误示例

### 错误写法 ❌

```markdown
#一级标题
##二级标题
###三级标题
```

### 正确写法 ✅

```markdown
# 一级标题
## 二级标题
### 三级标题
```

## 特殊情况

### Setext 风格标题

Setext 风格使用下划线表示标题，不受此规则影响：

```markdown
这是一级标题
===

这是二级标题
---
```

### 闭合的 # 符号

某些风格在标题末尾添加闭合的 `#`，此规则不处理：

```markdown
# 标题 #        # 会被保留
## 标题 ##      # 会被保留
```

## 执行顺序

此规则在空白规则之后执行：

```
1. trailing-spaces
2. heading-space        ← 此规则
3. heading-blank-lines
4. list-marker-style
...
```

这样确保标题行的行尾空格先被清理，再处理 `#` 后的空格。

## 最佳实践

1. **编辑时注意**: 输入 `#` 后立即按空格键
2. **编辑器配置**: 使用支持 Markdown 的编辑器，通常会自动高亮标题
3. **自动格式化**: 配置保存时自动运行 formatter
4. **Lint 检查**: 在 CI 中检查此规则，防止错误提交
