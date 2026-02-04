---
rule: heading-hierarchy
category: heading
type: check
difficulty: intermediate
description: 检查标题层级跳跃
tags: [heading, check, quality]
---

# Heading Hierarchy 规则示例

## 规则说明

`heading-hierarchy` 规则检查标题层级是否合理，防止出现层级跳跃（如从 H1 直接跳到 H3）。这是一个检查规则，不会自动修改内容。

## 输入示例

```markdown
# 一级标题

内容...

### 三级标题    # 警告：跳过了二级标题！

内容...

#### 四级标题

内容...

## 二级标题      # 顺序混乱

内容...
```

## 检查结果

使用 `--check` 模式或查看 lint 结果：

```
⚠️  Line 5: Heading level jump detected (H1 → H3)
⚠️  Line 15: Heading hierarchy violation (H4 → H2)
```

## 使用方法

### CLI

```bash
# 检查模式（不修改文件）
markdown-formatter format example.md --check --enable heading-hierarchy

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
    enabled_rules=["heading-hierarchy"]
)

# 检查结果
for issue in result.lint_results:
    if issue.rule_id == "heading-hierarchy":
        print(f"行 {issue.line}: {issue.message}")
```

## 检查规则

### 标准层级

```markdown
# H1
## H2
### H3
#### H4
##### H5
###### H6
```

### 允许的模式 ✅

| 模式 | 说明 |
|------|------|
| H1 → H2 → H3 | 正常递进 |
| H1 → H2 → H2 → H3 | 可以有同级标题 |
| H2 → H3 → H4 | 从 H2 开始也可以 |
| H1 → H2 → H3 → H2 | 返回上级是允许的 |

### 问题模式 ⚠️

| 模式 | 问题 |
|------|------|
| H1 → H3 | 跳过 H2 |
| H2 → H4 | 跳过 H3 |
| H1 → H2 → H4 | 从 H2 跳到 H4 |

## 严格模式

使用 `hierarchy_strict` 选项启用更严格的检查：

```bash
markdown-formatter format example.md \
  --enable heading-hierarchy \
  --hierarchy-strict
```

严格模式下，返回上级标题也会产生警告：

```markdown
# H1
## H2
### H3
## H2      # ⚠️ 严格模式：返回上级可能表示结构问题
```

## 相关规则

- [heading-depth](../writing/01_heading_depth.md) - 检查标题深度
- [heading-space](../heading/01_heading_space.md) - # 后空格
- [heading-blank-lines](../heading/02_heading_blank_lines.md) - 标题周围空行

## 预设配置

| 预设 | 是否启用 | 严格模式 |
|------|---------|---------|
| standard | 否 | - |
| documentation | **是** | 否 |
| github | 否 | - |
| quality | 否 | - |
| strict | 否 | - |

## 典型问题案例

### 问题 1：跳过层级

```markdown
# 研究报告

内容...

### 方法论    # ⚠️ 跳过了 ## 节
```

**建议修复**：

```markdown
# 研究报告

内容...

## 研究方法

### 方法论
```

### 问题 2：结构混乱

```markdown
# 主标题

## 第一节

### 子节 1.1

#### 子子节 1.1.1

## 第二节

##### 错误层级    # ⚠️ 从 ## 直接跳到 #####
```

**建议修复**：重新组织标题层级

## 技术细节

- **规则ID**: `heading-hierarchy`
- **类别**: `RuleCategory.HEADING`
- **默认启用**: 否（在 documentation 预设中启用）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.WARNING`
- **配置选项**:
  - `hierarchy_strict`: 默认 False

## 修复建议

当检测到层级问题时，建议：

1. **审查文档结构**: 确保标题层级反映内容的逻辑结构
2. **添加缺失的标题**: 如果跳过了层级，添加中间标题
3. **调整标题级别**: 将标题调整为合适的级别
4. **使用嵌套列表**: 对于不需要独立标题的子内容，考虑使用列表

## 示例工作流

```bash
# 1. 检查文档
markdown-formatter format paper.md --check --preset documentation

# 2. 查看详细报告
markdown-formatter format paper.md --check --format markdown --output report.md

# 3. 手动修复层级问题
# ... 编辑文档 ...

# 4. 再次检查
markdown-formatter format paper.md --check --preset documentation

# 5. 格式化（仅应用可自动修复的规则）
markdown-formatter format paper.md --preset documentation
```

## 最佳实践

1. **文档规划**: 在写作前规划好标题层级结构
2. **一致使用**: 保持整个文档的层级风格一致
3. **适当深度**: 避免超过 4-5 层的深度
4. **定期检查**: 使用此规则定期检查文档结构
5. **结合 TOC**: 使用 `heading-toc` 规则生成目录，帮助可视化结构
