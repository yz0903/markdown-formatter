---
rule: chinese-spelling
category: writing
type: check
difficulty: intermediate
description: 中文拼写检查
tags: [writing, check, spelling, chinese]
---

# Chinese Spelling 规则示例

## 规则说明

`chinese-spelling` 规则检查文档中的中文拼写错误（错别字、异体字等）。这是一个检查规则，需要显式启用。

## 输入示例

```markdown
# 安装指南

按照以下步骤安装应用程序：

1. 从官网下载安装包
2. 解压文件到指定目录
3. 运行安装脚本
4. 配置系统参数

系统会自动检测您的设置。

请注薏：安装过程可能需要几分钟时间。
```

## 检查结果

```
⚠️  Line 12: 可能的错别字: "注薏" (是否应为 "注意"?)
```

## 使用方法

### CLI

```bash
# 使用 spellcheck 预设（英文+中文）
markdown-formatter format example.md --preset spellcheck

# 仅中文拼写检查（需要手动配置）
markdown-formatter format example.md \
  --enable chinese-spelling \
  --enable-chinese-spell

# 自定义配置
markdown-formatter format example.md \
  --enable-chinese-spell \
  --chinese-spell-ignore "帐号,登录"

# 检查模式
markdown-formatter format example.md --check --preset spellcheck
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 启用中文拼写检查
result = engine.format(
    content,
    enabled_rules=["chinese-spelling"],
    enable_chinese_spell=True,
    chinese_spell_ignore=["帐号", "登录"],
    spell_check_code_blocks=False
)

# 查看拼写错误
for issue in result.lint_results:
    if issue.rule_id == "chinese-spelling":
        print(f"行 {issue.line}: {issue.message}")
```

## 配置选项

| 选项 | 默认值 | 说明 |
|------|--------|------|
| `enable_chinese_spell` | False | 是否启用中文拼写检查 |
| `spell_check_code_blocks` | False | 是否检查代码块内的拼写 |
| `chinese_spell_ignore` | [] | 忽略的词语列表 |
| `chinese_custom_dict` | None | 自定义词典路径 |

## 不同预设的配置

| 预设 | enable_chinese_spell | 说明 |
|------|---------------------|------|
| standard | ❌ | 不检查 |
| documentation | ❌ | 不检查 |
| github | ❌ | 不检查 |
| quality | ❌ | 不检查 |
| **spellcheck** | ✅ | 英文+中文 |

## 相关规则

- [english-spelling](../writing/03_english_spelling.md) - 英文拼写检查
- [long-paragraph](../writing/02_long_paragraph.md) - 检查段落长度

## 注意事项

- **仅检查，不修改**: 这是一个检查规则
- **代码块保护**: 默认不检查代码块内的拼写
- **同音字**: 中文同音字错误是常见的拼写问题
- **专业术语**: 某些专业术语可能被误判
- **建议性质**: 需要人工判断

## 技术细节

- **规则ID**: `chinese-spelling`
- **类别**: `RuleCategory.WRITING`
- **默认启用**: 否（需显式启用）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.INFO`

## 常见中文拼写错误

### 同音字错误

| 错误 | 正确 | 说明 |
|------|------|------|
| 注薏 | 注意 | 同音字 |
| 帐号 | 账号 | 常见用法 |
| 毫无质疑 | 毫无置疑 | 成语错误 |
| 即使 | 即使 | 形近字 |
| 必须 | 必须 | 语境判断 |

### 异体字/繁简字

| 需注意的情况 | 说明 |
|-------------|------|
| 帐户 / 账户 | 两者都可接受 |
| 唯一 / 惟一 | 推荐使用"唯一" |
| 网络 / 联网 | 根据语境 |
| 软件 / 软体 | 大陆/台湾用语差异 |

### 常见错误类型

1. **同音字**: 声音相同但意义不同的字
2. **形近字**: 形状相似的字
3. **成语错误**: 成语中的错别字
4. **输入法错误**: 拼音输入法选错词

## 忽略词语

### 方式 1: 命令行

```bash
markdown-formatter format example.md \
  --enable-chinese-spell \
  --chinese-spell-ignore "帐号,登录,云端"
```

### 方式 2: Python API

```python
result = engine.format(
    content,
    enable_chinese_spell=True,
    chinese_spell_ignore=[
        "帐号",  # 某些场景下可接受
        "登录",  # 互联网常用
        "云端",  # 技术术语
        "并发",  # 技术术语
        "交互"   # 技术术语
    ]
)
```

## 专业术语处理

### 技术文档常见词汇

```markdown
# 这些技术术语不应被误判为错误
- 并发（编程术语）
- 交互（用户体验）
- 云端（云计算）
- 账户/帐户（两种写法都可接受）
- 登录/登陆（登录更标准）
- 组件（软件组件）
- 模块（功能模块）
```

### 配置建议

```python
# 技术文档的忽略列表
tech_ignore = [
    "帐号",  # 互联网行业常用
    "云端",  # 云计算术语
    "并发",  # 编程术语
    "交互",  # UI/UX 术语
    "组件",  # 软件开发
    "模块",  # 系统架构
    "平台",  # 技术平台
    "终端",  # 计算机终端
]
```

## 最佳实践

1. **选择性启用**: 仅在中文文档中启用
2. **配置忽略列表**: 添加行业和专业术语
3. **人工审核**: 中文拼写检查需要更多人工判断
4. **结合语境**: 同音字错误需要根据语境判断
5. **建立词典**: 对于专业文档，建立领域词典

## 工作流程

### 1. 初始检查

```bash
# 首次检查
markdown-formatter format doc.md --check --preset spellcheck
```

### 2. 审核结果

人工检查每个警告，判断是否为真正的错误

### 3. 配置忽略

```bash
# 将可接受的用法添加到忽略列表
markdown-formatter format doc.md \
  --chinese-spell-ignore "term1,term2"
```

### 4. 修复错误

修复真正拼写错误的地方

### 5. 持续检查

```bash
# 在 CI 中启用
markdown-formatter format **/*.md --check --preset spellcheck
```

## 中英文混合文档

对于中英文混合的文档：

```python
# 同时启用两种拼写检查
result = engine.format(
    content,
    enable_english_spell=True,
    enable_chinese_spell=True,
    english_spell_ignore=["api", "cli"],
    chinese_spell_ignore=["帐号", "云端"]
)
```

## 示例配置

### 技术文档配置

```python
tech_doc_config = {
    "enable_chinese_spell": True,
    "chinese_spell_ignore": [
        "帐号", "云端", "并发", "交互",
        "组件", "模块", "平台", "终端"
    ],
    "spell_check_code_blocks": False
}
```

### 一般文档配置

```python
general_config = {
    "enable_chinese_spell": True,
    "chinese_spell_ignore": [
        # 较少的忽略，更严格的检查
    ],
    "spell_check_code_blocks": False
}
```

## 验证检查表

- [ ] 配置了合适的忽略列表
- [ ] 代码块内的拼写不检查
- [ ] 专业术语已添加到忽略列表
- [ ] 人工审核了所有检查结果
- [ ] 修复了确认的拼写错误

## 故障排除

### 问题：太多误报

解决方案：
- 增加忽略列表
- 检查是否为行业术语
- 禁用代码块检查

### 问题：漏掉了错误

解决方案：
- 检查是否被忽略列表影响
- 考虑自定义词典
- 人工复查

### 问题：同音字误判

中文同音字需要根据语境判断，建议：
- 人工审核此类警告
- 根据文档类型调整策略
- 建立专业领域词典

## 与英文拼写检查的区别

| 特性 | 中文拼写 | 英文拼写 |
|------|---------|---------|
| 检查基础 | 字/词 | 单词 |
| 常见错误 | 同音字、形近字 | 拼写错误 |
| 误判率 | 较高（需语境） | 较低 |
| 专业术语 | 需要忽略列表 | 可用驼峰命名 |
| 人工审核 | 非常必要 | 较为重要 |

## 实用建议

1. **写作时注意**: 注意常见的同音字错误
2. **输入法选择**: 使用智能输入法可以减少错误
3. **校对流程**: 写作后进行校对
4. **工具辅助**: 拼写检查作为辅助工具
5. **持续改进**: 根据检查结果改进写作

## 常见错别字速查表

### 高频错误

| 错误 | 正确 |
|------|------|
| 毫无质疑 | 毫无置疑 |
| 即使 | 即使 |
| 必须 | 必须 |
| 账号/帐号 | 账户（标准）|
| 登录/登陆 | 登录（标准）|
| 按装 | 安装 |
| 布署 | 部署 |
| 带宽 | 带宽 |
| 互连网 | 互联网 |
### 成语错误

| 错误 | 正确 |
|------|------|
| 默守成规 | 墨守成规 |
| 穿流不息 | 川流不息 |
| 名符其实 | 名副其实 |
| 不可思异 | 不可思议 |
| 走头无路 | 走投无路 |
