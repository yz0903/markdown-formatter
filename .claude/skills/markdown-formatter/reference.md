# Markdown Formatter API 参考文档

本文档提供 markdown-formatter 库的完整 API 参考。

## 目录

- [核心类](#核心类)
  - [FormatEngine](#formatengine)
  - [FormatResult](#formatresult)
  - [LintResult](#lintresult)
  - [RuleOptions](#ruleoptions)
- [预设系统](#预设系统)
- [规则系统](#规则系统)
- [导出器](#导出器)
- [CLI 命令](#cli-命令)

## 核心类

### FormatEngine

主要的格式化引擎，管理规则并执行格式化。

from markdown_formatter import FormatEngine

```

#### 方法

##### `__init__()`

初始化格式化引擎。


engine = FormatEngine()

```

##### `register(rule: BaseRule)`

注册单个规则。

from markdown_formatter.rules.whitespace import TrailingSpacesRule
engine.register(TrailingSpacesRule())

```

**参数：**
- `rule`：规则实例，必须继承自 `BaseRule`

##### `register_all(rules: List[BaseRule])`

注册多个规则。


from markdown_formatter.rules import whitespace, heading
rules = whitespace.whitespace_rules + heading.heading_rules
engine.register_all(rules)

```

**参数：**
- `rules`：规则实例列表

##### `format(content: str, **options) -> FormatResult`

格式化 Markdown 内容。

result = engine.format(
    content,
    enabled_rules=["trailing-spaces", "heading-space"],
    list_marker="*",
    max_consecutive_blank_lines=2
)

```

**参数：**
- `content` (str)：要格式化的 Markdown 内容
- `enabled_rules` (List[str], optional)：启用的规则 ID 列表
- `disabled_rules` (List[str], optional)：禁用的规则 ID 列表
- `**options`：规则选项（见 [RuleOptions](#ruleoptions)）

**返回：**
- `FormatResult`：格式化结果对象

**规则执行顺序：**
1. `code-fence-style`
2. `code-fence-spacing`
3. `trailing-spaces`
4. `heading-space`
5. `heading-blank-lines`
6. `list-marker-style`
7. `list-indent`
8. `blockquote-space`
9. `consecutive-blanks`
10. `eof-newline`

##### `get_rules() -> List[BaseRule]`

获取所有已注册的规则。


rules = engine.get_rules()

```

##### `get_rule(rule_id: str) -> Optional[BaseRule]`

根据 ID 获取规则。

rule = engine.get_rule("trailing-spaces")

```

##### `get_rules_by_category(category: RuleCategory) -> List[BaseRule]`

根据类别获取规则。


from markdown_formatter.core.models import RuleCategory
heading_rules = engine.get_rules_by_category(RuleCategory.HEADING)

```

##### `set_default_options(**options)`

设置默认选项。

engine.set_default_options(
    list_marker="*",
    max_consecutive_blank_lines=2
)

```

##### `get_default_options() -> RuleOptions`

获取默认选项。


options = engine.get_default_options()

```

---

### FormatResult

格式化结果对象，包含格式化的内容和相关信息。

from markdown_formatter.core.models import FormatResult

```

#### 属性

| 属性 | 类型 | 描述 |
|------|------|------|
| `original` | str | 原始内容 |
| `formatted` | str | 格式化后的内容 |
| `applied_rules` | List[str] | 应用的规则 ID 列表 |
| `lint_results` | List[LintResult] | Lint 结果列表 |
| `changed_lines` | Set[int] | 更改的行号集合 |
| `has_changes` | bool | 是否有更改 |

#### 使用示例


result = engine.format(content)

# 检查是否有更改

if result.has_changes:
    print(f"更改了 {len(result.changed_lines)} 行")

# 查看应用的规则

for rule_id in result.applied_rules:
    print(f"应用: {rule_id}")

# 处理 lint 结果

for issue in result.lint_results:
    print(f"行 {issue.line}: {issue.message}")

# 获取格式化内容

formatted = result.formatted

```

---

### LintResult

Lint 结果对象，表示检测到的问题。

from markdown_formatter.core.models import LintResult, LintSeverity

```

#### 属性

| 属性 | 类型 | 描述 |
|------|------|------|
| `id` | str | 唯一标识符 |
| `rule_id` | str | 规则 ID |
| `message` | str | 问题描述 |
| `line` | int | 问题所在行号（从1开始） |
| `lines` | List[int] | 问题涉及的行号列表 |
| `severity` | LintSeverity | 严重程度 |
| `fixable` | bool | 是否可自动修复 |

#### LintSeverity 枚举


class LintSeverity(str, Enum):
    INFO = "info"       # 信息性提示
    WARNING = "warning" # 警告
    ERROR = "error"     # 错误

```

#### 使用示例

for issue in result.lint_results:
    if issue.severity == LintSeverity.ERROR:
        print(f"错误 (行 {issue.line}): {issue.message}")
    elif issue.fixable:
        print(f"可修复警告 (行 {issue.line}): {issue.message}")

```

---

### RuleOptions

规则选项配置。


from markdown_formatter.core.models import RuleOptions

```

#### 属性

| 选项 | 类型 | 默认值 | 描述 |
|------|------|--------|------|
| `list_marker` | str | "-" | 无序列表标记 |
| `list_indent_size` | int | 2 | 列表缩进空格数 |
| `max_consecutive_blank_lines` | int | 1 | 最大连续空行数 |
| `heading_blank_lines_before` | int | 1 | 标题前空行数 |
| `heading_blank_lines_after` | int | 1 | 标题后空行数 |
| `code_fence_style` | str | "```" | 代码围栏样式 |
| `max_heading_depth` | int | 4 | 最大标题深度 |
| `max_paragraph_chars` | int | 800 | 最大段落字符数 |
| `figure_format` | str | "Figure 1:" | 图表标题格式 |
| `table_format` | str | "Table 1:" | 表格标题格式 |
| `citation_style` | str | "ieee" | 引用风格 |
| `enable_english_spell` | bool | False | 启用英文拼写检查 |
| `enable_chinese_spell` | bool | False | 启用中文拼写检查 |
| `english_spell_ignore` | List[str] | [] | 英文忽略词列表 |
| `chinese_spell_ignore` | List[str] | [] | 中文忽略词列表 |
| `english_custom_dict` | str | None | 英文自定义词典路径 |
| `chinese_custom_dict` | str | None | 中文自定义词典路径 |
| `spell_check_code_blocks` | bool | False | 检查代码块拼写 |
| `spell_min_word_length` | int | 3 | 最小单词长度 |

#### 使用示例


options = RuleOptions(
    list_marker="*",
    max_consecutive_blank_lines=2,
    heading_blank_lines_before=2,
    max_paragraph_chars=600
)

result = engine.format(content, **options.__dict__)

```

---

## 预设系统

### get_preset(name: str) -> dict

获取预设配置。

from markdown_formatter.presets.definitions import get_preset

preset = get_preset("ieee")
result = engine.format(content, **preset)

```

**可用预设：**
- `standard`：标准配置（9个规则）
- `github`：GitHub Flavored Markdown（10个规则）
- `quality`：质量检查（6个规则）
- `writing`：最小干扰（3个规则）
- `strict`：严格模式（10个规则）
- `ieee`：IEEE 学术格式（18个规则）
- `acm`：ACM 学术格式（18个规则）
- `apa`：APA 学术格式（18个规则）
- `spellcheck`：拼写检查（7个规则）
- `english-spell`：英文拼写（7个规则）

### get_available_presets() -> List[str]

获取所有可用预设名称。


from markdown_formatter.presets.definitions import get_available_presets

presets = get_available_presets()
print(presets)  # ['standard', 'github', 'quality', ...]

```

### register_all_rules(engine)

注册所有规则到引擎。

from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

```

### PRESET_META

预设元数据。


from markdown_formatter.presets.definitions import PRESET_META

for name, meta in PRESET_META.items():
    print(f"{meta['label']}: {meta['description']}")
    print(f"规则数: {meta['rules_count']}")

```

---

## 规则系统

### BaseRule

所有规则的基类。

from markdown_formatter.rules.base import BaseRule, RuleCategory

```

#### 属性

| 属性 | 类型 | 描述 |
|------|------|------|
| `id` | str | 规则唯一标识符 |
| `name` | str | 规则名称 |
| `description` | str | 规则描述 |
| `category` | RuleCategory | 规则类别 |
| `enabled` | bool | 是否默认启用 |

#### 方法

##### `fix(content: str, options: RuleOptions) -> str`

修复内容中的问题。

**参数：**
- `content`：要修复的内容
- `options`：规则选项

**返回：**
- 修复后的内容

##### `lint(content: str, options: RuleOptions, changed_lines: Set[int]) -> List[LintResult]`

检查内容中的问题。

**参数：**
- `content`：要检查的内容
- `options`：规则选项
- `changed_lines`：已更改的行号集合

**返回：**
- Lint 结果列表

### RuleCategory 枚举


class RuleCategory(str, Enum):
    WHITESPACE = "whitespace"  # 空白规则
    HEADING = "heading"        # 标题规则
    LIST = "list"              # 列表规则
    BLOCKQUOTE = "blockquote"  # 引用规则
    CODE = "code"              # 代码规则
    WRITING = "writing"        # 写作规则
    ACADEMIC = "academic"      # 学术规则

```

### 规则模块

from markdown_formatter.rules import (
    whitespace,
    heading,
    list as list_rules,
    blockquote,
    code,
    writing,
    academic,
)

# 访问规则列表

whitespace_rules = whitespace.whitespace_rules
heading_rules = heading.heading_rules

# ...

```

#### 规则列表

**whitespace 模块：**
- `TrailingSpacesRule`：删除行尾空格
- `EOFNewlineRule`：确保文件以换行符结尾
- `ConsecutiveBlanksRule`：限制连续空行

**heading 模块：**
- `HeadingSpaceRule`：确保 # 后有空格
- `HeadingBlankLinesRule`：标准化标题周围空行
- `HeadingDepthRule`：检查标题深度

**list 模块：**
- `ListMarkerStyleRule`：统一列表标记
- `ListIndentRule`：标准化列表缩进

**blockquote 模块：**
- `BlockquoteSpaceRule`：确保 > 后有空格

**code 模块：**
- `CodeFenceStyleRule`：统一代码围栏样式
- `CodeFenceSpacingRule`：添加代码块周围空行

**writing 模块：**
- `LongParagraphRule`：检查段落长度
- `EnglishSpellingRule`：英文拼写检查
- `ChineseSpellingRule`：中文拼写检查

**academic 模块：**
- `HeadingNumberingRule`：验证编号标题
- `FigureCaptionFormatRule`：检查图表标题
- `TableCaptionFormatRule`：检查表格标题
- `CitationFormatRule`：验证引用格式
- `ReferenceListFormatRule`：检查参考文献列表
- `FigureReferenceRule`：验证图表引用顺序
- `AbstractFormatRule`：验证摘要格式
- `KeywordsFormatRule`：验证关键词格式

---

## 导出器

### export_json(result: FormatResult) -> str

导出为 JSON 格式。


from markdown_formatter.exporters import export_json

json_str = export_json(result)

```

**JSON 结构：**

{
  "original": "...",
  "formatted": "...",
  "has_changes": true,
  "applied_rules": ["trailing-spaces"],
  "changed_lines": [1, 5, 10],
  "lint_results": [
    {
      "id": "...",
      "rule_id": "long-paragraph",
      "message": "段落过长",
      "line": 42,
      "severity": "warning"
    }
  ]
}

```

### export_sarif(result: FormatResult) -> str

导出为 SARIF 格式（用于 CI/CD）。


from markdown_formatter.exporters import export_sarif

sarif_str = export_sarif(result)

```

### export_markdown(result: FormatResult) -> str

导出为 Markdown 格式的报告。

from markdown_formatter.exporters import export_markdown

report = export_markdown(result)
print(report)

```

**报告结构：**


# Markdown 格式化报告

## 摘要

- 更改的行：5
- 应用的规则：2
- 发现的问题：1

## 应用的规则

- trailing-spaces
- heading-space

## 问题

- 行 10 (warning): 段落过长 (850 字符)

```

---

## CLI 命令

### format 命令

格式化 Markdown 文件。

markdown-formatter format [OPTIONS] [FILES]...

```

**选项：**

| 选项 | 简写 | 描述 |
|------|------|------|
| `--preset` | `-p` | 预设配置（默认：standard） |
| `--check` | `-c` | 检查模式，不修改文件 |
| `--output` | `-o` | 输出文件路径 |
| `--format` | `-f` | 输出格式（markdown/json/sarif） |
| `--enable` | `-e` | 启用特定规则 |
| `--disable` | `-d` | 禁用特定规则 |

**示例：**


# 基本格式化

markdown-formatter format document.md

# 使用预设

markdown-formatter format paper.md --preset ieee

# 检查模式

markdown-formatter format doc.md --check

# 输出 JSON

markdown-formatter format doc.md --format json --output report.json

# 启用/禁用规则

markdown-formatter format doc.md -e trailing-spaces -d list-indent

# 批量处理

markdown-formatter format **/*.md --preset github

```

### list-rules 命令

列出所有可用规则。

markdown-formatter list-rules

```

**输出示例：**


Available Rules:

WHITESPACE:
  trailing-spaces    (enabled) - Remove trailing spaces from lines
  eof-newline        (enabled) - Ensure file ends with a single newline
  consecutive-blanks (enabled) - Limit consecutive blank lines

HEADING:
  heading-space      (enabled) - Ensure space after # in headings
  ...

```

### list-presets 命令

列出所有可用预设。

markdown-formatter list-presets

```

**输出示例：**


Available Presets:

Standard   (standard)
  Description: Balanced rules for most use cases
  Rules: 9

GitHub     (github)
  Description: GitHub Flavored Markdown style
  Rules: 10
...

```

### echo 命令

格式化命令行提供的字符串。

markdown-formatter echo [OPTIONS] CONTENT

```

**示例：**


markdown-formatter echo "# Hello   World" --preset standard

# 输出: # Hello World

```

---

## 完整示例

### 基本格式化

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

# 创建引擎

engine = FormatEngine()
register_all_rules(engine)

# 格式化内容

content = """

# Hello World

This is a test.

"""
result = engine.format(content, **get_preset("standard"))

print(result.formatted)

# 输出:

# # Hello World

# This is a test.

```

### 自定义配置


from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules
from markdown_formatter.core.models import RuleOptions

engine = FormatEngine()
register_all_rules(engine)

# 自定义选项

result = engine.format(
    content,
    enabled_rules=["trailing-spaces", "heading-space", "list-marker-style"],
    list_marker="*",
    max_consecutive_blank_lines=2
)

```

### 处理结果

result = engine.format(content)

# 检查更改

if result.has_changes:
    print(f"更改了 {len(result.changed_lines)} 行")
    for rule in result.applied_rules:
        print(f"应用规则: {rule}")

# 处理问题

for issue in result.lint_results:
    print(f"行 {issue.line}: {issue.message} ({issue.severity})")
    if issue.fixable:
        print("  可自动修复")

```

### 批量处理


from pathlib import Path

engine = FormatEngine()
register_all_rules(engine)

for md_file in Path(".").glob("**/*.md"):
    content = md_file.read_text(encoding="utf-8")
    result = engine.format(content, **get_preset("github"))

    if result.has_changes:
        md_file.write_text(result.formatted, encoding="utf-8")
        print(f"已格式化: {md_file}")

```

### 与 CI/CD 集成

import sys
from pathlib import Path

def check_markdown():
    engine = FormatEngine()
    register_all_rules(engine)

    has_issues = False
    for md_file in Path(".").glob("**/*.md"):
        content = md_file.read_text(encoding="utf-8")
        result = engine.format(content, **get_preset("strict"))

        if result.has_changes or result.lint_results:
            print(f"{md_file}: 发现问题")
            has_issues = True

    return 1 if has_issues else 0

if __name__ == "__main__":
    sys.exit(check_markdown())

```
