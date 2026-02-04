---
rule: code-fence-style
category: code
type: fix
difficulty: basic
description: 统一代码围栏样式
tags: [code, formatting, basic]
---

# Code Fence Style 规则示例

## 规则说明

`code-fence-style` 规则统一代码块的围栏样式，可以选择使用 ` ``` `（反引号）或 `~~~`（波浪线）。

## 输入示例 (格式化前)

````markdown
# 代码示例

使用反引号：

```python
def hello():
    print("Hello")
```

使用波浪线：

~~~javascript
function hello() {
    console.log("Hello");
}
~~~

混合使用：

~~~ruby
puts "Hello"
~~~

```bash
echo "Hello"
```
````

## 输出示例 (格式化后)

````markdown
# 代码示例

使用反引号：

```使用波浪线：

```javascript
function hello() {
    console.log("Hello");
}
```

混合使用：

```ruby
puts "Hello"
```

```bash
echo "Hello"
```
````

## 使用方法

### CLI

```bash
# 使用默认样式（```）
markdown-formatter format example.md --preset standard

# 显式指定反引号样式
markdown-formatter format example.md --code-fence-style "```"

# 指定波浪线样式
markdown-formatter format example.md --code-fence-style "~~~"
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 使用反引号（默认）
result = engine.format(
    content,
    enabled_rules=["code-fence-style"],
    code_fence_style="```"
)

# 使用波浪线
result = engine.format(
    content,
    enabled_rules=["code-fence-style"],
    code_fence_style="~~~"
)
```

## 样式对比

| 样式 | 符号 | 优点 | 缺点 | 推荐度 |
|------|------|------|------|--------|
| 反引号 | ` ``` ` | **最常用**、兼容性最好 | 需要转义 | ⭐⭐⭐⭐⭐ |
| 波浪线 | `~~~` | 不需要转义 | 较少见 | ⭐⭐⭐ |

## 不同预设的配置

| 预设 | code_fence_style | 说明 |
|------|-----------------|------|
| standard | ` ``` ` | 标准配置 |
| documentation | ` ``` ` | 技术文档 |
| github | ` ``` ` | GitHub 风格 |
| quality | ` ``` ` | 质量检查 |
| strict | ` ``` ` | 严格模式 |
| ieee | ` ``` ` | IEEE 论文 |
| acm | ` ``` ` | ACM 论文 |
| apa | ` ``` ` | APA 论文 |

## 相关规则

- [code-fence-spacing](../code/02_code_fence_spacing.md) - 代码块空行
- [unwrapped-code](../code/03_unwrapped_code.md) - 未包装代码检测

## 注意事项

- **需要配对**: 开始和结束标记必须匹配
- **不修改代码内容**: 只修改围栏样式，代码内容保持不变
- **语言标识符**: 保留原有的语言标识符（如 `python`、`javascript`）
- **缩进代码块**: 不影响缩进代码块（4空格缩进）

## 为什么推荐使用反引号？

1. **最通用**: 所有 Markdown 解析器都支持
2. **GitHub 标准**: GitHub 和大多数平台使用
3. **编辑器支持**: 大多数编辑器语法高亮支持
4. **习惯性**: 最常见的代码块标记方式

## 代码块类型

### 类型 1: 围栏代码块（此规则处理）

````markdown
```python
code here
```
````

### 类型 2: 缩进代码块（不处理）

```markdown
    indented code here
    indented code here
```

## 特殊情况处理

### 包含反引号的代码

```markdown
# 输入（使用波浪线避免转义）
~~~
This code has `backticks` inside
~~~

# 输出（如果配置为 ```）
```python
This code has `backticks` inside
```
```

### 嵌套代码块

```markdown
# 输入
```markdown
```python
code
```
```
```

# 输出
```markdown
```python
code
```
```
```

## 技术细节

- **规则ID**: `code-fence-style`
- **类别**: `RuleCategory.CODE`
- **默认启用**: 是
- **自动修复**: 是
- **配置选项**: `code_fence_style` (默认: ` ``` `)
- **执行顺序**: 第一个执行，为其他规则准备标准格式

## 执行顺序

此规则是**第一个**执行的规则：

```
1. code-fence-style     ← 首先统一代码块样式
2. code-fence-spacing
3. trailing-spaces
4. heading-space
...
```

这样确保所有后续规则处理的是统一格式的代码块。

## 转义问题

### 使用反引号时

如果代码块中包含反引号，需要使用更多的反引号：

````markdown
````markdown
Here's a code block with ```backticks``` inside.
````
````

### 使用波浪线时

无需转义：

```markdown
~~~
Here's a code block with ```backticks``` inside.
~~~
```

## 最佳实践

1. **统一使用反引号**: 除非代码块本身包含大量反引号
2. **指定语言**: 始终包含语言标识符以启用语法高亮
3. **特殊内容**: 代码块中包含大量反引号时考虑使用波浪线
4. **编辑器支持**: 配置编辑器自动插入配对的围栏

## 语言标识符

```markdown
# 常见语言
```python
```javascript
```java
```cpp
```bash
```yaml
```json
```markdown
```text
```

## 完整示例

### 输入（混合样式）

````markdown
# 代码示例

Python 示例：

~~~python
def hello():
    print("Hello, World!")
~~~

JavaScript 示例：

```javascript
function hello() {
    console.log("Hello, World!");
}
```

Bash 示例：

~~~bash
echo "Hello, World!"
~~~
````

### 输出（统一为反引号）

````markdown
# 代码示例

Python 示例：

```python
def hello():
    print("Hello, World!")
```

JavaScript 示例：

```javascript
function hello() {
    console.log("Hello, World!");
}
```

Bash 示例：

```bash
echo "Hello, World!"
```
````

## 验证检查表

- [ ] 所有代码块使用相同的围栏样式
- [ ] 围栏正确配对
- [ ] 包含适当的语言标识符
- [ ] 代码块内容未被修改
- [ ] 特殊字符正确处理
