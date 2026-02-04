# Contributing Guide

Thank you for your interest in contributing to markdown-formatter!

## Overview

markdown-formatter is a Python library for formatting and linting Markdown documents. We welcome contributions in the form of bug reports, feature requests, documentation improvements, and code changes.

## Table of Contents

- [Getting Started](#getting-started)
- [How to Contribute](#how-to-contribute)
- [Development Workflow](#development-workflow)
- [Pull Request Process](#pull-request-process)
- [Coding Standards](#coding-standards)
- [Testing Guidelines](#testing-guidelines)

## Getting Started

### Prerequisites

- Python 3.11 or higher
- Git
- `uv` (recommended) or pip

### Setup Development Environment

```bash
# Clone repository
git clone https://github.com/your-org/markdown-formatter.git
cd markdown-formatter

# Install in development mode
uv pip install -e ".[dev]"

# Or using pip
pip install -e ".[dev]"

# Verify installation
python -c "from markdown_formatter import FormatEngine; print('OK')"
markdown-formatter list-rules
```

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=markdown_formatter --cov-report=html

# Run specific test file
pytest tests/test_rules/test_whitespace.py
```

## How to Contribute

### Report Bugs

Bug reports help us make the project better. Please include:

1. **Clear title** describing the bug
2. **Minimal reproduction** with sample input/output
3. **Expected behavior** vs actual behavior
4. **Environment info**: Python version, OS, package version
5. **Steps to reproduce**

**Example Bug Report:**

```markdown
## Heading space rule not working with Chinese text

**Input:**
```markdown
#中文标题
```

**Expected:**
```markdown
# 中文标题
```

**Actual:** No change

**Environment:**
- Python 3.11.0
- markdown-formatter 0.1.0
- macOS 13.0
```

### Suggest Features

We welcome feature requests! Please:

1. **Search existing issues** first
2. **Describe the use case** clearly
3. **Propose API/behavior** if possible
4. **Consider if it fits** the project scope

**Example Feature Request:**

```markdown
## Add support for custom list marker styles

**Use case:** I want to use `+` as list marker instead of `-` or `*`.

**Proposed API:**
```python
engine.format(content, list_marker="+")
```

**Alternative:** Allow custom regex pattern for list markers.
```

### Improve Documentation

Documentation contributions are valuable:

- Fix typos or unclear explanations
- Add more examples
- Translate documentation
- Update outdated information

See [Documentation Guidelines](#documentation-guidelines) below.

### Submit Code Changes

See [Development Workflow](#development-workflow) and [Pull Request Process](#pull-request-process).

## Development Workflow

### 1. Fork and Branch

```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/YOUR-USERNAME/markdown-formatter.git
cd markdown-formatter

# Add upstream remote
git remote add upstream https://github.com/original-org/markdown-formatter.git

# Create feature branch
git checkout -b feature/my-feature
# or
git checkout -b fix/issue-123
```

### 2. Make Changes

```bash
# Create your feature/fix
# Follow coding standards (see below)
# Write tests (see testing guidelines)
# Update documentation

# Run tests
pytest

# Run linter
flake8 markdown_formatter/
```

### 3. Commit Changes

```bash
git add .
git commit -m "feat: Add new rule for custom formatting"
```

**Commit Message Format:**

```
<type>: <subject>

<body>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `test`: Test changes
- `refactor`: Code refactoring
- `style`: Code style changes (formatting, etc.)
- `chore`: Maintenance tasks

**Examples:**

```
feat: Add sentence case heading rule

- Implement SentenceCaseHeadingsRule
- Add tests for edge cases
- Update documentation

Closes #123
```

```
fix: Correct code fence detection with nested fences

The previous implementation didn't handle nested code fences
correctly. This fixes the regex pattern to properly match
only outer-level fences.

Fixes #456
```

### 4. Sync with Upstream

```bash
# Fetch upstream changes
git fetch upstream

# Rebase your branch on latest main
git rebase upstream/main

# Resolve any conflicts if needed
# Push to your fork
git push origin feature/my-feature
```

## Pull Request Process

### 1. Create Pull Request

- **Clear title** summarizing changes
- **Link to issues** (e.g., "Fixes #123")
- **Description** of what you did and why
- **Screenshots** if UI changes

**PR Template:**

```markdown
## Description

Brief description of changes.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing

- [ ] Tests added/updated
- [ ] All tests pass
- [ ] Manual testing completed

## Checklist

- [ ] Code follows style guide
- [ ] Self-review completed
- [ ] Comments added to complex code
- [ ] Documentation updated
- [ ] No new warnings generated
- [ ] Commit messages follow format

## Related Issues

Fixes #123
Related to #456
```

### 2. Review Process

- **Automated checks** must pass (tests, linting)
- **Code review** by maintainers
- **Address feedback** promptly
- **Keep up to date** with main branch

### 3. Merge

Once approved:
- Maintainer will squash and merge
- Your contribution will be credited
- Thank you for your contribution!

## Coding Standards

### Code Style

Follow the [Code Style Guide](./code-style.md):

- Maximum 100 character lines
- Type hints on all functions
- Google-style docstrings
- f-strings for formatting
- Proper import ordering

### Example Contribution

```python
"""New rule for custom formatting."""

import re
from typing import TYPE_CHECKING, List, Optional

from ..core.models import RuleCategory, LintResult, LintSeverity, RuleOptions
from .base import BaseRule

if TYPE_CHECKING:
    pass


class MyCustomRule(BaseRule):
    """Custom formatting rule."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="my-custom-rule",
            name="My Custom Rule",
            description="What this rule does",
            category=RuleCategory.WRITING,
            enabled=True,
        )

    def fix(self, content: str, options: RuleOptions) -> str:
        """Fix content according to this rule."""
        # Implementation
        return content

    def lint(
        self,
        content: str,
        options: RuleOptions,
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check content for issues."""
        return []


# Export
custom_rules = [MyCustomRule()]
```

## Testing Guidelines

### Write Tests

All code changes should include tests:

```python
def test_my_custom_rule_fix():
    """Test basic fix functionality."""
    rule = MyCustomRule()

    input_text = "input"
    expected = "output"

    result = rule.fix(input_text, RuleOptions())
    assert result == expected

def test_my_custom_rule_lint():
    """Test lint functionality."""
    rule = MyCustomRule()

    content = "test content"
    issues = rule.lint(content, RuleOptions(), set())

    assert len(issues) == expected_count
```

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=markdown_formatter

# Run specific tests
pytest tests/test_rules/test_my_rule.py
```

See [Testing Guidelines](./testing.md) for more details.

## Documentation Guidelines

### Update Examples

If adding a rule or feature:

1. **Add example** in `examples/`
2. **Update overview** in `docs/rules/overview.md`
3. **Update README** if user-facing

### Example Documentation

```markdown
---
rule: my-custom-rule
category: writing
type: fix
difficulty: intermediate
description: Brief description
tags: [writing, formatting]
---

# My Custom Rule

## Rule Description

[Detailed explanation]

## Input Example
```markdown
[before]
```

## Output Example
```markdown
[after]
```

## Usage

### CLI
```bash
markdown-formatter format file.md --enable-rule my-custom-rule
```

### Python API
```python
from markdown_formatter import FormatEngine
from markdown_formatter.rules.custom import MyCustomRule

engine = FormatEngine()
engine.register(MyCustomRule())
result = engine.format(content)
```
```

## Types of Contributions

### Bug Fixes

- Include test that fails before fix
- Ensure all existing tests pass
- Document the bug and fix

### New Features

- Discuss in issue first
- Follow feature proposal guidelines
- Include tests and documentation
- Consider backward compatibility

### Performance Improvements

- Benchmark before/after
- Include performance tests
- Document trade-offs

### Documentation

- Fix typos, unclear explanations
- Add examples
- Improve structure
- Translate to other languages

### Code Refactoring

- Maintain behavior
- Update tests if needed
- Don't mix with feature changes

## Community Guidelines

### Be Respectful

- Use inclusive language
- Welcome newcomers
- Assume good intentions
- Give constructive feedback

### Communication

- Use GitHub issues for discussions
- Join discussions (if available)
- Be patient with response times

### Recognition

Contributors will be:
- Listed in CONTRIBUTORS file
- Credited in changelog
- Thanked in release notes

## Getting Help

### Documentation

- [Getting Started](./getting-started.md)
- [Adding Rules](./adding-rules.md)
- [Testing](./testing.md)
- [Code Style](./code-style.md)

### Issues

- Search existing issues first
- Create new issue with details
- Tag maintainers for urgent issues

### Discussions

- Use GitHub Discussions for questions
- Share your use cases
- Propose ideas

## Release Process

Maintainers follow this process:

1. Update version in `__init__.py`
2. Update CHANGELOG.md
3. Create git tag
4. Build and publish to PyPI
5. Create GitHub release

## License

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).

## Thank You!

All contributions are valued. Whether you're:

- Reporting bugs
- Suggesting features
- Writing code
- Improving documentation
- Helping others

**Thank you for making markdown-formatter better!**

---

## Resources

- [Codebase](https://github.com/your-org/markdown-formatter)
- [Documentation](https://markdown-formatter.readthedocs.io)
- [Issue Tracker](https://github.com/your-org/markdown-formatter/issues)
- [Discussions](https://github.com/your-org/markdown-formatter/discussions)

## See Also

- [Getting Started](./getting-started.md) - Development setup
- [Adding Rules](./adding-rules.md) - Creating rules
- [Testing](./testing.md) - Testing guidelines
- [Code Style](./code-style.md) - Style conventions
