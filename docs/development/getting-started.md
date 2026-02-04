# Getting Started with Development

## Overview

This guide helps you set up the development environment and start contributing to markdown-formatter.

## Prerequisites

- Python 3.11 or higher
- Git
- `uv` (recommended) or pip

## Setting Up Development Environment

### 1. Clone Repository

```bash
git clone https://github.com/your-org/markdown-formatter.git
cd markdown-formatter
```

### 2. Install in Development Mode

```bash
# Using uv (recommended)
uv pip install -e .

# Or using pip
pip install -e ".[dev]"
```

### 3. Verify Installation

```bash
# Test import
python -c "from markdown_formatter import FormatEngine; print('OK')"

# Test CLI
markdown-formatter list-rules
markdown-formatter list-presets
```

## Project Structure

```
markdown_formatter/
├── markdown_formatter/
│   ├── __init__.py
│   ├── cli.py              # CLI commands
│   ├── core/
│   │   ├── engine.py        # FormatEngine
│   │   ├── models.py        # Data models
│   │   └── registry.py      # Rule registry
│   ├── rules/               # All rule modules
│   ├── presets/             # Preset definitions
│   ├── exporters/           # Export functions
│   └── utils/               # Utilities
├── tests/                   # Test suite
├── examples/                # Example files
└── docs/                    # Documentation
```

## Development Workflow

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_engine.py

# Run with coverage
pytest --cov=markdown_formatter --cov-report=html

# Run with verbose output
pytest -v
```

### Code Style

We follow PEP 8 with some exceptions:

```python
# Maximum line length: 100 (PEP 8 says 79, but we use 100)
# Imports: Grouped by stdlib, third-party, local
# Docstrings: Google style for functions and classes
```

```bash
# Check code style
flake8 markdown_formatter/

# Auto-fix style
autopep8 markdown_formatter/

# Type checking
mypy markdown_formatter/
```

### Pre-commit Hooks

```bash
# Install pre-commit
pip install pre-commit

# Set up hooks
pre-commit install
```

## Creating a New Rule

### 1. Choose Category

```python
from markdown_formatter.core.models import RuleCategory

category = RuleCategory.WHITESPACE
```

Categories:
- `WHITESPACE` - Spaces, newlines
- `HEADING` - Titles, structure
- `LIST` - Bullets, numbers
- `BLOCKQUOTE` - Quotes
- `CODE` - Code blocks
- `WRITING` - Quality, readability
- `ACADEMIC` - Papers, citations

### 2. Create Rule File

```python
# markdown_formatter/rules/mycategory/myrule.py

from markdown_formatter.rules.base import BaseRule, RuleCategory
from markdown_formatter.core.models import RuleOptions, LintResult, LintSeverity

class MyRule(BaseRule):
    id = "my-rule"
    name = "My Rule"
    description = "What this rule does"
    category = RuleCategory.WHITESPACE
    enabled = True

    def fix(self, content: str, options: RuleOptions) -> str:
        """Fix content."""
        # Implementation
        return content

    def lint(self, content: str, options: RuleOptions,
             changed_lines: set[int]) -> list[LintResult]:
        """Check content."""
        return []  # No issues
```

### 3. Register Rule

```python
# Add to category's __init__.py
# markdown_formatter/rules/mycategory/__init__.py

from .myrule import MyRule

# Export
__all__ = ["MyRule"]

# Add to rules/__init__.py
from . import mycategory
from .mycategory import MyRule
```

### 4. Add Tests

```python
# tests/test_rules/test_myrule.py

import pytest
from markdown_formatter.rules.mycategory import MyRule

def test_fix():
    rule = MyRule()

    input_text = "test"
    expected = "fixed"

    result = rule.fix(input_text, RuleOptions())
    assert result == expected
```

### 5. Update Documentation

Add example:
```markdown
# examples/mycategory/myrule.md

---
rule: my-rule
category: whitespace
type: fix
difficulty: basic
---
```

## Running the Formatter in Development

### CLI Development Mode

```bash
# Run with verbose output
markdown-formatter format example.md --verbose

# Enable debug logging
LOGLEVEL=DEBUG markdown-formatter format example.md
```

### Python Development Mode

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

import logging
logging.basicConfig(level=logging.DEBUG)

engine = FormatEngine()
register_all_rules(engine)

content = open("example.md").read()
result = engine.format(content)

# Debug
print(f"Applied: {result.applied_rules}")
print(f"Changed lines: {result.changed_lines}")
```

## Debugging Rules

### Using Print Statements

```python
def fix(self, content: str, options: RuleOptions) -> str:
    print(f"DEBUG: Processing {len(content)} chars")

    lines = content.split('\n')
    for i, line in enumerate(lines):
        print(f"DEBUG: Line {i}: {repr(line)}")

    return '\n'.join(lines)
```

### Using Debugger

```python
import pdb

def fix(self, content: str, options: RuleOptions) -> str:
    pdb.set_trace()  # Drop into debugger
    # Your code
    return content
```

## Testing Strategy

### Unit Tests

```python
def test_rule_fix():
    """Test rule's fix() method."""
    rule = MyRule()
    assert rule.fix("bad") == "good"

def test_rule_lint():
    """Test rule's lint() method."""
    rule = MyRule()
    issues = rule.lint("content", RuleOptions(), set())
    assert len(issues) == expected_count
```

### Integration Tests

```python
def test_format_with_preset():
    """Test formatting with preset."""
    engine = FormatEngine()
    register_all_rules(engine)
    result = engine.format(content, **get_preset("standard"))
    assert result.has_changes == expected
```

### Property-Based Tests

```python
@pytest.mark.parametrize("input,output,changed", [
    ("test ", "test", True),
    ("test", "test", False),
])
def test_trailing_spaces(input, output, changed):
    """Test trailing spaces removal."""
    rule = TrailingSpacesRule()
    result = rule.fix(input, RuleOptions())
    assert result == output
    assert (result != input) == changed
```

## Common Tasks

### Running All Tests on a Rule

```bash
# Find test files
find tests -name "*test_trailing_spaces*"

# Run specific test
pytest tests/test_rules/test_trailing_spaces.py -v
```

### Testing with Real Files

```bash
# Create test file
cat > test_input.md << 'EOF'
#Title
Content
EOF

# Format it
python -m markdown_formatter format test_input.md --preset standard

# Check output
cat test_input.md
```

### Profiling Performance

```python
import cProfile
import pstats

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

with open("large_file.md", "r") as f:
    content = f.read()

# Profile
cProfile.run('engine.format(content, **get_preset("standard"))', 'profile.stats')

# Print top 20 functions
p = pstats.Stats('profile.stats')
p.sort_stats('cumulative')
p.print_stats(20)
```

## Contributing Guidelines

### Code Review Checklist

- [ ] Code follows style guide
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] All tests pass
- [ ] No new warnings

### Commit Message Format

```
feat: Add new rule for custom formatting

- Add CustomFormatRule class
- Support custom delimiters
- Include tests and examples

Closes #123
```

### Pull Request Process

1. Fork repository
2. Create feature branch
3. Make changes
4. Add tests
5. Update docs
6. Submit PR

## Getting Help

### Documentation

- [Architecture Overview](../architecture/overview.md)
- [Rule System](../architecture/rule-system.md)
- [API Reference](../api/core.md)

### Examples

- [Basic Examples](../examples/basic/)
- [Academic Examples](../examples/academic/)
- [Real-World Scenarios](../examples/real-world/)

### Community

- GitHub Issues: [Report bugs](https://github.com/your-org/markdown-formatter/issues)
- GitHub Discussions: [Ask questions](https://github.com/your-org/markdown-formatter/discussions)

## Next Steps

- [Adding Rules](adding-rules.md) - Create custom rules
- [Testing](testing.md) - Testing guidelines
- [Code Style](code-style.md) - Style conventions
- [Contributing](contributing.md) - Contribution guide
