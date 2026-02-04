---
rule: code-fence-spacing
category: code
type: fix
difficulty: basic
description: 代码块周围添加空行
tags: [code, formatting, basic]
---

# Code Fence Spacing 规则示例

## 规则说明

`code-fence-spacing` 规则确保代码块前后有适当的空行，提高文档的可读性。

## 输入示例 (格式化前)

````markdown
# 代码示例

这是一段文本。
```python
def hello():
    print("Hello")
```
继续文本。
## 另一个标题
```javascript
console.log("Hi");
```
结束。
````

## 输出示例 (格式化后)

````markdown
# 代码示例

这是一段文本。
```继续文本。

## 另一个标题

```javascript
console.log("Hi");
```

结束。
````

## 使用方法

### CLI

```bash
# 使用 standard 预设（包含 code-fence-spacing）
markdown-formatter format example.md --preset standard

# 仅启用此规则
markdown-formatter format example.md --enable code-fence-spacing
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(
    content,
    enabled_rules=["code-fence-spacing"]
)

print(result.formatted)
```

## 规则详情

### 标准化内容

| 位置 | 行为 | 说明 |
|------|------|------|
| 代码块前 | 添加 1 个空行 | 除非前面是标题或空行 |
| 代码块后 | 添加 1 个空行 | 除非后面是空行或文档结尾 |
| 连续代码块 | 代码块之间有空行 | 保持代码块分隔 |

### 特殊情况

#### 代码块在标题后

```markdown
# 输入
## 标题
```python
code
```

# 输出
## 标题

```python
code
```
```

#### 连续代码块

```markdown
# 输入
```python
code1
```
```javascript
code2
```

# 输出
```python
code1
```

```javascript
code2
```
```

## 不同预设的配置

| 预设 | 是否启用 | 说明 |
|------|---------|------|
| standard | ✅ | 标准配置 |
| documentation | ✅ | 技术文档 |
| github | ✅ | GitHub 风格 |
| quality | ✅ | 质量检查 |
| strict | ✅ | 严格模式 |
| ieee | ✅ | IEEE 论文 |
| acm | ✅ | ACM 论文 |
| apa | ✅ | APA 论文 |

## 相关规则

- [code-fence-style](../code/01_code_fence_style.md) - 统一代码围栏样式
- [unwrapped-code](../code/03_unwrapped_code.md) - 未包装代码检测

## 注意事项

- **不修改代码内容**: 只添加或删除代码块外部的空行
- **标题后的代码块**: 会添加空行（配合 heading-blank-lines）
- **列表中的代码块**: 列表项内的代码块不强制添加空行
- **文档开头**: 第一个代码块前不添加空行

## 技术细节

- **规则ID**: `code-fence-spacing`
- **类别**: `RuleCategory.CODE`
- **默认启用**: 是
- **自动修复**: 是
- **执行顺序**: 第 2 个执行（在 code-fence-style 之后）

## 执行顺序

```
1. code-fence-style     # 先统一围栏样式
2. code-fence-spacing   ← 此规则
3. trailing-spaces
4. heading-space
...
```

## 常见场景

### 场景 1: 代码块在段落中

```markdown
# 输入
请看以下代码：
```python
print("Hello")
```
代码很简单。

# 输出
请看以下代码：

```python
print("Hello")
```

代码很简单。
```

### 场景 2: 代码块在列表中

```markdown
# 输入
- 示例代码：
```python
code
```
- 另一个示例

# 输出
- 示例代码：

  ```python
  code
  ```

- 另一个示例
```

### 场景 3: 多个连续代码块

```markdown
# 输入
## 代码示例
```python
def func():
    pass
```
```javascript
function func() {
}
```
## 说明
代码示例

# 输出
## 代码示例

```python
def func():
    pass
```

```javascript
function func() {
}
```

## 说明

代码示例
```

## 为什么代码块周围需要空行？

1. **可读性**: 空行让代码块与文本明确分隔
2. **Markdown 规范**: 某些解析器要求空行以正确渲染
3. **编辑器支持**: 更好的语法高亮和编辑体验
4. **一致性**: 统一全文档的代码块格式

## 最佳实践

1. **始终添加空行**: 代码块前后都应该有空行
2. **标题后的代码**: 也应该添加空行（与标题空行分开）
3. **连续代码块**: 代码块之间保留空行
4. **代码块内**: 不要在代码块内容前后添加空行

## 与其他规则的交互

### 与 heading-blank-lines

```markdown
# 输入
## 标题
```python
code
```

# 输出（两个规则都生效）
## 标题

```python
code
```
```

### 与 consecutive-blanks

```markdown
# 输入
文本



```python
code
```



文本

# 输出
文本

```python
code
```

文本
```

## 完整示例

### 输入

````markdown
# API 文档

## 安装

使用 npm 安装：

```bash
npm install mylib
```

## 使用方法

导入库：

```javascript
import mylib from 'mylib';
```

初始化：

```python
import mylib
lib = mylib.Client()
```

## 示例代码

完整的示例：

```python
# 配置
config = {
    'api_key': 'xxx'
}

# 初始化
client = mylib.Client(config)

# 调用
result = client.call('method')
```

## 相关链接

- [文档](https://example.com)
```[文档链接]
```- [GitHub](https://github.com)
````

### 输出

````markdown
# API 文档

## 安装

使用 npm 安装：

```bash
npm install mylib
```

## 使用方法

导入库：

```javascript
import mylib from 'mylib';
```

初始化：

```python
import mylib
lib = mylib.Client()
```

## 示例代码

完整的示例：

```python
# 配置
config = {
    'api_key': 'xxx'
}

# 初始化
client = mylib.Client(config)

# 调用
result = client.call('method')
```

## 相关链接

- [文档](https://example.com)
- [GitHub](https://github.com)
````

## 验证检查表

- [ ] 代码块前有 1 个空行
- [ ] 代码块后有 1 个空行
- [ ] 连续代码块之间有空行
- [ ] 代码块内容前后无多余空行
- [ ] 标题后的代码块也有空行
