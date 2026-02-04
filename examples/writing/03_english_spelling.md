---
rule: english-spelling
category: writing
type: check
difficulty: intermediate
description: 英文拼写检查
tags: [writing, check, spelling, english]
---

# English Spelling 规则示例

## 规则说明

`english-spelling` 规则检查文档中的英文拼写错误。这是一个检查规则，需要显式启用。

## 输入示例

```markdown
# Installation Guide

Follow thes steps to install the applicaton:

1. Downlod the packge from the offical website
2. Exract the files to yor directory
3. Run the instalation script
4. Configre the settings

The systm will automatcally detect yor settings.
```

## 检查结果

```
⚠️  Line 3: Possible spelling error: "thes" (did you mean "these" or "the"?)
⚠️  Line 3: Possible spelling error: "applicaton" (did you mean "application"?)
⚠️  Line 5: Possible spelling error: "Downlod" (did you mean "Download"?)
⚠️  Line 5: Possible spelling error: "packge" (did you mean "package"?)
⚠️  Line 5: Possible spelling error: "offical" (did you mean "official"?)
⚠️  Line 6: Possible spelling error: "Exract" (did you mean "Extract"?)
⚠️  Line 6: Possible spelling error: "yor" (did you mean "your"?)
⚠️  Line 7: Possible spelling error: "instalation" (did you mean "installation"?)
⚠️  Line 8: Possible spelling error: "Configre" (did you mean "Configure"?)
⚠️  Line 10: Possible spelling error: "systm" (did you mean "system"?)
⚠️  Line 10: Possible spelling error: "automatcally" (did you mean "automatically"?)
⚠️  Line 10: Possible spelling error: "yor" (did you mean "your"?)
```

## 使用方法

### CLI

```bash
# 使用 spellcheck 预设（英文+中文）
markdown-formatter format example.md --preset spellcheck

# 仅英文拼写检查
markdown-formatter format example.md --preset english-spell

# 自定义配置
markdown-formatter format example.md \
  --enable-english-spell \
  --spell-min-word-length 3

# 检查模式
markdown-formatter format example.md --check --preset english-spell
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 启用英文拼写检查
result = engine.format(
    content,
    enabled_rules=["english-spelling"],
    enable_english_spell=True,
    spell_min_word_length=3,
    spell_check_code_blocks=False
)

# 查看拼写错误
for issue in result.lint_results:
    if issue.rule_id == "english-spelling":
        print(f"行 {issue.line}: {issue.message}")
```

## 配置选项

| 选项 | 默认值 | 说明 |
|------|--------|------|
| `enable_english_spell` | False | 是否启用英文拼写检查 |
| `spell_min_word_length` | 3 | 最小单词长度，短于此时不检查 |
| `spell_check_code_blocks` | False | 是否检查代码块内的拼写 |
| `english_spell_ignore` | [] | 忽略的单词列表 |
| `english_custom_dict` | None | 自定义词典路径 |

## 不同预设的配置

| 预设 | enable_english_spell | 说明 |
|------|---------------------|------|
| standard | ❌ | 不检查 |
| documentation | ❌ | 不检查 |
| github | ❌ | 不检查 |
| quality | ❌ | 不检查 |
| **spellcheck** | ✅ | 英文+中文 |
| **english-spell** | ✅ | 仅英文 |

## 相关规则

- [chinese-spelling](../writing/04_chinese_spelling.md) - 中文拼写检查
- [long-paragraph](../writing/02_long_paragraph.md) - 检查段落长度

## 注意事项

- **仅检查，不修改**: 这是一个检查规则
- **代码块保护**: 默认不检查代码块内的拼写
- **技术术语**: 技术术语可能被误判为拼写错误
- **专有名词**: 需要添加到忽略列表
- **建议性质**: 拼写检查是辅助工具，需要人工判断

## 技术细节

- **规则ID**: `english-spelling`
- **类别**: `RuleCategory.WRITING`
- **默认启用**: 否（需显式启用）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.INFO`

## 忽略单词

### 方式 1: 命令行

```bash
markdown-formatter format example.md \
  --english-spell-ignore "repo,commit,pr,api,cli"
```

### 方式 2: Python API

```python
result = engine.format(
    content,
    enable_english_spell=True,
    english_spell_ignore=[
        "repo",
        "commit",
        "pr",
        "api",
        "cli",
        "github",
        "docker",
        "kubernetes"
    ]
)
```

### 方式 3: 自定义词典

```python
result = engine.format(
    content,
    enable_english_spell=True,
    english_custom_dict="/path/to/custom-words.txt"
)
```

## 常见误判

### 技术术语

```markdown
# 可能被误判的技术术语
- repo (repository 的简称)
- cli (command-line interface)
- api (application programming interface)
- pr (pull request)
- yaml (配置文件格式)
- json (数据格式)
- grpc (RPC 框架)
```

**解决方案**: 添加到忽略列表

### 专有名词

```markdown
# 专有名词
- GitHub
- Docker
- Kubernetes
- TensorFlow
- WebSocket
```

**解决方案**: 使用正确的大小写，或添加到忽略列表

### 代码片段

```markdown
# 代码片段可能包含非标准拼写
const userRepo = new UserRepository();
```

**解决方案**: 默认不检查代码块，或添加 `spell_check_code_blocks=False`

## 最佳实践

1. **选择性启用**: 仅在需要时启用拼写检查
2. **配置忽略列表**: 添加项目特定的技术术语
3. **人工审核**: 拼写检查是辅助工具，需要人工判断
4. **代码块不检查**: 代码和变量名不应被检查
5. **自定义词典**: 对于专业文档，使用自定义词典

## 工作流程

### 1. 初始检查

```bash
# 首次检查，收集所有可能的拼写错误
markdown-formatter format doc.md --check --preset english-spell
```

### 2. 配置忽略列表

```bash
# 根据检查结果配置忽略列表
markdown-formatter format doc.md \
  --enable-english-spell \
  --english-spell-ignore "term1,term2,term3"
```

### 3. 修复真正的问题

人工审核检查结果，修复真正的拼写错误

### 4. 持续检查

```bash
# 在 CI 中启用拼写检查
markdown-formatter format **/*.md --check --preset english-spell
```

## 与中文混合文档

对于中英文混合的文档，建议：

```python
# 同时启用英文和中文拼写检查
result = engine.format(
    content,
    enable_english_spell=True,
    enable_chinese_spell=True,
    spell_min_word_length=3
)
```

## 示例配置

### 技术博客配置

```python
tech_blog_config = {
    "enable_english_spell": True,
    "english_spell_ignore": [
        "api", "cli", "gui", "sdk",
        "docker", "kubernetes", "grpc",
        "json", "yaml", "xml", "http",
        "github", "gitlab", "stackoverflow"
    ],
    "spell_check_code_blocks": False,
    "spell_min_word_length": 3
}
```

### 学术论文配置

```python
academic_config = {
    "enable_english_spell": True,
    "enable_chinese_spell": False,
    "english_spell_ignore": [
        # 添加专业术语
    ],
    "spell_check_code_blocks": False,
    "spell_min_word_length": 4  # 更严格的检查
}
```

## 验证检查表

- [ ] 配置了适当的忽略列表
- [ ] 代码块内的拼写不检查
- [ ] 技术术语已添加到忽略列表
- [ ] 人工审核了所有检查结果
- [ ] 修复了真正的拼写错误

## 故障排除

### 问题：太多误报

解决方案：
- 增加忽略列表
- 提高 `spell_min_word_length`
- 禁用代码块检查

### 问题：漏掉了真正的错误

解决方案：
- 降低 `spell_min_word_length`
- 启用代码块检查（如需要）
- 检查是否被忽略列表影响

### 问题：性能问题

拼写检查可能较慢，建议：
- 仅在需要时启用
- 使用 `--check` 模式
- 考虑分批处理大文件
