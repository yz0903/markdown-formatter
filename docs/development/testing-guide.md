# 测试指南

本文档介绍如何使用 markdown-formatter 的测试用例。

## 目录

- [运行测试](#运行测试)
- [测试结构](#测试结构)
- [使用示例文件测试](#使用示例文件测试)
- [编写测试用例](#编写测试用例)

## 运行测试

### 前置条件

确保已安装项目及测试依赖：

```bash
# 安装项目（包含测试依赖）
uv pip install -e ".[dev]"

# 或使用 pip
pip install -e ".[dev]"
```

### 基础测试命令

```bash
# 运行所有测试
pytest

# 运行测试并显示详细输出
pytest -v

# 运行测试并显示打印输出
pytest -s
```

---

### 运行特定测试

#### 按文件运行

```bash
# 测试核心引擎
pytest tests/test_engine.py

# 测试特定规则
pytest tests/test_rules/test_whitespace_rules.py

# 测试学术规则
pytest tests/test_rules/test_academic_rules.py
```

#### 按测试名运行

```bash
# 运行特定测试
pytest tests/test_rules/test_whitespace_rules.py::test_trailing_spaces_removes_spaces

# 运行多个测试
pytest tests/test_rules/test_whitespace_rules.py::test_trailing_spaces_removes_spaces \
       tests/test_rules/test_whitespace_rules.py::test_eof_newline_adds_newline
```

#### 按类别运行

```bash
# 运行所有规则测试
pytest tests/test_rules/

# 运行所有测试并按关键字过滤
pytest -k whitespace
pytest -k "trailing"
pytest -k "heading or list"
```

---

### 测试覆盖率

```bash
# 生成覆盖率报告
pytest --cov=markdown_formatter --cov-report=html

# 查看报告
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
```

---

### 并行运行

```bash
# 使用 pytest-xdist 并行运行
pytest -n auto  # 自动检测 CPU 核心数

# 指定并行进程数
pytest -n 4
```

---

## 测试结构

### 测试目录结构

```
tests/
├── conftest.py                    # pytest 配置和 fixture
├── test_engine.py                  # 核心引擎测试
├── test_presets.py                 # 预设配置测试
├── test_rules/                     # 规则测试目录
│   ├── __init__.py
│   ├── test_whitespace_rules.py    # 空白规则测试
│   ├── test_heading_rules.py       # 标题规则测试
│   ├── test_list_rules.py          # 列表规则测试
│   ├── test_academic_rules.py     # 学术规则测试
│   ├── test_heading_hierarchy.py   # 标题层级测试
│   ├── test_heading_toc.py         # TOC 生成测试
│   ├── test_unwrapped_code.py      # 未包裹代码检测测试
│   └── test_writing_rules.py      # 写作规则测试
└── test_utils/                     # 工具函数测试
    └── test_heading_tree.py        # 标题树工具测试
```

---

### 测试覆盖范围

| 测试文件 | 测试内容 | 测试数量 |
|---------|---------|---------|
| `test_engine.py` | 核心引擎功能 | 10+ |
| `test_presets.py` | 预设配置 | 6+ |
| `test_whitespace_rules.py` | 空白规则 | 5+ |
| `test_heading_rules.py` | 标题规则 | 10+ |
| `test_list_rules.py` | 列表规则 | 4+ |
| `test_academic_rules.py` | 学术规则 | 10+ |
| `test_heading_hierarchy.py` | 标题层级 | 3+ |
| `test_heading_toc.py` | TOC生成 | 5+ |
| `test_unwrapped_code.py` | 未包裹代码 | 4+ |
| `test_writing_rules.py` | 写作规则 | 4+ |
| `test_heading_tree.py` | 工具函数 | 3+ |

---

## 使用示例文件测试

### 测试单个示例文件

使用之前生成的示例文件来测试格式化：

```bash
# 测试格式化示例
cd examples/basic

# 查看示例文件内容
cat 01_trailing_spaces.md

# 使用 markdown-formatter 格式化示例
markdown-formatter format 01_trailing_spaces.md --preset standard
```

---

### 批量测试示例文件

```bash
# 测试所有基础规则示例
for file in examples/basic/*.md; do
    echo "Testing: $file"
    markdown-formatter format "$file" --preset standard
done

# 测试所有预设示例
for file in examples/presets/*.md; do
    echo "Testing: $file"
    markdown-formatter format "$file" --check
done
```

---

### 验证示例结果

```bash
# 验证示例文件中的格式化结果
cd examples/academic

# 检查 IEEE 论文示例
markdown-formatter format 10_ieee_paper.md --preset ieee

# 检查是否与预期结果一致
```

---

## 编写测试用例

### 基本规则测试模板

```python
"""测试自定义规则."""

import pytest
from markdown_formatter.rules.base import BaseRule, RuleCategory
from markdown_formatter.core.models import RuleOptions


class MyCustomRule(BaseRule):
    """自定义规则示例."""

    def __init__(self):
        super().__init__(
            rule_id="my-custom",
            name="My Custom Rule",
            description="描述",
            category=RuleCategory.WHITESPACE,
            enabled=True,
        )

    def fix(self, content: str, options: RuleOptions) -> str:
        """修复内容."""
        # 实现修复逻辑
        return content

    def lint(self, content: str, options: RuleOptions, changed_lines=None):
        """检查内容。"""
        return []


def test_my_custom_rule_fix():
    """测试自定义规则的 fix 方法。"""
    rule = MyCustomRule()

    input_text = "input text"
    expected = "output text"

    result = rule.fix(input_text, RuleOptions())
    assert result == expected


def test_my_custom_rule_lint():
    """测试自定义规则的 lint 方法。"""
    rule = MyCustomRule()

    content = "test content"
    issues = rule.lint(content, RuleOptions(), set())

    assert len(issues) == expected_count
```

---

### 测试 Fix 规则

```python
def test_trailing_spaces():
    """测试删除行尾空格。"""
    from markdown_formatter.rules.whitespace import TrailingSpacesRule

    rule = TrailingSpacesRule()
    options = RuleOptions()

    # 测试空格删除
    input_text = "Line with spaces  \n"
    expected = "Line with spaces\n"

    result = rule.fix(input_text, options)
    assert result == expected


def test_trailing_spaces_with_tabs():
    """测试删除行尾制表符。"""
    rule = TrailingSpacesRule()
    options = RuleOptions()

    input_text = "Line with tabs\t\n"
    expected = "Line with tabs\n"

    result = rule.fix(input_text, options)
    assert result == expected
```

---

### 测试 Lint 规则

```python
def test_heading_depth_check():
    """测试标题深度检查。"""
    from markdown_formatter.rules.writing import HeadingDepthRule
    from markdown_formatter.core.models import RuleOptions, LintSeverity

    rule = HeadingDepthRule()
    options = RuleOptions(max_heading_depth=4)

    # 测试深度超限
    content = "# Title\n\n##### Too Deep"
    issues = rule.lint(content, options)

    assert len(issues) == 1
    assert issues[0].severity == LintSeverity.WARNING
    assert "5 exceeds maximum of 4" in issues[0].message


def test_english_spelling():
    """测试英文拼写检查。"""
    from markdown_formatter.rules.writing import EnglishSpellingRule

    rule = EnglishSpellingRule()

    # 模拟 spell checker
    class MockSpellChecker:
        def unknown(self, words):
            return ["wrng"]  # 模拟拼写错误

    rule._spell_checker = MockSpellChecker()

    options = RuleOptions(enable_english_spell=True)

    content = "This has a wrng word."
    issues = rule.lint(content, options, set())

    assert len(issues) >= 1
    assert any("wrng" in issue.message for issue in issues)
```

---

### 使用 Fixture

```python
import pytest
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules


@pytest.fixture
def engine():
    """创建配置好的引擎实例。"""
    engine = FormatEngine()
    register_all_rules(engine)
    return engine


def test_with_fixture(engine: FormatEngine):
    """使用 fixture 的测试。"""
    content = "#Test  \n\nContent."
    result = engine.format(content, enabled_rules=["trailing-spaces"])

    assert result.has_changes
    assert result.formatted == "#Test\n\nContent."
```

---

### 参数化测试

```python
import pytest


@pytest.mark.parametrize(
    "input_text,expected",
    [
        ("#Title", "# Title"),
        ("##Title", "## Title"),
        ("###Title", "### Title"),
        ("# Title", "# Title"),  # 已经正确的
    ],
)
def test_heading_space_variations(input_text, expected):
    """测试各种标题格式。"""
    from markdown_formatter.rules.heading import HeadingSpaceRule

    rule = HeadingSpaceRule()
    result = rule.fix(input_text, RuleOptions())
    assert result == expected
```

---

## 运行测试示例

### 1. 运行所有测试

```bash
# 确保在项目根目录
cd /mnt/f/opencode/Python/markdownpreview.org/markdown_formatter

# 运行所有测试
uv run python -m pytest

# 或直接使用 pytest
pytest
```

**预期输出：**
```
============================= test session starts ==============================
collected 137 items

tests/test_engine.py::test_engine_initialization PASSED
tests/test_engine.py::test_standard_preset PASSED
...
======================== 137 passed in 0.50s =============================
```

---

### 2. 运行特定规则测试

```bash
# 测试空白规则
pytest tests/test_rules/test_whitespace_rules.py -v

# 测试标题规则
pytest tests/test_rules/test_heading_rules.py::test_heading_space -v

# 测试 TOC 生成
pytest tests/test_rules/test_heading_toc.py::test_generate_toc_simple -v
```

---

### 3. 查看测试失败详情

```bash
# 显示详细输出
pytest -v

# 显示错误上下文（失败时显示更多上下文）
pytest --tb=long

# 进入调试模式（失败时进入 pdb）
pytest --pdb
```

---

### 4. 生成覆盖率报告

```bash
# 生成 HTML 覆盖率报告
pytest --cov=markdown_formatter --cov-report=html --cov-report=term

# 查看报告
cat htmlcov/index.html
```

---

## 使用示例文件作为测试

### 基于示例的集成测试

```python
"""使用示例文件进行集成测试。"""

from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset


def test_example_files():
    """测试所有示例文件可以被正确格式化。"""
    engine = FormatEngine()
    register_all_rules(engine)

    examples_dir = Path("examples")

    # 测试每个示例文件
    for example_file in examples_dir.rglob("*.md"):
        if example_file.name == "README.md":
            continue

        # 读取示例
        content = example_file.read_text(encoding="utf-8")

        # 提取 frontmatter 中的 preset
        preset = "standard"  # 默认

        # 如果需要，可以解析 frontmatter 获取 preset
        # 然后格式化
        try:
            result = engine.format(content, **get_preset(preset))
            assert result.formatted is not None
            print(f"✅ {example_file.name}")
        except Exception as e:
            print(f"❌ {example_file.name}: {e}")


if __name__ == "__main__":
    test_example_files()
```

---

## 测试最佳实践

### 1. 编写可测试的代码

```python
# 好的实践：函数式、纯函数
def fix_heading(content: str) -> str:
    return re.sub(r"^(#+)([^#\s])", r"\1 \2", content)

# 避免：依赖状态
def fix_heading_with_state(content: str) -> str:
    if not hasattr(fix_heading_with_state, "state"):
        fix_heading_with_state.state = True
    # ... 可能产生副作用
```

---

### 2. 使用描述性的测试名

```python
# 好的实践
def test_trailing_spaces_removed_from_single_line():
    """测试删除单行的行尾空格。"""
    pass

# 避免：模糊的名字
def test_trailing_1():
    pass
```

---

### 3. AAA 模式（Arrange-Act-Assert）

```python
def test_eof_newline():
    """测试 EOF 换行规则。"""
    # Arrange（准备）
    rule = EofNewlineRule()
    content = "Content"

    # Act（执行）
    result = rule.fix(content, RuleOptions())

    # Assert（断言）
    assert result == "Content\n"
```

---

### 4. 测试边缘情况

```python
def test_empty_content():
    """测试空内容。"""
    rule = TrailingSpacesRule()
    result = rule.fix("", RuleOptions())
    assert result == "\n"


def test_only_code_blocks():
    """测试只有代码块的内容。"""
    rule = TrailingSpacesRule()
    content = "```\ncode  \n```\n"
    result = rule.fix(content, RuleOptions())
    assert "code  " in result  # 代码块内的空格保留
```

---

## 调试测试

### 在测试中使用断点

```python
def test_with_breakpoint():
    """在断点处停止。"""
    rule = TrailingSpacesRule()
    content = "Test  "

    import pdb; pdb.set_trace()  # 设置断点

    result = rule.fix(content, RuleOptions())
    assert result == "Test"
```

运行：
```bash
pytest tests/test_rules/test_whitespace_rules.py::test_with_breakpoint
```

---

### 打印调试信息

```python
def test_with_debug_output():
    """带调试输出的测试。"""
    rule = TrailingSpacesRule()
    content = "Test  "

    result = rule.fix(content, RuleOptions())

    # 调试：打印结果
    print(f"Input: {repr(content)}")
    print(f"Output: {repr(result)}")

    assert result == "Test"
```

运行：
```bash
pytest tests/test_rules/test_whitespace_rules.py::test_with_debug_output -s
```

---

## 常见问题

### Q: 测试失败怎么办？

```bash
# 查看详细错误
pytest -v --tb=short

# 只运行失败的测试
pytest --lf

# 进入调试模式
pytest --pdb
```

---

### Q: 如何测试自定义规则？

```python
# 1. 创建测试文件 tests/test_rules/test_my_rule.py

def test_my_rule():
    from my_module import MyRule
    rule = MyRule()

    result = rule.fix("input", RuleOptions())
    assert result == "expected"

# 2. 运行测试
pytest tests/test_rules/test_my_rule.py
```

---

### Q: 如何测试示例文件？

```bash
# 运行示例文件测试
pytest tests/test_integration/test_examples.py
```

---

### Q: 测试依赖缺失怎么办？

```bash
# 安装测试依赖
uv pip install -e ".[dev]"

# 或单独安装
uv pip install pytest pytest-cov pytest-xdist
```

---

## 参考文档

- [开发指南](../docs/development/getting-started.md) - 开发环境设置
- [测试指南](../docs/development/testing.md) - 测试最佳实践
- [代码风格](../docs/development/code-style.md) - 代码规范
- [添加规则](../docs/development/adding-rules.md) - 创建自定义规则
