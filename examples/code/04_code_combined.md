---
rule: code-combined
category: code
type: combined
difficulty: intermediate
description: 所有代码规则组合示例
tags: [code, combined, complete]
---

# 代码规则组合示例

## 规则说明

此示例展示所有代码相关规则如何协同工作：
- `code-fence-style` - 统一代码围栏样式
- `code-fence-spacing` - 代码块周围空行
- `unwrapped-code` - 检测未包装的代码

## 输入示例 (格式化前)

````markdown
# 代码示例集

Python 示例：

~~~python
def hello():
    print("Hello")~~~

命令示例：
运行 npm install 安装依赖

配置文件：
database:
  host: localhost
  port: 5432

更多代码：
```javascript
function hi() {
    console.log("Hi");
}
```

API 端点：
GET https://api.example.com/users
POST https://api.example.com/users
````

## 格式化后 + 检查结果

````markdown
# 代码示例集

Python 示例：

```python
def hello():
    print("Hello")
```

命令示例：
运行 `npm install` 安装依赖

配置文件：

```yaml
database:
  host: localhost
  port: 5432
```

更多代码：

```javascript
function hi() {
    console.log("Hi");
}
```

API 端点：

```http
GET https://api.example.com/users
POST https://api.example.com/users
```
````

## 检查报告

```
⚠️  Line 7: Possible unwrapped command: npm install
⚠️  Line 10: Possible unwrapped YAML configuration
⚠️  Line 22: Possible unwrapped API endpoints
```

## 应用的修复

| 行号 | 原始问题 | 修复规则 | 修复后 |
|------|---------|---------|--------|
| 3-5 | `~~~python` → ` ```python` | code-fence-style | 统一为反引号 |
| 4 | 代码块前后缺少空行 | code-fence-spacing | 添加空行 |
| 7 | 命令未包装 | unwrapped-code | ⚠️ 检测到，需手动修复 |
| 10 | YAML 未包装 | unwrapped-code | ⚠️ 检测到，需手动修复 |
| 13-17 | 样式混合 | code-fence-style | 统一为反引号 |
| 14 | 代码块前后缺少空行 | code-fence-spacing | 添加空行 |
| 22 | API 端点未包装 | unwrapped-code | ⚠️ 检测到，需手动修复 |

## 使用方法

### CLI

```bash
# 使用 documentation 预设（包含所有代码规则）
markdown-formatter format example.md --preset documentation

# 检查模式（检测未包装代码）
markdown-formatter format example.md --check --preset documentation

# 查看详细报告
markdown-formatter format example.md --check --format markdown
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(
    content,
    **{
        "enabled_rules": [
            "code-fence-style",
            "code-fence-spacing",
            "unwrapped-code"
        ],
        "code_fence_style": "```"
    }
)

# 查看修复
if result.has_changes:
    print(f"应用规则: {result.applied_rules}")
    print(f"修改行数: {len(result.changed_lines)}")

# 查看检测到的问题
for issue in result.lint_results:
    print(f"行 {issue.line}: {issue.message}")
```

## 规则执行顺序

```
1. code-fence-style         # 先统一围栏样式（~~~ → ```）
2. code-fence-spacing       # 调整空行
3. trailing-spaces
4. heading-space
...
23. unwrapped-code          # 最后检测未包装内容
```

## 不同预设的代码规则

| 预设 | fence-style | fence-spacing | unwrapped-code |
|------|-------------|---------------|----------------|
| standard | ✅ | ✅ | ❌ |
| documentation | ✅ | ✅ | ✅ |
| github | ✅ | ✅ | ❌ |
| quality | ✅ | ✅ | ✅ |
| strict | ✅ | ✅ | ❌ |
| ieee | ✅ | ✅ | ❌ |
| acm | ✅ | ✅ | ❌ |
| apa | ✅ | ✅ | ❌ |

## 相关规则

- [code-fence-style](../code/01_code_fence_style.md)
- [code-fence-spacing](../code/02_code_fence_spacing.md)
- [unwrapped-code](../code/03_unwrapped-code.md)

## 典型工作流程

### 1. 编写文档

```markdown
# API 文档

使用命令 curl -X GET https://api.example.com
```

### 2. 格式化

```bash
markdown-formatter format api.md --preset documentation
```

### 3. 查看检查结果

```
⚠️  Line 4: Possible unwrapped command
⚠️  Line 4: Possible unwrapped URL
```

### 4. 手动修复

```markdown
# API 文档

使用命令：

```bash
curl -X GET https://api.example.com
```
```

### 5. 再次格式化

```bash
markdown-formatter format api.md --preset documentation
```

## 完整示例

### 修复前

````markdown
# 技术文档

## 安装

~~~bash
npm install~~~

## 配置

创建 config.json：
{
  "name": "myapp",
  "version": "1.0.0"
}

## 运行

运行 node index.js 启动服务器

访问 http://localhost:3000

## API

~~~
GET /api/users
POST /api/users
~~~
````

### 修复后

````markdown
# 技术文档

## 安装

```bash
npm install
```

## 配置

创建 `config.json`：

```json
{
  "name": "myapp",
  "version": "1.0.0"
}
```

## 运行

运行以下命令启动服务器：

```bash
node index.js
```

访问 <http://localhost:3000>

## API

```http
GET /api/users
POST /api/users
```
````

## 最佳实践

1. **使用 documentation 预设**: 包含所有代码规则
2. **检查模式**: 在 CI 中使用 `--check` 模式
3. **手动修复**: unwrapped-code 检测到的问题需要手动判断
4. **一致的语言**: 始终指定代码块的语言
5. **适当空行**: 代码块周围保持空行

## 检查清单

- [ ] 所有代码块使用相同的围栏样式（推荐 ```）
- [ ] 代码块前后有 1 个空行
- [ ] URL 使用链接格式或行内代码
- [ ] 命令行示例在代码块中
- [ ] 代码片段使用行内代码或代码块
- [ ] 配置文件示例在代码块中
- [ ] 所有代码块都指定了语言标识符

## 技术规范

### 代码块语言标识符

````markdown
```bash       # Shell/Bash 脚本
```sh         # Shell 脚本
```python     # Python
```javascript # JavaScript
```js         # JavaScript（简写）
```typescript # TypeScript
```ts         # TypeScript（简写）
```java       # Java
```cpp        # C++
```c          # C
```go         # Go
```rust       # Rust
```ruby       # Ruby
```php        # PHP
```html       # HTML
```css        # CSS
```scss       # SCSS
```sql        # SQL
```yaml       # YAML
```yml        # YAML（简写）
```json       # JSON
```xml        # XML
```markdown   # Markdown
```md         # Markdown（简写）
```text       # 纯文本（无高亮）
```           # 无语言（默认）
````

## 验证命令

```bash
# 检查代码格式
markdown-formatter format **/*.md --check --preset documentation

# 统计问题
markdown-formatter format **/*.md --check --preset documentation | grep "unwrapped-code"

# 生成报告
markdown-formatter format **/*.md --check --format markdown --output report.md
```
