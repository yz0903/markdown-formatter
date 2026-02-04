---
rule: heading-combined
category: heading
type: combined
difficulty: intermediate
description: 所有标题规则组合示例
tags: [heading, combined, complete]
---

# 标题规则组合示例

## 规则说明

此示例展示所有标题规则如何协同工作：
- `heading-space` - # 后空格
- `heading-blank-lines` - 标题周围空行
- `heading-hierarchy` - 标题层级检查
- `heading-toc` - 目录生成

## 输入示例 (格式化前)

```markdown
#项目文档



##概述

这是项目概述...

###核心功能

功能描述...

####功能细节

更多细节...

##安装指南

安装步骤...

###系统要求

要求说明...
###依赖项

依赖列表...

##使用方法

基本用法...
高级技巧...
```

## 输出示例 (格式化后)

```markdown
#项目文档



##概述

这是项目概述...

###核心功能

功能描述...

####功能细节

更多细节...

##安装指南

安装步骤...

###系统要求

要求说明...
###依赖项

依赖列表...

##使用方法

基本用法...
高级技巧...
```## 应用规则说明

| 规则 | 修改内容 |
|------|---------|
| heading-space | `#项目` → `# 项目` |
| trailing-spaces | 移除行尾空格 |
| heading-blank-lines | 标题周围添加空行 |
| consecutive-blanks | 限制连续空行为 1 个 |
| heading-toc | 在开头生成目录 |

## 使用方法

### CLI

```bash
# 使用 documentation 预设（包含所有标题规则）
markdown-formatter format example.md --preset documentation

# 检查模式（包含层级检查）
markdown-formatter format example.md --check --preset documentation

# 自定义配置
markdown-formatter format example.md \
  --enable heading-space \
  --enable heading-blank-lines \
  --enable heading-hierarchy \
  --enable heading-toc \
  --toc-style numbered \
  --toc-max-depth 3
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(
    content,
    **get_preset("documentation")
)

# 查看结果
print(f"应用规则: {result.applied_rules}")
print(f"修改行数: {len(result.changed_lines)}")

# 检查问题
for issue in result.lint_results:
    print(f"行 {issue.line}: {issue.message}")
```

## 规则执行顺序

```
1. trailing-spaces         # 清理行尾空格
2. heading-space           # 修复 # 后空格
3. heading-blank-lines     # 调整标题周围空行
4. list-marker-style       # 统一列表标记
5. list-indent             # 调整列表缩进
6. blockquote-space        # 引用空格
7. consecutive-blanks      # 限制连续空行
8. eof-newline             # 确保文件结尾
9. heading-hierarchy       # 检查层级（不修改）
10. heading-toc            # 生成目录
```

## 不同预设的标题规则

| 预设 | space | blank-lines | hierarchy | toc |
|------|-------|-------------|-----------|-----|
| standard | ✅ | ✅ | ❌ | ✅ |
| documentation | ✅ | ✅ | ✅ | ✅ |
| github | ✅ | ✅ | ❌ | ❌ |
| quality | ✅ | ❌ | ❌ | ❌ |
| writing | ✅ | ❌ | ❌ | ❌ |
| strict | ✅ | ✅ | ❌ | ❌ |

## 典型工作流程

### 1. 新文档写作

```bash
# 写作时不关注格式，完成后格式化
markdown-formatter format draft.md --preset documentation
```

### 2. 文档审查

```bash
# 检查格式问题（不修改）
markdown-formatter format doc.md --check --preset documentation

# 生成详细报告
markdown-formatter format doc.md --check --format markdown --output report.md
```

### 3. 批量处理

```bash
# 格式化所有文档
markdown-formatter format **/*.md --preset documentation

# 检查所有文档
markdown-formatter format **/*.md --check --preset documentation
```

### 4. CI/CD 集成

```yaml
# .github/workflows/docs.yml
- name: Check Markdown Format
  run: |
    markdown-formatter format **/*.md --check --preset documentation
```

## 常见问题

### 问题 1：层级警告

```
⚠️ Line 10: Heading level jump detected (H1 → H3)
```

**解决方案**：添加缺失的 H2 标题

### 问题 2：TOC 未生成

**可能原因**：
- 标题数量少于 `toc_min_headings`
- 规则未启用
- 已有相同标题的 TOC

### 问题 3：空行过多

**解决方案**：
- 检查 `heading-blank-lines` 配置
- 确认 `consecutive-blanks` 规则启用

## 最佳实践

1. **使用预设**：预设已经优化了规则组合
2. **定期检查**：使用 `--check` 模式验证格式
3. **统一配置**：整个项目使用相同的预设
4. **版本控制**：提交前运行格式化
5. **CI 集成**：在 CI 中自动检查格式

## 完整示例配置

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

engine = FormatEngine()
register_all_rules(engine)

# 技术文档配置
config = get_preset("documentation")
config.update({
    "toc_style": "numbered",
    "toc_title": "## 目录",
    "toc_max_depth": 4,
    "heading_blank_lines_before": 1,
    "heading_blank_lines_after": 1,
    "max_consecutive_blank_lines": 1,
})

result = engine.format(content, **config)
```

## 验证检查表

- [ ] 所有 `#` 后都有空格
- [ ] 标题周围有正确的空行
- [ ] 标题层级没有跳跃
- [ ] 目录已生成且正确
- [ ] 连续空行不超过 1 个
- [ ] 文件以换行符结尾
- [ ] 行尾没有多余空格
