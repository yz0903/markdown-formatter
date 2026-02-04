---
rule: whitespace-combined
category: whitespace
type: fix
difficulty: basic
description: 所有空白规则的组合示例
tags: [whitespace, formatting, combined]
---

# 空白规则组合示例

## 规则说明

此示例展示所有空白规则如何协同工作：
- `trailing-spaces` - 移除行尾空格
- `eof-newline` - 确保文件以换行符结尾
- `consecutive-blanks` - 限制连续空行数

## 输入示例 (格式化前)

```markdown
# 文档标题

这是一个段落。


## 子标题



这是另一个段落。

- 列表项一
- 列表项二
- 列表项三


## 代码示例



```python
def hello():
    print("Hello")
```



最后一段内容```

## 输出示例 (格式化后)

```markdown
# 文档标题

这是一个段落。


## 子标题



这是另一个段落。

- 列表项一
- 列表项二
- 列表项三


## 代码示例



```最后一段内容

```

## 使用方法

### CLI

```bash
# 使用 standard 预设（包含所有空白规则）
markdown-formatter format example.md --preset standard

# 显式启用所有空白规则
markdown-formatter format example.md \
  --enable trailing-spaces \
  --enable eof-newline \
  --enable consecutive-blanks

# 检查模式
markdown-formatter format example.md --check
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

engine = FormatEngine()
register_all_rules(engine)

# 使用预设
result = engine.format(content, **get_preset("standard"))

# 或手动指定空白规则
result = engine.format(
    content,
    enabled_rules=[
        "trailing-spaces",
        "eof-newline",
        "consecutive-blanks"
    ]
)

# 查看修改
if result.has_changes:
    print(f"修改了 {len(result.changed_lines)} 行")
    for rule_id in result.applied_rules:
        print(f"应用规则: {rule_id}")
```

## 修改对比

| 位置 | 原始问题 | 修复规则 |
|------|---------|---------|
| 第 1 行 | 标题后有 3 个空格 | trailing-spaces |
| 第 4 行 | 2 个连续空行 | consecutive-blanks |
| 第 6 行 | 子标题后有 4 个空格 | trailing-spaces |
| 第 8 行 | 3 个连续空行 | consecutive-blanks |
| 第 10 行 | 段落末尾有空格 | trailing-spaces |
| 第 14 行 | 列表项末尾有空格 | trailing-spaces |
| 第 18 行 | 代码块前后多余空行 | consecutive-blanks |
| 第 22 行 | 代码块内行尾空格（保留） | *代码块受保护* |
| 文件末尾 | 无换行符 | eof-newline |

## 相关规则

- [trailing-spaces](../basic/01_trailing_spaces.md)
- [eof-newline](../basic/02_eof_newline.md)
- [consecutive-blanks](../basic/03_consecutive_blanks.md)

## 规则执行顺序

空白规则按以下顺序执行：

```
1. trailing-spaces      # 先清理行尾空格
2. consecutive-blanks   # 再处理连续空行
3. eof-newline          # 最后确保文件结尾
```

这个顺序确保：
- 行尾空格的删除不会影响连续空行的判断
- 连续空行的处理不会在文件末尾留下不符合规范的换行
- 最终输出符合所有空白规范

## 代码块保护

请注意，示例中的 Python 代码块**内容**（第 21-23 行）的行尾空格被保留了：

```python
def hello():
    print("Hello")
```

这是因为代码块受到保护，`trailing-spaces` 规则不会修改代码块内部的内容。如果需要清理代码块内的格式，请使用专门的代码格式化工具。

## 不同预设的差异

| 预设 | 空白规则 | max_consecutive_blank_lines |
|------|---------|----------------------------|
| standard | 全部启用 | 1 |
| documentation | 全部启用 | 1 |
| github | 全部启用 | 1 |
| quality | 全部启用 | 1 |
| writing | trailing-spaces, eof-newline | **2** |
| strict | 全部启用 | 1 |

## 最佳实践

1. **始终启用空白规则**: 它们是最基础且最安全的规则
2. **使用预设**: 预设已经配置好了合适的空白规则组合
3. **检查模式**: 在 CI/CD 中使用 `--check` 模式验证格式
4. **编辑器配置**: 配置编辑器自动移除行尾空格，减少格式化的需要

## 完整示例工作流

```bash
# 1. 检查当前文件的格式问题
markdown-formatter format example.md --check

# 2. 查看会应用哪些规则
markdown-formatter format example.md --check --verbose

# 3. 执行格式化
markdown-formatter format example.md

# 4. 批量处理整个项目
markdown-formatter format **/*.md --preset standard

# 5. 在 CI 中使用
markdown-formatter format **/*.md --check --preset strict
```
