---
rule: blockquote-space
category: blockquote
type: fix
difficulty: basic
description: 确保 > 后有空格
tags: [blockquote, formatting, basic]
---

# Blockquote Space 规则示例

## 规则说明

`blockquote-space` 规则确保引用块的 `>` 符号后有一个空格，这是 Markdown 标准语法要求。

## 输入示例 (格式化前)

```markdown
# 引用示例

>这是一段没有空格的引用。
>另一行也没有空格。
>>这是嵌套引用，也没有空格。

>这是有正确空格的引用。

>这是第一段引用。
>这是第二段引用。
```

## 输出示例 (格式化后)

```markdown
# 引用示例

>这是一段没有空格的引用。
>另一行也没有空格。
>>这是嵌套引用，也没有空格。

>这是有正确空格的引用。

>这是第一段引用。
>这是第二段引用。
```## 使用方法

### CLI

```bash
# 使用 standard 预设（包含 blockquote-space）
markdown-formatter format example.md --preset standard

# 仅启用此规则
markdown-formatter format example.md --enable blockquote-space
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(
    content,
    enabled_rules=["blockquote-space"]
)

print(result.formatted)
```

## 修复示例对比

| 输入 | 输出 | 说明 |
|------|------|------|
| `>引用内容` | `> 引用内容` | 添加空格 |
| `>>嵌套引用` | `> > 嵌套引用` | 每层都添加空格 |
| `> 引用内容` | `> 引用内容` | 已有空格，保持不变 |
| `>  多个空格` | `>  多个空格` | 多个空格保持不变 |

## 嵌套引用

### 单行嵌套

```markdown
# 输入
>> 二级引用
>>> 三级引用

# 输出
> > 二级引用
> > > 三级引用
```

### 多行嵌套

```markdown
# 输入
>>一级引用
>>继续
>>>二级引用
>>>继续

# 输出
> > 一级引用
> > 继续
> > > 二级引用
> > > 继续
```

## 相关规则

- [heading-space](../heading/01_heading_space.md) - # 后空格
- [code-fence-spacing](../code/02_code_fence_spacing.md) - 代码块空行

## 预设配置

| 预设 | 是否启用 | 说明 |
|------|---------|------|
| standard | ✅ | 标准配置 |
| documentation | ✅ | 技术文档 |
| github | ✅ | GitHub 风格 |
| quality | ❌ | 质量检查（不包含） |
| writing | ❌ | 写作（不包含） |
| strict | ✅ | 严格模式 |
| ieee | ✅ | IEEE 论文 |
| acm | ✅ | ACM 论文 |
| apa | ✅ | APA 论文 |

## 注意事项

- **仅修复 `>` 后缺少空格**: 不处理多余的空格
- **嵌套引用**: 每层 `>` 后都会添加空格
- **代码块内不生效**: 代码块受保护
- **列表中的引用**: 会正常处理

## 技术细节

- **规则ID**: `blockquote-space`
- **类别**: `RuleCategory.BLOCKQUOTE`
- **默认启用**: 是（在大多数预设中）
- **自动修复**: 是
- **检查报告**: 否（仅修复）
- **正则模式**: `^(>+)\s*[^>\s]`

## 为什么需要 > 后的空格？

1. **标准语法**: CommonMark 要求 `>` 后有空格
2. **渲染正确**: 没有空格可能导致渲染异常
3. **可读性**: 明确区分引用标记和内容
4. **一致性**: 保持文档风格统一

## 常见错误示例

### 错误写法 ❌

```markdown
>这是错误的引用
>>这是错误的嵌套引用
```

### 正确写法 ✅

```markdown
> 这是正确的引用
> > 这是正确的嵌套引用
```

## 引用块中的其他元素

### 引用中包含列表

```markdown
# 输入
>- 无序列表项
>- 另一个项

# 输出
> - 无序列表项
> - 另一个项
```

### 引用中包含代码

```markdown
# 输入
>`inline code`
>```
>code block
>```

# 输出
> `inline code`
>
> ```
> code block
> ```
```

### 引用中包含标题

```markdown
# 输入
>## 标题
>内容

# 输出
> ## 标题
> 内容
```

## 复杂示例

### 输入（多种问题）

```markdown
>第一段引用
>继续第一段
>>嵌套引用
>>继续嵌套

>第二段引用
>- 列表项一
>- 列表项二

>## 标题
>内容
```

### 输出

```markdown
> 第一段引用
> 继续第一段
> > 嵌套引用
> > 继续嵌套

> 第二段引用
> - 列表项一
> - 列表项二

> ## 标题
> 内容
```

## 与其他规则的交互

### 与 list-marker-style

```markdown
# 输入
>- 项目一
>+ 项目二

# 输出（两个规则都生效）
> - 项目一
> - 项目二
```

### 与 heading-space

```markdown
# 输入
># 标题
>内容

# 输出（两个规则都生效）
> # 标题
> 内容
```

## 最佳实践

1. **输入时注意**: 输入 `>` 后立即按空格键
2. **编辑器配置**: 使用支持 Markdown 的编辑器
3. **自动格式化**: 配置保存时自动运行
4. **Lint 检查**: 在 CI 中检查此规则

## 完整工作流

```bash
# 1. 检查文档
markdown-formatter format example.md --check

# 2. 格式化文档
markdown-formatter format example.md --preset standard

# 3. 批量处理
markdown-formatter format **/*.md --preset standard

# 4. CI 集成
markdown-formatter format **/*.md --check --preset strict
```

## 验证检查表

- [ ] 所有 `>` 后都有空格
- [ ] 嵌套引用每层 `>` 后都有空格
- [ ] 引用块内的其他元素格式正确
- [ ] 引用块之间有适当的空行分隔
