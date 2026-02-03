# Markdown Formatter 使用示例

本文档包含 markdown-formatter 的实际使用示例，展示各种场景下的输入输出对比。

## 目录

- [基本格式化示例](#基本格式化示例)
- [列表格式化](#列表格式化)
- [标题格式化](#标题格式化)
- [代码块格式化](#代码块格式化)
- [学术写作检查](#学术写作检查)
- [拼写检查](#拼写检查)
- [CI/CD 集成](#cicd-集成)
- [Python API 使用](#python-api-使用)

## 基本格式化示例

### 场景：修复常见格式问题

**输入（`document.md`）：**

# Hello World

This is a test document with some formatting issues.

It has multiple blank lines above and below.

And trailing spaces.

```

**命令：**


markdown-formatter format document.md --preset standard

```

**输出：**

# Hello World

This is a test document with some formatting issues.

It has multiple blank lines above and below.

And trailing spaces.

```

**修复内容：**
- ✅ 在 `#` 后添加空格
- ✅ 删除行尾空格
- ✅ 将多个连续空行减少为一个
- ✅ 确保文件以换行符结尾

## 列表格式化

### 场景：统一列表标记和缩进

**输入（`lists.md`）：**


购物清单：

* 苹果
+ 香蕉
- 橙子

嵌套列表：

* 第一项
  * 子项 1
  * 子项 2
    * 深层子项

```

**命令：**

markdown-formatter format lists.md --preset github

```

**输出：**


购物清单：

- 苹果
- 香蕉
- 橙子

嵌套列表：

- 第一项
  - 子项 1
  - 子项 2
    - 深层子项

```

**修复内容：**
- ✅ 统一所有列表标记为 `-`
- ✅ 标准化列表缩进（2空格）
- ✅ 保持嵌套结构

### 场景：保留原始列表标记

**输入：**

- 重点 1
- 重点 2
- 重点 3

```

**命令：**


markdown-formatter format lists.md --preset writing

```

**输出：**

- 重点 1
- 重点 2
- 重点 3

```

**说明：** `writing` 预设不包含 `list-marker-style` 规则，保留原始标记。

## 标题格式化

### 场景：标准化标题空行

**输入（`headings.md`）：**


# 第一章 概述

内容...

## 1.1 背景

更多内容...

### 研究方法

# 第二章 实现

```

**命令：**

markdown-formatter format headings.md --preset standard

```

**输出：**


# 第一章 概述

内容...

## 1.1 背景

更多内容...

### 研究方法

# 第二章 实现

```

**修复内容：**
- ✅ 在 `#` 后添加空格
- ✅ 确保标题前后有一个空行
- ✅ 文件以换行符结尾

## 代码块格式化

### 场景：统一代码围栏样式

**输入（`code.md`）：**

使用三个波浪号：

```

def hello():
    print("Hello")


使用三个反引号：


```

def world():
    print("World")

```

**命令：**


markdown-formatter format code.md --preset standard

```

**输出：**

使用三个波浪号：

```

def hello():
    print("Hello")


使用三个反引号：

```

def world():
    print("World")

```

**修复内容：**
- ✅ 统一代码围栏为 ````
- ✅ 在代码块前后添加空行

## 学术写作检查

### 场景：IEEE 格式论文检查

**输入（`paper.md`）：**

# Introduction

This paper presents a novel approach to machine learning.

## Background

Previous work [1] has shown promising results.

Figure 1 shows the architecture.

## Methodology

Our method builds on [2] and improves accuracy.

Table 1 presents the results.

## Results

As shown in Figure 2, the performance is improved.

## References

[1] Smith, J. "Machine Learning Basics", Journal of AI, 2020.
[2] Doe, J. "Advanced Techniques", Proceedings of ICLR, 2021.

```

**命令：**


markdown-formatter format paper.md --preset ieee --check

```

**检查输出：**

--- paper.md ---

Lint Results:

Heading Structure:
  ⚠️  行 1: 标题应使用编号格式 (1. Introduction)
  ⚠️  行 7: 标题应使用编号格式 (2. Background)

Figure References:
  ⚠️  行 4: 图表引用应在描述后 (Figure 1)

Citation Format:
  ⚠️  行 8: 引用格式应符合 IEEE 标准 [1]

Missing Sections:
  ❌ 行 1: 缺少 Abstract 部分
  ❌ 行 1: 缺少 Keywords 部分

```

**修复建议：**

1. 添加摘要和关键词
2. 使用编号标题
3. 规范图表引用格式
4. 检查引用格式

**修复后的输入：**


# Abstract

This paper presents a novel approach to machine learning that improves accuracy.

# Keywords

Machine learning, neural networks, deep learning

# 1. Introduction

This paper presents a novel approach to machine learning.

## 1.1 Background

Previous work [1] has shown promising results.

The system architecture is shown in Fig. 1.

## 1.2 Methodology

Our method builds on [2] and improves accuracy.

# 2. Results

The experimental results are presented in Table 1.

As shown in Fig. 2, the performance is improved.

# References

[1] J. Smith, "Machine learning basics," J. AI, vol. 10, no. 2, pp. 123-145, 2020.

[2] J. Doe, "Advanced techniques," in Proc. ICLR, 2021, pp. 456-478.

```

### 场景：APA 格式检查

**输入（`apa_paper.md`）：**

# Abstract

Research on social media effects.

# 1. Introduction

Social media has changed communication (Smith, 2020).

Figure 1 shows user engagement patterns.

# References

Smith, J. (2020). Social Media and Communication. Journal of Digital Life.

```

**命令：**


markdown-formatter format apa_paper.md --preset apa --check

```

**检查输出：**

Lint Results:

Missing Sections:
  ❌ 行 1: 缺少 Keywords 部分

Figure Format:
  ⚠️  行 8: 图表标题格式应为 "Figure 1" (不含冒号)

```

**修复后的输入：**


# Abstract

Research on social media effects.

# Keywords

social media, communication, digital behavior

# 1. Introduction

Social media has changed communication (Smith, 2020).

User engagement patterns are shown in Figure 1.

# References

Smith, J. (2020). Social media and communication. Journal of Digital Life, 15(3), 123-145.

```

## 拼写检查

### 场景：英文拼写检查

**前置条件：**

pip install pyspellchecker

```

**输入（`english.md`）：**


# Spell Check Demo

This is a test documnt with some typos.
The word "recieve" is misspelled.
Custom terminology like "API" should be handled.

```

**命令：**

markdown-formatter format english.md --preset english-spell --check

```

**检查输出：**


Lint Results:

Spelling:
  ⚠️  行 3: 可能的拼写错误: "documnt" -> "document"
  ⚠️  行 4: 可能的拼写错误: "recieve" -> "receive"

```

### 场景：中文拼写检查

**输入（`chinese.md`）：**

# 拼写检查示例

这是一个测试文档，包含一些拼写错误。
"帐号"应该写作"账号"。
自定义术语如"API"应该被正确处理。

```

**命令：**


markdown-formatter format chinese.md --preset spellcheck --check

```

**检查输出：**

Lint Results:

Spelling:
  ⚠️  行 3: 可能的拼写错误: "帐号" -> "账号"

```

### 场景：自定义拼写词典

**Python 代码：**


from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 创建自定义忽略列表

custom_content = """
The API documentation is available.
Our microservices architecture uses REST.
"""

result = engine.format(
    custom_content,
    enabled_rules=["trailing-spaces", "eof-newline", "english-spelling"],
    enable_english_spell=True,
    english_spell_ignore=["api", "microservices", "rest"]
)

print(result.formatted)

```

## CI/CD 集成

### 场景：GitHub Actions 工作流

**`.github/workflows/markdown-check.yml`：**

name: Markdown Format Check

on: [push, pull_request]

jobs:
  markdown-check:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v3

    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'

    - name: Install markdown-formatter
      run: pip install markdown-formatter

    - name: Check Markdown Format
      run: |
        markdown-formatter format **/*.md --check --preset strict

    - name: Generate SARIF Report
      if: failure()
      run: |
        markdown-formatter format **/*.md --check --preset strict --format sarif --output results.sarif

    - name: Upload SARIF
      if: failure()
      uses: github/codeql-action/upload-sarif@v2
      with:
        sarif_file: results.sarif

```

### 场景：Pre-commit Hook

**`.pre-commit-config.yaml`：**


repos:
  - repo: local
    hooks:
      - id: markdown-formatter
        name: Markdown Formatter
        entry: markdown-formatter format --check --preset github
        language: system
        files: \.md$

```

**安装和使用：**

# 安装 pre-commit

pip install pre-commit

# 安装钩子

pre-commit install

# 手动运行

pre-commit run markdown-formatter --all-files

```

### 场景：Makefile 集成

**Makefile：**


.PHONY: format format-check lint

# 格式化所有 Markdown 文件

format:
	@echo "Formatting Markdown files..."
	markdown-formatter format **/*.md --preset github

# 检查格式（用于 CI）

format-check:
	@echo "Checking Markdown format..."
	markdown-formatter format **/*.md --check --preset strict

# 生成报告

lint:
	@echo "Generating lint report..."
	markdown-formatter format **/*.md --check --preset ieee --format json --output lint-report.json

```

**使用：**

make format          # 格式化文件
make format-check    # 检查格式
make lint           # 生成报告

```

## Python API 使用

### 场景：基本格式化


from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

# 创建引擎

engine = FormatEngine()
register_all_rules(engine)

# 读取文件

with open("document.md", "r", encoding="utf-8") as f:
    content = f.read()

# 格式化

result = engine.format(content, **get_preset("standard"))

# 输出结果

print(f"应用的规则: {result.applied_rules}")
print(f"更改的行数: {len(result.changed_lines)}")
print(f"发现的问题: {len(result.lint_results)}")

# 保存结果

if result.has_changes:
    with open("document.md", "w", encoding="utf-8") as f:
        f.write(result.formatted)

```

### 场景：自定义规则集

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# 自定义配置

custom_config = {
    "enabled_rules": [
        "trailing-spaces",
        "eof-newline",
        "heading-space",
        "list-marker-style",
    ],
    "list_marker": "*",
    "max_consecutive_blank_lines": 2,
}

result = engine.format(content, **custom_config)

```

### 场景：处理多个文件


from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

engine = FormatEngine()
register_all_rules(engine)

# 批量处理

for md_file in Path(".").glob("**/*.md"):
    content = md_file.read_text(encoding="utf-8")
    result = engine.format(content, **get_preset("github"))

    if result.has_changes:
        md_file.write_text(result.formatted, encoding="utf-8")
        print(f"✓ 已格式化: {md_file}")
    else:
        print(f"- 无需更改: {md_file}")

```

### 场景：生成 HTML 报告

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset
from markdown_formatter.exporters import export_markdown
import markdown

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(content, **get_preset("strict"))

# 生成 Markdown 报告

report = export_markdown(result)

# 转换为 HTML

html = markdown.markdown(report)

# 保存 HTML 报告

with open("report.html", "w", encoding="utf-8") as f:
    f.write(f"""
<!DOCTYPE html>
<html>
<head>
    <title>格式化报告</title>
    <style>
        body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
        .warning {{ color: orange; }}
        .error {{ color: red; }}
        .info {{ color: blue; }}
    </style>
</head>
<body>
{html}
</body>
</html>
    """)

```

### 场景：集成到 Web 应用


from flask import Flask, request, jsonify
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

app = Flask(__name__)

# 全局引擎

engine = FormatEngine()
register_all_rules(engine)

@app.route("/api/format", methods=["POST"])
def format_markdown():
    """格式化 Markdown API"""
    data = request.json
    content = data.get("content", "")
    preset = data.get("preset", "standard")

    try:
        result = engine.format(content, **get_preset(preset))

        return jsonify({
            "success": True,
            "formatted": result.formatted,
            "has_changes": result.has_changes,
            "applied_rules": result.applied_rules,
            "issues": [
                {
                    "line": issue.line,
                    "message": issue.message,
                    "severity": issue.severity
                }
                for issue in result.lint_results
            ]
        })
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)

```

**使用示例（curl）：**

curl -X POST http://localhost:5000/api/format \
  -H "Content-Type: application/json" \
  -d '{
    "content": "#Hello World\n\nTest content.",
    "preset": "standard"
  }'

```

## 高级场景

### 场景：按需选择预设


from markdown_formatter.presets.definitions import get_available_presets, get_preset

def smart_format(content, file_path):
    """根据文件名智能选择预设"""

    # README 文件使用 GitHub 预设
    if "README" in file_path.upper():
        return get_preset("github")

    # 论文文件使用学术预设
    if any(keyword in file_path for keyword in ["paper", "thesis", "article"]):
        if "ieee" in file_path.lower():
            return get_preset("ieee")
        elif "acm" in file_path.lower():
            return get_preset("acm")
        else:
            return get_preset("apa")

    # 默认使用标准预设
    return get_preset("standard")

```

### 场景：差异报告

import difflib
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

def show_diff(original, formatted):
    """显示格式化前后的差异"""
    diff = difflib.unified_diff(
        original.splitlines(keepends=True),
        formatted.splitlines(keepends=True),
        fromfile="original",
        tofile="formatted",
        lineterm=""
    )
    print("".join(diff))

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(content, **get_preset("standard"))

if result.has_changes:
    print("发现更改：")
    show_diff(result.original, result.formatted)

```

### 场景：统计报告


from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset
from collections import Counter

def generate_statistics(results):
    """生成格式化统计报告"""
    total_files = len(results)
    files_with_changes = sum(1 for r in results if r.has_changes)
    total_issues = sum(len(r.lint_results) for r in results)

    # 规则使用统计
    rule_counter = Counter()
    for result in results:
        rule_counter.update(result.applied_rules)

    # 严重程度统计
    severity_counter = Counter()
    for result in results:
        for issue in result.lint_results:
            severity_counter[issue.severity] += 1

    print(f"=== 格式化统计报告 ===")
    print(f"总文件数: {total_files}")
    print(f"有更改的文件: {files_with_changes}")
    print(f"总问题数: {total_issues}")
    print(f"\n最常用的规则:")
    for rule, count in rule_counter.most_common(5):
        print(f"  {rule}: {count} 次")
    print(f"\n问题严重程度:")
    for severity, count in severity_counter.items():
        print(f"  {severity}: {count} 个")

# 使用

results = []
for md_file in Path(".").glob("**/*.md"):
    content = md_file.read_text(encoding="utf-8")
    result = engine.format(content, **get_preset("standard"))
    results.append(result)

generate_statistics(results)

```

这些示例展示了 markdown-formatter 在各种场景下的应用。根据你的具体需求选择合适的预设和配置。
