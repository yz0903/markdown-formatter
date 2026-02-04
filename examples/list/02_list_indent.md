---
rule: list-indent
category: list
type: fix
difficulty: intermediate
description: 标准化列表缩进
tags: [list, formatting, intermediate]
---

# List Indent 规则示例

## 规则说明

`list-indent` 规则标准化列表的缩进，确保所有列表项（包括嵌套列表）使用一致的缩进空格数。

## 输入示例 (格式化前)

```markdown
# 功能列表

- 功能一
- 功能二
  - 子功能 2.1
  - 子功能 2.2
    - 深层功能 2.2.1
- 功能三
   - 子功能 3.1（缩进不一致）
- 功能四
  - 子功能 4.1
```

## 输出示例 (格式化后)

```markdown
# 功能列表

- 功能一
- 功能二
  - 子功能 2.1
  - 子功能 2.2
    - 深层功能 2.2.1
- 功能三
  - 子功能 3.1（缩进不一致）
- 功能四
  - 子功能 4.1
```## 使用方法

### CLI

```bash
# 使用默认缩进（2 个空格）
markdown-formatter format example.md --preset documentation

# 自定义缩进为 4 个空格
markdown-formatter format example.md --list-indent-size 4

# 使用 tab 字符（不推荐，但支持）
markdown-formatter format example.md --list-indent-size 0
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 默认缩进（2 个空格）
result = engine.format(
    content,
    enabled_rules=["list-indent"],
    list_indent_size=2
)

# 自定义缩进
result = engine.format(
    content,
    enabled_rules=["list-indent"],
    list_indent_size=4
)
```

## 缩进规则

### 标准缩进（2 个空格）- 推荐

```markdown
- 一级项
  - 二级项
    - 三级项
      - 四级项
```

### 4 空格缩进

```markdown
- 一级项
    - 二级项
        - 三级项
            - 四级项
```

## 缩进层级计算

```
缩进空格数 = 层级 × list_indent_size

例如 list_indent_size = 2:
- 层级 1: 0 空格
- 层级 2: 2 空格
- 层级 3: 4 空格
- 层级 4: 6 空格
```

## 不同预设的配置

| 预设 | list_indent_size | 说明 |
|------|-----------------|------|
| standard | 2 | 标准配置 |
| **documentation** | **2** | 技术文档（推荐） |
| **github** | **2** | GitHub 风格 |
| quality | 2 | 质量检查 |
| strict | 2 | 严格模式 |
| ieee | 2 | IEEE 论文 |
| acm | 2 | ACM 论文 |
| apa | 2 | APA 论文 |

## 相关规则

- [list-marker-style](../list/01_list_marker_style.md) - 统一列表标记
- [nested-lists](../list/03_nested_lists.md) - 嵌套列表处理
- [blockquote-space](../blockquote/01_blockquote_space.md) - 引用空格

## 注意事项

- **仅处理空格缩进**: 不处理 Tab 缩进
- **基于层级检测**: 自动识别列表层级并应用对应缩进
- **保护代码块**: 代码块内的列表不会被修改
- **列表内容换行**: 如果列表内容换行，需要对齐

## 列表内容换行缩进

当列表内容跨越多行时：

```markdown
# 推荐：悬挂缩进
- 这是一个很长的列表项，需要换行显示
  换行后应该与列表标记后的内容对齐

# 不推荐：与列表标记对齐
- 这是一个很长的列表项，需要换行显示
换行后不应该与列表标记对齐
```

## 技术细节

- **规则ID**: `list-indent`
- **类别**: `RuleCategory.LIST`
- **默认启用**: 是（在 documentation 预设中）
- **自动修复**: 是
- **配置选项**: `list_indent_size` (默认: 2)

## 复杂示例

### 输入（缩进混乱）

```markdown
- 一级
  - 二级
  - 二级
     - 三级（3个空格）
    - 三级（4个空格）
  - 二级
      - 四级（6个空格）
- 一级
 - 二级（1个空格）
```

### 输出（标准化）

```markdown
- 一级
  - 二级
  - 二级
    - 三级
    - 三级
  - 二级
    - 三级
      - 四级
- 一级
  - 二级
```

## 有序列表的缩进

```markdown
# 输入
1. 第一项
   1.1 子项
  1.1 子项（缩进不一致）

# 输出
1. 第一项
  1.1 子项
  1.1 子项
```

## 混合列表类型

```markdown
# 无序 + 有序列表
- 无序项
  1. 有序子项
  2. 有序子项
- 无序项
  - 无序子项
```

## 最佳实践

1. **使用 2 空格缩进**: 这是最通用和推荐的做法
2. **保持一致性**: 整个文档使用相同的缩进
3. **编辑器配置**: 设置编辑器将 Tab 转换为 2 空格
4. **避免深层嵌套**: 超过 4 层的嵌套难以阅读
5. **使用列表标记**: 嵌套时可以交替使用不同的列表标记

## 编辑器配置

### VS Code

```json
{
  "editor.tabSize": 2,
  "editor.insertSpaces": true,
  "editor.detectIndentation": false
}
```

### Vim

```vim
set tabstop=2
set shiftwidth=2
set expandtab
```

## 验证检查表

- [ ] 一级列表无缩进（从行首开始）
- [ ] 二级列表缩进 2 个空格
- [ ] 三级列表缩进 4 个空格
- [ ] 四级及更深列表每层增加 2 个空格
- [ ] 同级列表项缩进一致
- [ ] 列表内容换行后正确对齐

## 故障排除

### 问题：列表渲染不正确

可能原因：
- 缩进不一致
- 列表标记后缺少空格
- 混用 Tab 和空格

解决方案：
- 运行 `list-indent` 规则
- 检查 `list-marker-style` 规则

### 问题：深层嵌套难以阅读

建议：
- 重构文档结构
- 减少嵌套层级
- 使用子标题替代深层列表

## 完整工作流

```bash
# 1. 统一列表标记
markdown-formatter format example.md --list-marker "-"

# 2. 标准化缩进
markdown-formatter format example.md --list-indent-size 2

# 3. 检查结果
markdown-formatter format example.md --check

# 4. 使用预设一键完成
markdown-formatter format example.md --preset documentation
```
