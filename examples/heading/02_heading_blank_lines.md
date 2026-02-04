---
rule: heading-blank-lines
category: heading
type: fix
difficulty: basic
description: 标准化标题周围空行
tags: [heading, formatting, basic]
---

# Heading Blank Lines 规则示例

## 规则说明

`heading-blank-lines` 规则确保标题前后有正确数量的空行，提高文档的可读性和结构清晰度。

## 输入示例 (格式化前)

```markdown
# 一级标题
这是标题后的内容，没有空行。

## 二级标题

段落内容。

### 三级标题
四级标题前的内容。
#### 四级标题

文档结束。
```

## 输出示例 (格式化后)

```markdown
# 一级标题

这是标题后的内容，没有空行。

## 二级标题

段落内容。

### 三级标题

四级标题前的内容。

#### 四级标题

文档结束。
```## 使用方法

### CLI

```bash
# 使用默认配置（标题前后各 1 个空行）
markdown-formatter format example.md --preset standard

# 自定义空行数量
markdown-formatter format example.md \
  --heading-blank-lines-before 2 \
  --heading-blank-lines-after 2
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 默认配置
result = engine.format(
    content,
    enabled_rules=["heading-blank-lines"]
)

# 自定义配置
result = engine.format(
    content,
    enabled_rules=["heading-blank-lines"],
    heading_blank_lines_before=2,
    heading_blank_lines_after=2
)
```

## 规则细节

### 标准化内容

| 位置 | 行为 | 说明 |
|------|------|------|
| 标题前 | 添加/删除空行至指定数量 | 默认 1 个 |
| 标题后 | 添加/删除空行至指定数量 | 默认 1 个 |
| 文档开头 | 不添加空行 | 第一个标题前无空行 |
| 连续标题 | 保持 0 个空行 | 标题之间不需要空行 |

### 特殊情况

```markdown
# 文档开头
没有空行，因为这是第一个标题。

## 第二个标题
在连续的标题之间，也没有空行。

## 第三个标题

但是标题和内容之间有空行。
```

## 相关规则

- [heading-space](../heading/01_heading_space.md) - # 后空格
- [heading-hierarchy](../heading/03_heading_hierarchy.md) - 标题层级
- [consecutive-blanks](../basic/03_consecutive_blanks.md) - 连续空行限制

## 不同风格的配置

### 紧凑风格（推荐）

```markdown
# 标题
内容。

## 子标题
内容。
```

```bash
--heading-blank-lines-before 1
--heading-blank-lines-after 1
```

### 宽松风格

```markdown
# 标题

内容。

## 子标题

内容。
```

```bash
--heading-blank-lines-before 2
--heading-blank-lines-after 2
```

## 预设配置

| 预设 | before | after | 说明 |
|------|--------|-------|------|
| standard | 1 | 1 | 标准配置 |
| documentation | 1 | 1 | 技术文档 |
| github | 1 | 1 | GitHub 风格 |
| quality | 1 | 1 | 质量检查 |
| writing | 1 | 1 | 写作 |
| strict | 1 | 1 | 严格模式 |

## 注意事项

- **列表中的标题**: 不会在列表中的标题周围添加空行
- **代码块内的标题**: 代码块受保护，不会被修改
- **引用块内的标题**: 会正常处理空行
- **Setext 风格**: 下划线风格的标题也会处理

## 技术细节

- **规则ID**: `heading-blank-lines`
- **类别**: `RuleCategory.HEADING`
- **默认启用**: 是
- **自动修复**: 是
- **配置选项**:
  - `heading_blank_lines_before`: 默认 1
  - `heading_blank_lines_after`: 默认 1

## 执行顺序

```
1. trailing-spaces
2. heading-space
3. heading-blank-lines    ← 此规则
4. list-marker-style
...
```

在 `heading-space` 之后执行，确保标题格式正确后再处理空行。

## 与 consecutive-blanks 的区别

| 规则 | 作用范围 | 目的 |
|------|---------|------|
| heading-blank-lines | 标题周围 | 确保标题有合适的间距 |
| consecutive-blanks | 全文档 | 限制任意位置的连续空行 |

两者协同工作：`heading-blank-lines` 先设置标题周围的空行，然后 `consecutive-blanks` 清理文档中其他多余的连续空行。

## 示例对比

### 输入

```markdown
#标题
内容一。


##子标题
内容二。


###三级标题
内容三。

####四级标题
内容四。
```

### 输出

```markdown
# 标题

内容一。

## 子标题

内容二。

### 三级标题

内容三。

#### 四级标题

内容四。
```

变化说明：
1. `heading-space` 修复：`#标题` → `# 标题`
2. `heading-blank-lines` 添加：标题前后空行
3. `consecutive-blanks` 清理：其他多余空行

## 最佳实践

1. **保持一致性**: 整个文档使用相同的空行配置
2. **遵循项目规范**: 根据项目或出版方要求调整配置
3. **合理间距**: 1-2 个空行是合适的，过多会分散注意力
4. **利用预设**: 使用预设而不是自定义配置
