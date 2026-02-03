---
name: markdown-formatter
description: 帮助使用 markdown-formatter 库进行 Markdown 格式化和检查，支持14个自动修复规则、9个检查规则、11个内置预设（standard, documentation, github, ieee, acm, apa, spellcheck 等），以及 CLI 和 Python API
argument-hint: [command] [files...]
---

# Markdown Formatter 库助手

markdown-formatter 是一个强大的 Python Markdown 格式化和检查工具，为学术写作和技术文档提供全面支持。

## 核心特性

- **14个自动修复规则**：修复空格、列表、标题、代码块、目录生成等格式问题
- **9个检查规则（lint-only）**：检测写作质量和学术格式问题
- **11个内置预设**：standard、documentation、github、quality、writing、strict、ieee、acm、apa、spellcheck、english-spell
- **多种导出格式**：Markdown、JSON、SARIF
- **CLI 和 Python API**：灵活的集成方式

## 快速开始

### 安装

pip install markdown-formatter

# 可选：拼写检查支持

pip install pyspellchecker

### CLI 基本使用

# 格式化文件（使用 standard 预设）

markdown-formatter format document.md

# 使用特定预设

markdown-formatter format paper.md --preset ieee

# 检查模式（不修改文件，发现问题返回非零退出码）

markdown-formatter format doc.md --check

# 生成 SARIF 报告（用于 CI/CD）

markdown-formatter format *.md --check --format sarif --output report.sarif

# 启用/禁用特定规则

markdown-formatter format doc.md --enable trailing-spaces --disable list-indent

# TOC 生成选项

markdown-formatter format doc.md --toc-style numbered --toc-depth 4

# 禁用 TOC 生成

markdown-formatter format doc.md --no-toc

# 列出所有规则和预设

markdown-formatter list-rules
markdown-formatter list-presets

### Python API 基本使用

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

# 创建引擎并注册规则

engine = FormatEngine()
register_all_rules(engine)

# 使用预设格式化

preset = get_preset("ieee")
result = engine.format(content, **preset)

# 访问结果

print(f"应用的规则: {result.applied_rules}")
print(f"发现的问题: {len(result.lint_results)}")
print(result.formatted)

## 预设选择指南

根据文档类型和需求选择合适的预设：

### 通用文档

- **standard**：平衡的规则集，适合大多数用例，包含 TOC 生成（10个规则）
- **documentation**：完整文档预设，包含层级校验和 TOC 生成（11个规则）
- **github**：针对 GitHub Flavored Markdown 优化，包含列表缩进（10个规则）
- **writing**：最小干扰，仅修复关键问题（3个规则）

### 质量检查

- **quality**：写作质量检查 + 安全修复（6个规则）
- **strict**：所有基础规则，用于技术文档（10个规则）

### 学术论文

- **ieee**：IEEE 格式，包含数字引用风格 [1]、图表格式、引用检查（18个规则）
- **acm**：ACM 格式，包含作者-年份引用风格 (Smith, 2020)、图表格式（18个规则）
- **apa**：APA 格式，包含作者-年份引用风格 (Smith, 2020)、段落长度限制（18个规则）

### 拼写检查

- **spellcheck**：同时启用英文和中文拼写检查（7个规则）
- **english-spell**：仅英文拼写检查（7个规则）

## 常见使用场景

### 场景1：格式化 GitHub README

# 使用 github 预设

markdown-formatter format README.md --preset github

```

### 场景2：IEEE 学术论文检查

# 检查模式，不修改文件

markdown-formatter format paper.md --preset ieee --check

# 生成 JSON 报告

markdown-formatter format paper.md --preset ieee --format json --output report.json

### 场景3：拼写检查

# 安装依赖

pip install pyspellchecker

# 检查拼写

markdown-formatter format doc.md --preset spellcheck

# 仅英文拼写

markdown-formatter format doc.md --preset english-spell


### 场景4：CI/CD 集成

# 在 CI 管道中检查格式

markdown-formatter format *.md --check --preset strict

# 生成 SARIF 报告用于 GitHub Actions

markdown-formatter format *.md --check --format sarif --output results.sarif


### 场景5：Python 自定义配置


from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 自定义规则和选项

result = engine.format(
    content,
    enabled_rules=[
        "trailing-spaces",
        "heading-space",
        "list-marker-style"
    ],
    list_marker="*",
    max_consecutive_blank_lines=2,
    heading_blank_lines_before=2,
    heading_blank_lines_after=1
)

```

### 场景6：自动生成目录

# 使用 documentation 预设（包含 TOC 生成）

markdown-formatter format doc.md --preset documentation

# 使用 numbered 样式生成 TOC

markdown-formatter format doc.md --toc-style numbered

# 自定义 TOC 深度

markdown-formatter format doc.md --toc-depth 4

# 禁用 TOC 生成

markdown-formatter format doc.md --no-toc

# Python API 中自定义 TOC

result = engine.format(
    content,
    toc_title="## 目录",
    toc_max_depth=4,
    toc_style="numbered",
    toc_position="start"
)

### 场景7：标题层级校验

# 使用 documentation 预设（包含层级校验）

markdown-formatter format doc.md --preset documentation --check

# Python API 中启用层级校验

result = engine.format(
    content,
    enabled_rules=["heading-hierarchy"],
    hierarchy_strict=True
)

# 检查层级问题

for issue in result.lint_results:
    if issue.rule_id == "heading-hierarchy":
        print(f"行 {issue.line}: {issue.message}")

```

## 规则参考

### 自动修复规则（Fix Rules）

#### 空白规则（WHITESPACE）

- `trailing-spaces`：删除行尾空格
- `eof-newline`：确保文件以单个换行符结尾
- `consecutive-blanks`：限制连续空行数量（默认最多1行）

#### 标题规则（HEADING）

- `heading-space`：确保 # 后有空格
- `heading-blank-lines`：标准化标题前后的空行（默认前后各1行）
- `heading-hierarchy`：校验标题层级连续性（检查规则，默认禁用）
- `heading-toc`：自动生成或更新 Markdown 目录（自动修复规则，默认启用）

#### 列表规则（LIST）

- `list-marker-style`：统一无序列表标记（默认 -）
- `list-indent`：标准化列表缩进（激进，默认2空格）

#### 引用规则（BLOCKQUOTE）

- `blockquote-space`：确保 > 后有空格

#### 代码规则（CODE）

- `code-fence-style`：统一代码围栏样式（默认 ```）
- `code-fence-spacing`：在代码块前后添加空行

### 检查规则（Lint Rules）

#### 写作质量（WRITING）

- `heading-depth`：检查标题深度（默认最多4级）
- `long-paragraph`：检查段落长度（默认最多800字符）
- `english-spelling`：英文拼写检查（需 pyspellchecker）
- `chinese-spelling`：中文拼写检查（需 pyspellchecker）

#### 学术规则（ACADEMIC）

- `heading-numbering`：验证编号标题结构（1.、1.1 等）
- `figure-caption-format`：检查图表标题格式
- `table-caption-format`：检查表格标题格式
- `citation-format`：验证引用风格（IEEE/ACM/APA）
- `reference-list-format`：检查参考文献列表格式
- `figure-reference`：验证图表引用顺序
- `abstract-format`：验证摘要部分存在
- `keywords-format`：验证关键词部分存在

## 配置选项

### 列表选项

- `list_marker`：无序列表标记，可选 "-"、"*"、"+"（默认 "-"）
- `list_indent_size`：列表缩进空格数（默认 2）

### 标题选项

- `heading_blank_lines_before`：标题前空行数（默认 1）
- `heading_blank_lines_after`：标题后空行数（默认 1）
- `max_heading_depth`：最大标题深度（默认 4）

### TOC（目录）选项

- `toc_min_headings`：至少有多少标题才生成目录（默认 3）
- `toc_max_depth`：目录最大深度（默认 3）
- `toc_style`：目录样式，"simple" 或 "numbered"（默认 "simple"）
- `toc_include_links`：是否包含链接（默认 True）
- `toc_title`：目录标题（默认 "## Table of Contents"）
- `toc_position`：目录位置，"start" 或 "after-first-heading"（默认 "start"）

### 层级校验选项

- `hierarchy_strict`：是否严格要求第一个标题为 H1（默认 False）

### 空白选项

- `max_consecutive_blank_lines`：最大连续空行数（默认 1）

### 代码选项

- `code_fence_style`：代码围栏样式，可选 "```" 或 "~~~"（默认 "```"）

### 写作质量选项

- `max_paragraph_chars`：最大段落字符数（默认 800）

### 学术格式选项

- `figure_format`：图表标题格式（默认 "Figure 1:"、"Table 1:"）
- `table_format`：表格标题格式
- `citation_style`：引用风格，可选 "ieee"、"acm"、"apa"（默认 "ieee"）

### 拼写检查选项

- `enable_english_spell`：启用英文拼写检查（默认 False）
- `enable_chinese_spell`：启用中文拼写检查（默认 False）
- `english_spell_ignore`：英文忽略词列表
- `chinese_spell_ignore`：中文忽略词列表
- `english_custom_dict`：英文自定义词典路径
- `chinese_custom_dict`：中文自定义词典路径
- `spell_check_code_blocks`：检查代码块内拼写（默认 False）
- `spell_min_word_length`：最小单词长度（默认 3）

## Python API 详细用法

### 创建和配置引擎

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

# 创建引擎

engine = FormatEngine()

# 注册所有规则

register_all_rules(engine)

# 或注册特定规则

from markdown_formatter.rules import whitespace, heading
engine.register_all(whitespace.whitespace_rules + heading.heading_rules)

### 格式化内容

# 使用预设

preset = get_preset("ieee")
result = engine.format(content, **preset)

# 自定义配置

result = engine.format(
    content,
    enabled_rules=["trailing-spaces", "heading-space"],
    list_marker="*",
    max_consecutive_blank_lines=2
)

### 访问结果

# 检查是否有更改

if result.has_changes:
    print(f"更改的行: {result.changed_lines}")

# 查看应用的规则

for rule in result.applied_rules:
    print(f"应用: {rule}")

# 处理 lint 结果

for issue in result.lint_results:
    print(f"行 {issue.line}: {issue.message} [{issue.severity}]")

# 获取格式化后的内容

formatted_text = result.formatted

### 导出报告

from markdown_formatter.exporters import export_json, export_sarif, export_markdown

# JSON 报告

json_report = export_json(result)

# SARIF 报告（用于 CI/CD）

sarif_report = export_sarif(result)

# Markdown 报告

md_report = export_markdown(result)

```

## 故障排除

### 拼写检查不工作

**问题**：拼写检查规则没有报告任何拼写错误

**解决方案**：


# 确保安装了依赖

pip install pyspellchecker

# 确认规则已启用

markdown-formatter format doc.md --preset spellcheck

# 或在 Python 中启用

result = engine.format(content, enable_english_spell=True)


### 规则冲突

**问题**：多个规则产生冲突的结果

**解决方案**：
1. 使用预设而不是单独启用规则
2. 先运行检查模式查看效果：`--check`
3. 逐步启用规则进行测试
4. 使用 `--disable` 禁用冲突规则

### CI/CD 退出码

**问题**：CI 管道因为格式检查失败

**解决方案**：

# 检查模式会在发现问题时返回非零退出码

markdown-formatter format *.md --check || echo "格式化问题被发现"

# 在 GitHub Actions 中

- name: Check Markdown Format
  run: |
    markdown-formatter format **/*.md --check --preset strict


### 列表缩进问题

**问题**：列表缩进不符合预期

**解决方案**：

# list-indent 规则是激进的，可能不适用于嵌套列表

# 禁用该规则

markdown-formatter format doc.md --disable list-indent

# 或使用不包含该规则的预设（如 standard）

markdown-formatter format doc.md --preset standard

### 学术格式检查

**问题**：学术论文格式检查不通过

**解决方案**：

# 使用相应的学术预设

markdown-formatter format paper.md --preset ieee --check

# 查看具体问题

markdown-formatter format paper.md --preset ieee --check --format json

# 根据需要调整格式选项

# 例如：调整图表标题格式

result = engine.format(content, figure_format="Fig. 1.")

```

## 高级用法

### 批量处理文件

# 格式化所有 Markdown 文件

markdown-formatter format **/*.md --preset github

# 使用 find（更精确的控制）

find . -name "*.md" -exec markdown-formatter format {} --preset standard \;

### 自定义预设

def create_custom_preset():
    return {
        "enabled_rules": [
            "trailing-spaces",
            "eof-newline",
            "heading-space",
            "heading-blank-lines",
            "list-marker-style",
            "code-fence-style",
        ],
        "list_marker": "-",
        "max_consecutive_blank_lines": 1,
        "heading_blank_lines_before": 2,
        "heading_blank_lines_after": 1,
        "code_fence_style": "```",
    }

# 使用自定义预设

preset = create_custom_preset()
result = engine.format(content, **preset)


### 集成到构建系统

# setup.py 或 pyproject.toml 中的自定义命令

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

def check_markdown_files():
    import glob
    engine = FormatEngine()
    register_all_rules(engine)
    preset = get_preset("strict")

    issues = []
    for file in glob.glob("**/*.md", recursive=True):
        with open(file) as f:
            result = engine.format(f.read(), **preset)
            if result.has_changes or result.lint_results:
                issues.append((file, result))

    if issues:
        print(f"发现 {len(issues)} 个文件有问题")
        return 1
    return 0


## 命令参考

### format 命令


markdown-formatter format [OPTIONS] [FILES]...

```

**选项：**
- `-p, --preset PRESET`：预设配置（默认：standard）
- `-c, --check`：检查模式，不修改文件
- `-o, --output FILE`：输出文件
- `-f, --format FORMAT`：输出格式（markdown/json/sarif）
- `-e, --enable RULE`：启用特定规则
- `-d, --disable RULE`：禁用特定规则
- `--toc-style STYLE`：TOC 样式（simple 或 numbered）
- `--toc-depth DEPTH`：TOC 最大深度（默认：3）
- `--no-toc`：禁用 TOC 生成

### list-rules 命令

markdown-formatter list-rules

列出所有可用规则及其状态。

### list-presets 命令

markdown-formatter list-presets

列出所有可用预设及其描述。

### echo 命令

markdown-formatter echo [OPTIONS] CONTENT

格式化命令行提供的字符串并打印结果。

## 最佳实践

1. **使用预设**：预设经过优化，适合大多数场景
2. **先检查后格式化**：使用 `--check` 先查看效果
3. **版本控制**：格式化前提交代码，便于审查更改
4. **CI 集成**：在 CI 中使用检查模式确保代码质量
5. **自定义配置**：根据项目需求创建自定义预设
6. **拼写词典**：为项目添加自定义拼写词典以减少误报
7. **TOC 生成**：
   - 对于长文档（3+ 个标题）使用 `documentation` 预设自动生成 TOC
   - 使用 `--toc-style numbered` 为技术文档生成编号目录
   - 使用 `--no-toc` 在简单文档中禁用 TOC 生成
   - 自定义 `toc_title` 以支持多语言（如 "## 目录"）
8. **层级校验**：
   - 在正式文档中启用 `heading-hierarchy` 规则
   - 使用检查模式先验证层级结构
   - 对于 GitHub README 等非正式文档可以禁用此规则

## 相关资源

- 详细的 API 参考：见 `reference.md`
- 更多使用示例：见 `examples.md`
- 项目 README：项目根目录 `README.md`
- 规则实现：`markdown_formatter/rules/`
- 预设配置：`markdown_formatter/presets/definitions.py`
