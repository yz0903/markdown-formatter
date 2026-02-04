---
rule: unwrapped-code
category: code
type: check
difficulty: intermediate
description: 检测可能需要包装为代码块的内容
tags: [code, check, quality]
---

# Unwrapped Code 规则示例

## 规则说明

`unwrapped-code` 规则检测文档中可能应该包装为代码块但未包装的内容。这是一个检查规则，不会自动修改内容。

## 输入示例

```markdown
# API 使用说明

要调用 API，使用以下 URL：
https://api.example.com/v1/users

JSON 响应格式：
{"status": "ok", "data": [...]}

命令行示例：
curl -X POST https://api.example.com/v1/users \
  -H "Content-Type: application/json" \
  -d '{"name": "John"}'

配置文件内容：
server:
  host: localhost
  port: 8080
```

## 检查结果

使用 `--check` 模式：

```
⚠️  Line 5: Possible unwrapped URL: https://api.example.com/v1/users
⚠️  Line 8: Possible unwrapped JSON code
⚠️  Line 10-12: Possible unwrapped shell command
⚠️  Line 14-17: Possible unwrapped YAML configuration
```

## 使用方法

### CLI

```bash
# 检查模式
markdown-formatter format example.md --check --enable unwrapped-code

# 在 documentation 预设中启用
markdown-formatter format example.md --preset documentation

# 输出详细报告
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
    enabled_rules=["unwrapped-code"]
)

# 检查结果
for issue in result.lint_results:
    if issue.rule_id == "unwrapped-code":
        print(f"行 {issue.line}: {issue.message}")
```

## 检测模式

### 模式 1: URL

```markdown
# 检测到 ⚠️
访问 https://example.com/api 获取更多信息。

# 建议修复 ✅
访问 `https://example.com/api` 获取更多信息。

# 或使用链接
访问 <https://example.com/api> 获取更多信息。
```

### 模式 2: JSON/代码片段

```markdown
# 检测到 ⚠️
返回格式是 {"status": "ok", "count": 5}

# 建议修复 ✅
返回格式是 `{"status": "ok", "count": 5}`

# 或使用代码块
返回格式是：
```json
{"status": "ok", "count": 5}
```
```

### 模式 3: Shell 命令

```markdown
# 检测到 ⚠️
运行命令 npm install --save axios

# 建议修复 ✅
运行命令：
```bash
npm install --save axios
```
```

### 模式 4: 配置文件

```markdown
# 检测到 ⚠️
配置如下：
database:
  host: localhost
  port: 5432

# 建议修复 ✅
配置如下：
```yaml
database:
  host: localhost
  port: 5432
```
```

## 检测规则

| 模式 | 正则表达式 | 触发条件 |
|------|-----------|---------|
| URL | `https?://[^\s]+` | 行内包含 HTTP(S) URL |
| JSON | `\{[\s\S]*?\}` | 花括号包裹的对象 |
| 命令 | `^[A-Z][a-z]+\s+[\w\-]+` | 常见命令开头 |
| 配置 | `^\w+:\s+\w+` | 键值对格式 |

## 不同预设的配置

| 预设 | 是否启用 | 说明 |
|------|---------|------|
| standard | ❌ | 标准配置 |
| **documentation** | **✅** | 技术文档（推荐） |
| github | ❌ | GitHub 风格 |
| quality | ✅ | 质量检查 |
| strict | ❌ | 严格模式 |

## 相关规则

- [code-fence-style](../code/01_code_fence_style.md) - 统一代码围栏样式
- [code-fence-spacing](../code/02_code_fence_spacing.md) - 代码块空行

## 注意事项

- **仅检测，不修改**: 这是一个检查规则
- **误报可能**: 某些 URL 或代码可能是正常的文本
- **代码块内不检测**: 代码块内的内容不会被检测
- **上下文重要**: 需要根据上下文判断是否真的需要包装

## 技术细节

- **规则ID**: `unwrapped-code`
- **类别**: `RuleCategory.CODE`
- **默认启用**: 是（在 documentation 和 quality 预设中）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.INFO`

## 修复建议

### URL 的处理

```markdown
# 方案 1: 行内代码
访问 `https://api.example.com` 获取 API 文档。

# 方案 2: Markdown 链接
访问 [API 文档](https://api.example.com) 获取更多信息。

# 方案 3: 自动链接
访问 <https://api.example.com> 获取 API 文档。

# 方案 4: 代码块
```bash
curl https://api.example.com
```
```

### 代码片段的处理

```markdown
# 方案 1: 行内代码
使用 `npm install` 安装依赖。

# 方案 2: 代码块
安装步骤：
```bash
npm install
npm start
```

# 方案 3: 列表 + 代码
- 安装：`npm install`
- 运行：`npm start`
```

## 常见场景

### 场景 1: API 文档

```markdown
## API 端点

# ❌ 不推荐
GET https://api.example.com/v1/users
POST https://api.example.com/v1/users

# ✅ 推荐
```http
GET https://api.example.com/v1/users HTTP/1.1
Authorization: Bearer {token}

POST https://api.example.com/v1/users HTTP/1.1
Content-Type: application/json
```
```

### 场景 2: 配置说明

```markdown
# ❌ 不推荐
设置环境变量 NODE_ENV=production

# ✅ 推荐
设置环境变量：
```bash
export NODE_ENV=production
```
```

### 场景 3: 代码示例

```markdown
# ❌ 不推荐
Python 代码是 print("Hello")

# ✅ 推荐
Python 代码：
```python
print("Hello")
```
```

## 最佳实践

1. **URL 处理**:
   - 使用 Markdown 链接 `[文本](URL)`
   - 或使用行内代码 `` `URL` ``
   - 可点击的链接提供更好体验

2. **命令行**:
   - 始终使用代码块
   - 指定语言（bash/shell）
   - 包含完整的命令

3. **代码片段**:
   - 短片段用行内代码
   - 多行用代码块
   - 指定正确的语言

4. **配置文件**:
   - 使用代码块
   - 指定格式（yaml/json/toml）
   - 完整的示例

## 验证检查表

- [ ] 所有 URL 都有适当的格式（链接或代码）
- [ ] 命令行示例都在代码块中
- [ ] 代码片段使用行内代码或代码块
- [ ] 配置文件示例在代码块中
- [ ] JSON/XML 等数据结构在代码块中

## 完整示例

### 修复前

```markdown
# 安装指南

下载地址：https://example.com/download

安装后，运行 node server.js 启动服务器。

配置文件是：
{
  "port": 3000,
  "host": "localhost"
}

访问 http://localhost:3000 查看结果。
```

### 修复后

```markdown
# 安装指南

下载地址：<https://example.com/download>

安装后，运行以下命令启动服务器：

```bash
node server.js
```

配置文件 `config.json`：

```json
{
  "port": 3000,
  "host": "localhost"
}
```

访问 <http://localhost:3000> 查看结果。
```
