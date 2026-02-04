# Testing Guidelines

This guide covers testing conventions and best practices for markdown-formatter.

## Overview

The project uses **pytest** for testing with the following structure:

```
tests/
├── test_engine.py           # Core engine tests
├── test_rules/
│   ├── __init__.py
│   ├── test_whitespace.py   # Whitespace rule tests
│   ├── test_heading.py      # Heading rule tests
│   ├── test_list.py         # List rule tests
│   ├── test_code.py         # Code rule tests
│   ├── test_writing.py      # Writing rule tests
│   └── test_academic.py     # Academic rule tests
├── test_presets.py          # Preset tests
└── test_exporters.py        # Exporter tests
```

## Running Tests

### Basic Commands

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage
pytest --cov=markdown_formatter --cov-report=html

# Run specific test file
pytest tests/test_rules/test_whitespace.py

# Run specific test
pytest tests/test_rules/test_whitespace.py::test_trailing_spaces

# Run with only failed tests from last run
pytest --lf
```

### Coverage

```bash
# Generate coverage report
pytest --cov=markdown_formatter --cov-report=html

# View in browser
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
```

### Debugging

```bash
# Drop into debugger on failure
pytest --pdb

# Show print statements
pytest -s

# Stop on first error
pytest -x
```

## Test Structure

### Rule Test Template

```python
"""Tests for whitespace rules."""

import pytest
from markdown_formatter.rules.whitespace import TrailingSpacesRule
from markdown_formatter.core.models import RuleOptions


class TestTrailingSpacesRule:
    """Test trailing spaces rule."""

    def test_fix_simple(self):
        """Test simple trailing space removal."""
        rule = TrailingSpacesRule()

        input_text = "Line with spaces at end.  "
        expected = "Line with spaces at end."

        result = rule.fix(input_text, RuleOptions())
        assert result == expected

    def test_fix_multiple_lines(self):
        """Test multiple lines with trailing spaces."""
        rule = TrailingSpacesRule()

        input_text = """Line one.
Line two.  \t
Line three."""

        expected = """Line one.
Line two.
Line three."""

        result = rule.fix(input_text, RuleOptions())
        assert result == expected

    def test_fix_preserves_code_blocks(self):
        """Test that code blocks are preserved."""
        rule = TrailingSpacesRule()

        input_text = """Text.

```python
code = "with    spaces    "
```

Text."""

        result = rule.fix(input_text, RuleOptions())

        # Code block content should be preserved
        assert 'code = "with    spaces    "' in result

    @pytest.mark.parametrize(
        "input,output",
        [
            ("test ", "test"),
            ("test\t", "test"),
            ("test  \t", "test"),
            ("test", "test"),
        ],
    )
    def test_fix_variations(self, input, output):
        """Test various trailing whitespace patterns."""
        rule = TrailingSpacesRule()
        result = rule.fix(input, RuleOptions())
        assert result == output
```

## Test Categories

### 1. Unit Tests

Test individual methods:

```python
def test_fix_method():
    """Test fix() method in isolation."""
    rule = MyRule()
    result = rule.fix("input", RuleOptions())
    assert result == "expected"

def test_lint_method():
    """Test lint() method in isolation."""
    rule = MyRule()
    issues = rule.lint("content", RuleOptions(), set())
    assert len(issues) == expected
```

### 2. Integration Tests

Test rules working together:

```python
def test_multiple_rules():
    """Test multiple rules applied together."""
    from markdown_formatter import FormatEngine
    from markdown_formatter.presets.definitions import register_all_rules

    engine = FormatEngine()
    register_all_rules(engine)

    result = engine.format(content, **preset)

    assert "trailing-spaces" in result.applied_rules
    assert "heading-space" in result.applied_rules
```

### 3. Property-Based Tests

Test with many inputs:

```python
@pytest.mark.parametrize("input,expected", [
    ("#Title", "# Title"),
    ("##Title", "## Title"),
    ("###Title", "### Title"),
    ("# Title", "# Title"),  # Already correct
])
def test_heading_space_variations(input, expected):
    """Test heading space rule with various inputs."""
    rule = HeadingSpaceRule()
    result = rule.fix(input, RuleOptions())
    assert result == expected
```

### 4. Edge Case Tests

Test boundary conditions:

```python
def test_empty_content():
    """Test with empty content."""
    rule = MyRule()
    result = rule.fix("", RuleOptions())
    assert result == "\n"  # EOF newline rule

def test_only_headings():
    """Test with only headings."""
    rule = MyRule()
    content = "# Title\n\n## Subtitle"
    result = rule.fix(content, RuleOptions())
    assert result == expected

def test_code_blocks_only():
    """Test with only code blocks."""
    rule = MyRule()
    content = "```python\ncode\n```"
    result = rule.fix(content, RuleOptions())
    # Should preserve code
```

## Testing Fix Rules

### Basic Fix Test

```python
def test_fix_basic():
    """Test basic fix functionality."""
    rule = TrailingSpacesRule()

    input_text = "text with trailing spaces   "
    expected = "text with trailing spaces"

    result = rule.fix(input_text, RuleOptions())
    assert result == expected
```

### Fix with Options

```python
def test_fix_with_options():
    """Test fix with custom options."""
    rule = ConsecutiveBlanksRule()

    input_text = "Line1\n\n\n\nLine2"
    expected = "Line1\n\n\nLine2"  # max 2 blanks

    options = RuleOptions(max_consecutive_blank_lines=2)
    result = rule.fix(input_text, options)
    assert result == expected
```

### Idempotent Fix

```python
def test_fix_is_idempotent():
    """Test that running fix multiple times produces same result."""
    rule = TrailingSpacesRule()

    input_text = "text   "
    once = rule.fix(input_text, RuleOptions())
    twice = rule.fix(once, RuleOptions())

    assert once == twice
```

## Testing Lint Rules

### Basic Lint Test

```python
def test_lint_finds_issues():
    """Test that lint finds expected issues."""
    rule = HeadingDepthRule()

    content = "# Title\n\n##### Too Deep"
    options = RuleOptions(max_heading_depth=4)

    issues = rule.lint(content, options, set())

    assert len(issues) == 1
    assert issues[0].rule_id == "heading-depth"
    assert issues[0].line == 3
```

### Lint with Changed Lines Filter

```python
def test_lint_respects_changed_lines():
    """Test that changed_lines filter works."""
    rule = HeadingDepthRule()

    content = "# Title\n\n##### Too Deep\n###### Even Deeper"
    options = RuleOptions(max_heading_depth=4)

    # Only check line 3
    issues = rule.lint(content, options, changed_lines={3})

    assert len(issues) == 1
    assert issues[0].line == 3
```

### No Issues Test

```python
def test_lint_no_issues():
    """Test that lint returns empty when no issues."""
    rule = HeadingDepthRule()

    content = "# Title\n\n## Subtitle"
    options = RuleOptions(max_heading_depth=4)

    issues = rule.lint(content, options, set())

    assert len(issues) == 0
```

## Testing Engine

### Format Test

```python
def test_engine_format():
    """Test basic formatting."""
    from markdown_formatter import FormatEngine
    from markdown_formatter.presets.definitions import register_all_rules

    engine = FormatEngine()
    register_all_rules(engine)

    content = "#Title\n\nText"
    result = engine.format(content)

    assert "# Title" in result.formatted
    assert "heading-space" in result.applied_rules
```

### No Changes Test

```python
def test_engine_no_changes():
    """Test with content that needs no changes."""
    engine = FormatEngine()
    register_all_rules(engine)

    content = "# Title\n\nText."
    result = engine.format(content)

    assert not result.has_changes
    assert len(result.changed_lines) == 0
```

### Preset Test

```python
def test_engine_with_preset():
    """Test formatting with preset."""
    from markdown_formatter.presets.definitions import get_preset

    engine = FormatEngine()
    register_all_rules(engine)

    config = get_preset("standard")
    result = engine.format(content, **config)

    assert "trailing-spaces" in result.applied_rules
```

## Test Fixtures

### Content Fixtures

```python
# tests/conftest.py

@pytest.fixture
def sample_content():
    """Sample markdown content for testing."""
    return """# Title

Some text with trailing spaces.

## Subtitle

More text.
"""

@pytest.fixture
def engine_with_rules():
    """Engine with all rules registered."""
    engine = FormatEngine()
    register_all_rules(engine)
    return engine
```

### Using Fixtures

```python
def test_with_fixture(sample_content, engine_with_rules):
    """Test using fixtures."""
    result = engine_with_rules.format(sample_content)
    assert result.has_changes
```

## Parameterized Tests

### Multiple Inputs

```python
@pytest.mark.parametrize("input,expected", [
    ("#Title", "# Title"),
    ("##Title", "## Title"),
    ("###Title", "### Title"),
])
def test_heading_space_variations(input, expected):
    """Test various heading formats."""
    rule = HeadingSpaceRule()
    assert rule.fix(input, RuleOptions()) == expected
```

### Multiple Options

```python
@pytest.mark.parametrize("max_blanks,input_len,output_len", [
    (1, 5, 1),  # Reduce 5 blanks to 1
    (2, 5, 2),  # Reduce 5 blanks to 2
    (3, 5, 3),  # Reduce 5 blanks to 3
])
def test_consecutive_blanks_variations(max_blanks, input_len, output_len):
    """Test various max_blank settings."""
    rule = ConsecutiveBlanksRule()
    input_text = "\n" * input_len
    options = RuleOptions(max_consecutive_blank_lines=max_blanks)

    result = rule.fix(input_text, options)
    assert result.count("\n") == output_len
```

## Mocking

### Mocking Dependencies

```python
from unittest.mock import Mock, patch

def test_spell_check_with_mock():
    """Test spell checking with mocked checker."""
    from markdown_formatter.rules.writing import EnglishSpellingRule

    rule = EnglishSpellingRule()

    # Mock the spell checker
    with patch.object(rule, '_get_spell_checker') as mock_getter:
        mock_checker = Mock()
        mock_checker.unknown.return_value = ["wrng"]
        mock_getter.return_value = mock_checker

        options = RuleOptions(enable_english_spell=True)
        issues = rule.lint("This is wrng.", options, set())

        assert len(issues) == 1
        assert "wrng" in issues[0].message
```

## Test Organization

### Group by Rule

```python
# tests/test_rules/test_whitespace.py

class TestTrailingSpacesRule:
    """Tests for TrailingSpacesRule."""
    # All tests for this rule

class TestEofNewlineRule:
    """Tests for EofNewlineRule."""
    # All tests for this rule
```

### Group by Functionality

```python
class TestFixMethods:
    """Tests for fix() methods across rules."""

class TestLintMethods:
    """Tests for lint() methods across rules."""

class TestCodeBlockProtection:
    """Tests for code block protection."""
```

## Best Practices

### 1. Descriptive Names

```python
# Good
def test_trailing_spaces_removed_from_single_line():
    pass

# Avoid
def test_trailing_1():
    pass
```

### 2. One Assertion Per Test

```python
# Good
def test_fix_removes_trailing_spaces():
    result = rule.fix("text  ", RuleOptions())
    assert result == "text"

def test_fix_removes_trailing_tabs():
    result = rule.fix("text\t", RuleOptions())
    assert result == "text"

# Avoid
def test_fix_removes_whitespace():
    result = rule.fix("text  \t", RuleOptions())
    assert result == "text"
    assert "  " not in result
    assert "\t" not in result
```

### 3. Test Independence

```python
# Good - tests don't depend on each other
def test_fix_case_1():
    assert rule.fix("input1", RuleOptions()) == "output1"

def test_fix_case_2():
    assert rule.fix("input2", RuleOptions()) == "output2"

# Avoid - tests share state
class TestSequence:
    shared_content = None

    def test_step_1(self):
        self.shared_content = rule.fix("input", RuleOptions())

    def test_step_2(self):
        assert "output" in self.shared_content
```

### 4. Clear Setup

```python
# Good - Arrange, Act, Assert
def test_trailing_spaces():
    # Arrange
    rule = TrailingSpacesRule()
    input_text = "text  "

    # Act
    result = rule.fix(input_text, RuleOptions())

    # Assert
    assert result == "text"
```

### 5. Test Error Cases

```python
def test_with_empty_content():
    """Test with empty content."""
    result = rule.fix("", RuleOptions())
    assert result == "\n"  # Should handle gracefully

def test_with_none_options():
    """Test with missing options."""
    # Should use defaults
    result = rule.fix("text", RuleOptions())
    assert result == "text"
```

## Continuous Integration

### GitHub Actions Example

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install -e ".[dev]"
      - run: pytest --cov=markdown_formatter --cov-report=xml
      - uses: codecov/codecov-action@v3
```

## See Also

- [Adding Rules](./adding-rules.md) - Creating new rules
- [Code Style](./code-style.md) - Style conventions
- [Development Setup](./getting-started.md) - Getting started with development
