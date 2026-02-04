---
rule: writing-combined
category: writing
type: combined
difficulty: intermediate
description: 写作质量规则组合示例
tags: [writing, combined, quality]
---

# 写作质量规则组合示例

## 规则说明

此示例展示所有写作质量规则如何协同工作：
- `heading-depth` - 检查标题深度
- `long-paragraph` - 检查段落长度
- `english-spelling` - 英文拼写检查
- `chinese-spelling` - 中文拼写检查

## 输入示例

```markdown
# 技术文档

## 安装指南

本节介绍如何安装和配置系统。在开始之前，请确保您的系统满足最低要求：操作系统为 Windows 10 或更高版本、macOS 10.15 或更高版本、或 Linux 发行版；处理器至少为双核 2.0 GHz；内存至少 4 GB；可用磁盘空间至少 1 GB。此外，您还需要管理员权限来安装软件，以及稳定的互联网连接以下载必要的更新和组件。

####### 过深的标题（不应该出现）

这是一个非常长的段落，它包含了大量的文字内容，并且可能会超过设定的字符数限制。在实际情况中，这样的长段落可能会让读者感到疲劳，因为信息密度过高，缺乏适当的停顿和结构化。研究表明，短段落更容易阅读和理解，特别是在网络环境下，读者通常只会快速浏览内容，而不是逐字逐句地仔细阅读。因此，为了提高文档的可读性，建议将长段落拆分成多个短段落，每个段落聚焦于一个主要观点。这样做的好处是：首先，读者可以更容易地抓住重点；其次，短段落之间的空白可以作为视觉上的休息点；最后，结构化的内容更有利于信息的消化和记忆。所以当这个规则检测到超过默认字符数限制的段落时，会发出警告，提醒作者考虑重新组织内容结构，使其更加友好和易于阅读。请注意，这个规则只是一个建议，具体的段落长度应该根据文档类型、目标受众和内容特点来灵活调整。

## 配置说明

The configuraton file is located in the instalation directory. You need to edit the configration file to set up the database connection string, server port, and other parameters. The systm will automatcally reload the configuraton when you save the file.

请注薏：修改配置文件后需要重启服务。

## Common Issues

If you encounter any problms during instalation, please check the following:

1. Ensure you have sufficient priviledges
2. Verify the donwload was complete
3. Check your netwrok connection

For more informtion, please visit our offical website.
```

## 检查结果

```
⚠️  Line 9: Heading depth exceeds maximum (7 > 4)
⚠️  Line 10: Paragraph too long (920 chars, max: 800)
⚠️  Line 19: Possible spelling error: "configuraton" (did you mean "configuration"?)
⚠️  Line 19: Possible spelling error: "instalation" (did you mean "installation"?)
⚠️  Line 19: Possible spelling error: "configration" (did you mean "configuration"?)
⚠️  Line 20: Possible spelling error: "systm" (did you mean "system"?)
⚠️  Line 20: Possible spelling error: "automatcally" (did you mean "automatically"?)
⚠️  Line 20: Possible spelling error: "configuraton" (did you mean "configuration"?)
⚠️  Line 22: 可能的错别字: "注薏" (是否应为 "注意"?)
⚠️  Line 26: Possible spelling error: "problms" (did you mean "problems"?)
⚠️  Line 27: Possible spelling error: "priviledges" (did you mean "privileges"?)
⚠️  Line 28: Possible spelling error: "donwload" (did you mean "download"?)
⚠️  Line 29: Possible spelling error: "netwrok" (did you mean "network"?)
⚠️  Line 31: Possible spelling error: "informtion" (did you mean "information"?)
⚠️  Line 31: Possible spelling error: "offical" (did you mean "official"?)
```

## 使用方法

### CLI

```bash
# 使用 quality 预设（heading-depth + long-paragraph）
markdown-formatter format example.md --preset quality

# 使用 spellcheck 预设（英文+中文拼写）
markdown-formatter format example.md --preset spellcheck

# 启用所有写作规则
markdown-formatter format example.md \
  --enable heading-depth \
  --enable long-paragraph \
  --enable english-spelling \
  --enable chinese-spelling \
  --max-heading-depth 4 \
  --max-paragraph-chars 800 \
  --enable-english-spell \
  --enable-chinese-spell

# 检查模式
markdown-formatter format example.md --check --preset spellcheck
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 启用所有写作规则
result = engine.format(
    content,
    enabled_rules=[
        "heading-depth",
        "long-paragraph",
        "english-spelling",
        "chinese-spelling"
    ],
    max_heading_depth=4,
    max_paragraph_chars=800,
    enable_english_spell=True,
    enable_chinese_spell=True,
    english_spell_ignore=["cli", "api"],
    chinese_spell_ignore=["帐号", "云端"]
)

# 查看所有问题
for issue in result.lint_results:
    print(f"行 {issue.line}: {issue.message}")
```

## 规则分类

| 规则 | 类型 | 检查内容 | 自动修复 |
|------|------|---------|---------|
| heading-depth | 结构 | 标题层级深度 | ❌ |
| long-paragraph | 可读性 | 段落字符数 | ❌ |
| english-spelling | 拼写 | 英文单词拼写 | ❌ |
| chinese-spelling | 拼写 | 中文字词使用 | ❌ |

## 不同预设的写作规则

| 预设 | heading-depth | long-paragraph | english-spelling | chinese-spelling |
|------|-------------|----------------|-----------------|-----------------|
| standard | ❌ | ❌ | ❌ | ❌ |
| documentation | ❌ | ❌ | ❌ | ❌ |
| github | ❌ | ❌ | ❌ | ❌ |
| **quality** | ✅ | ✅ | ❌ | ❌ |
| writing | ❌ | ❌ | ❌ | ❌ |
| strict | ❌ | ❌ | ❌ | ❌ |
| ieee | ✅ | ✅ | ❌ | ❌ |
| acm | ✅ | ✅ | ❌ | ❌ |
| apa | ✅ | ✅ | ❌ | ❌ |
| **spellcheck** | ✅ | ✅ | ✅ | ✅ |
| **english-spell** | ✅ | ✅ | ✅ | ❌ |

## 修复建议

### 问题 1: 标题过深

```markdown
# ❌ 原始
####### 七级标题

# ✅ 修复：调整层级
### 三级标题

或使用列表
- 要点一
- 要点二
```

### 问题 2: 段落过长

```markdown
# ❌ 原始：900 字符的长段落

# ✅ 修复：拆分为多个段落
每个段落聚焦一个观点...

或使用列表
- 要点一
- 要点二
- 要点三
```

### 问题 3: 英文拼写错误

```markdown
# ❌ 原始
The configuraton file is in the instalation directory.

# ✅ 修复
The configuration file is in the installation directory.
```

### 问题 4: 中文错别字

```markdown
# ❌ 原始
请注薏：修改配置后需要重启。

# ✅ 修复
请注意：修改配置后需要重启。
```

## 完整修复示例

### 修复前

```markdown
# 技术文档

## 安装指南

本节介绍如何安装和配置系统。在开始之前，请确保您的系统满足最低要求：操作系统为 Windows 10 或更高版本、macOS 10.15 或更高版本、或 Linux 发行版；处理器至少为双核 2.0 GHz；内存至少 4 GB；可用磁盘空间至少 1 GB。此外，您还需要管理员权限来安装软件，以及稳定的互联网连接以下载必要的更新和组件。

####### 过深的标题

这是一个非常长的段落...

## 配置说明

The configuraton file is located in the instalation directory.

请注薏：修改配置文件后需要重启服务。
```

### 修复后

```markdown
# 技术文档

## 安装指南

本节介绍如何安装和配置系统。

### 系统要求

在开始安装之前，请确保您的系统满足以下最低要求：

**操作系统：**
- Windows 10 或更高版本
- macOS 10.15 或更高版本
- Linux 发行版

**硬件要求：**
- 处理器：双核 2.0 GHz 或更高
- 内存：至少 4 GB
- 磁盘空间：至少 1 GB 可用空间

**其他要求：**
- 管理员权限
- 稳定的互联网连接

### 安装步骤

1. 下载安装包
2. 运行安装程序
3. 配置系统参数

## 配置说明

The configuration file is located in the installation directory. You need to edit the configuration file to set up the database connection string, server port, and other parameters.

**请注意：** 修改配置文件后需要重启服务。
```

## 工作流程

### 1. 写作阶段

```bash
# 写作时不关注格式，完成后统一检查
markdown-formatter format draft.md --check --preset spellcheck
```

### 2. 检查阶段

```bash
# 生成详细报告
markdown-formatter format draft.md --check --format markdown --output report.md
```

### 3. 修复阶段

根据报告人工修复问题

### 4. 验证阶段

```bash
# 再次检查
markdown-formatter format draft.md --check --preset spellcheck
```

### 5. 发布阶段

```bash
# 最终格式化
markdown-formatter format draft.md --preset documentation
```

## 最佳实践

1. **选择性启用**: 根据文档类型启用合适的规则
2. **配置阈值**: 根据实际需求调整阈值参数
3. **忽略列表**: 为项目配置合适的忽略列表
4. **人工审核**: 拼写检查需要人工判断
5. **持续改进**: 根据检查结果改进写作

## 验证检查表

- [ ] 标题层级不超过 4 层
- [ ] 段落长度符合文档类型要求
- [ ] 英文拼写已检查
- [ ] 中文拼写已检查
- [ ] 专业术语已添加到忽略列表
- [ ] 所有警告已人工审核
- [ ] 确认的错误已修复

## 技术规范

### 字符计数规则

- 包括所有字符（中英文、空格、标点）
- 不包括换行符
- 段落以空行分隔

### 拼写检查范围

- 检查普通文本内容
- 默认不检查代码块
- 标题内容也会被检查

### 标题深度计算

```markdown
# H1  - 深度 1
## H2 - 深度 2
### H3 - 深度 3
#### H4 - 深度 4
##### H5 - 深度 5
###### H6 - 深度 6
```

## 集成示例

### CI/CD 集成

```yaml
# .github/workflows/docs-check.yml
name: Documentation Check

on: [push, pull_request]

jobs:
  check-docs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Check Markdown Quality
        run: |
          markdown-formatter format **/*.md --check --preset spellcheck
```

### Pre-commit Hook

```bash
# .git/hooks/pre-commit
#!/bin/bash
markdown-formatter format **/*.md --check --preset spellcheck
if [ $? -ne 0 ]; then
    echo "Documentation check failed. Please fix the issues before committing."
    exit 1
fi
```

### VS Code 集成

```json
// settings.json
{
  "markdown-formatter.checkOnSave": true,
  "markdown-formatter.preset": "spellcheck",
  "markdown-formatter.maxHeadingDepth": 4,
  "markdown-formatter.maxParagraphChars": 800
}
```
