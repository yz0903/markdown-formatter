---
rule: heading-depth
category: writing
type: check
difficulty: intermediate
description: 检查标题深度
tags: [writing, check, quality]
---

# Heading Depth 规则示例

## 规则说明

`heading-depth` 规则检查标题的深度（层级），确保不超过指定的最大深度。这是一个检查规则，不会自动修改内容。

## 输入示例

```markdown
# 一级标题

## 二级标题

### 三级标题

#### 四级标题

##### 五级标题

###### 六级标题

####### 七级标题（无效）
```

## 检查结果

使用 `--check` 模式：

```
⚠️  Line 15: Heading depth exceeds maximum (7 > 4)
⚠️  Line 17: Heading depth exceeds maximum (7 > 4)
```

## 使用方法

### CLI

```bash
# 使用默认最大深度（4）
markdown-formatter format example.md --preset quality

# 自定义最大深度
markdown-formatter format example.md --max-heading-depth 3

# 检查模式
markdown-formatter format example.md --check --enable heading-depth
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 默认最大深度（4）
result = engine.format(
    content,
    enabled_rules=["heading-depth"]
)

# 自定义最大深度
result = engine.format(
    content,
    enabled_rules=["heading-depth"],
    max_heading_depth=3
)

# 检查结果
for issue in result.lint_results:
    if issue.rule_id == "heading-depth":
        print(f"行 {issue.line}: {issue.message}")
```

## 深度说明

### Markdown 标题层级

```markdown
# H1 - 一级标题（深度 1）
## H2 - 二级标题（深度 2）
### H3 - 三级标题（深度 3）
#### H4 - 四级标题（深度 4）
##### H5 - 五级标题（深度 5）
###### H6 - 六级标题（深度 6，Markdown 最大）
```

### 推荐的最大深度

| 文档类型 | 推荐深度 | 说明 |
|---------|---------|------|
| 一般文档 | 3-4 | 平衡详细度和可读性 |
| 技术文档 | 4 | 可以更详细 |
| 学术论文 | 3 | 通常不需要太深 |
| 简短文档 | 2-3 | 保持简洁 |
| API 文档 | 4 | 可能需要更深的层级 |

## 不同预设的配置

| 预设 | max_heading_depth | 说明 |
|------|------------------|------|
| standard | 4 | 标准配置 |
| documentation | 4 | 技术文档 |
| github | - | 不检查 |
| **quality** | **4** | **推荐** |
| writing | - | 不检查 |
| strict | - | 不检查 |
| ieee | 4 | IEEE 论文 |
| acm | 4 | ACM 论文 |
| apa | 4 | APA 论文 |

## 相关规则

- [long-paragraph](../writing/02_long_paragraph.md) - 检查段落长度
- [heading-hierarchy](../heading/03_heading_hierarchy.md) - 检查标题层级跳跃

## 注意事项

- **仅检查，不修改**: 这是一个检查规则
- **Markdown 限制**: Markdown 最多支持 6 级标题
- **7+ 级无效**: 超过 6 个 `#` 不是有效的标题
- **可读性考虑**: 过深的层级会影响文档可读性

## 技术细节

- **规则ID**: `heading-depth`
- **类别**: `RuleCategory.WRITING`
- **默认启用**: 是（在 quality 和学术预设中）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.WARNING`
- **配置选项**: `max_heading_depth` (默认: 4)

## 修复建议

### 问题：标题过深

```markdown
# ❌ 不推荐：过深的标题
## 主章节
### 子章节
#### 小节
##### 细节
###### 更细的细节
####### 七级标题（无效且过深）
```

**建议修复方案：**

#### 方案 1: 重组文档结构

```markdown
# ✅ 推荐：更合理的结构
## 主章节

### 子章节

#### 小节

**细节**（使用粗体而非过深标题）

或者使用列表：

- 要点一
- 要点二
- 要点三
```

#### 方案 2: 使用列表替代深层标题

```markdown
# ❌ 过深的标题
## 主题
### 子主题
#### 细节一
#### 细节二
##### 更细的细节

# ✅ 使用列表
## 主题

### 子主题

**细节：**

- 要点一
- 要点二
  - 子要点
  - 子要点
```

#### 方案 3: 拆分文档

```markdown
# 如果标题层级过深，考虑拆分为多个文档
```

## 常见场景

### 场景 1: 技术文档

```markdown
# API 文档

## 用户模块

### 用户管理

#### 创建用户

##### 请求参数

###### 必填参数

- name
- email

###### 可选参数

- phone
- address
```

**建议**：考虑拆分或使用表格/列表。

### 场景 2: 学术论文

```markdown
# 论文标题

## 引言

### 研究背景

#### 技术发展

##### 深度学习

###### CNN

###### RNN

####### Transformer（过深！）
```

**建议**：学术论文通常不需要超过 3-4 层。

### 场景 3: 产品文档

```markdown
# 产品手册

## 安装指南

### 系统要求

#### 硬件要求

##### 处理器

- Intel i5 或更高
- Apple M1 或更高

###### AMD 处理器支持（可改用列表）
```

## 最佳实践

1. **遵循 4 层原则**: 大多数文档不需要超过 4 层
2. **使用列表**: 深层嵌套考虑使用列表
3. **合理拆分**: 过深的层级意味着文档应该拆分
4. **保持平衡**: 层级应该平衡，不要出现只有一项的深层标题
5. **使用格式化**: 粗体、斜体可以替代部分标题

## 层级设计原则

### 原则 1: 平衡性

```markdown
# ✅ 平衡的结构
## 章节 A
### 小节 A1
### 小节 A2
## 章节 B
### 小节 B1
### 小节 B2

# ❌ 不平衡的结构
## 章节 A
### 小节 A1
#### 细节 A1.1
##### 更深 A1.1.1
## 章节 B（只有 A 有深层标题）
```

### 原则 2: 一致性

```markdown
# ✅ 层级一致
## 章节
### 子章节
#### 细节

# ❌ 层级跳跃
## 章节
#### 细节（跳过了 ###）
### 子章节
```

### 原则 3: 必要性

```markdown
# ❌ 不必要的深层标题
## 功能说明
### 基础功能
#### 功能一
##### 功能一的细节
###### 功能一的实现细节

# ✅ 更好的组织
## 功能说明

### 基础功能

**功能一：** 简要描述

- 特性一
- 特性二
- 特性三

### 实现细节

功能一的实现：...
```

## 验证检查表

- [ ] 标题层级不超过 4 层（或自定义的 max_depth）
- [ ] 层级结构平衡
- [ ] 没有只有一项的深层标题
- [ ] 使用列表或格式化替代深层标题
- [ ] 考虑拆分过深的文档

## 完整示例

### 问题示例

```markdown
# 项目文档

## 模块说明

### 核心模块

#### 用户模块

##### 用户注册

###### 注册流程

####### 步骤一（过深）

填写表单

####### 步骤二（过深）

验证邮箱

###### 注册要求
```

### 修复后

```markdown
# 项目文档

## 模块说明

### 核心模块

#### 用户模块

##### 用户注册

**注册流程：**

1. 填写表单
2. 验证邮箱

**注册要求：**

- 有效邮箱
- 密码强度
```

## 工作流程

```bash
# 1. 检查标题深度
markdown-formatter format doc.md --check --max-heading-depth 3

# 2. 查看详细报告
markdown-formatter format doc.md --check --format markdown

# 3. 根据报告调整文档结构

# 4. 再次检查
markdown-formatter format doc.md --check --max-heading-depth 3
```
