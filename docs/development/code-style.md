# Code Style Guide

This document outlines the coding conventions used in markdown-formatter.

## Overview

We follow **PEP 8** with some exceptions and additional guidelines.

## Line Length

**Maximum: 100 characters**

```python
# Good
def format_content(content: str, options: RuleOptions) -> FormatResult:
    """Format content with given options."""
    pass

# Avoid
def format_content_with_very_long_name(content: str, options: RuleOptions) -> FormatResult:
    pass
```

Exception: Long URLs or import paths can exceed 100.

## Imports

### Import Order

1. Standard library
2. Third-party imports
3. Local imports

```python
# Standard library
import re
from typing import List, Optional

# Third-party
import pytest

# Local
from markdown_formatter.rules.base import BaseRule
from markdown_formatter.core.models import RuleCategory
```

### Import Grouping

Use one import per line:

```python
# Good
from markdown_formatter.rules.base import BaseRule
from markdown_formatter.core.models import RuleCategory

# Avoid
from markdown_formatter.rules.base import BaseRule
from markdown_formatter.core.models import RuleCategory, RuleOptions, LintResult
```

## Naming Conventions

### Classes

**PascalCase**

```python
class FormatEngine:
    pass

class TrailingSpacesRule(BaseRule):
    pass
```

### Functions and Methods

**snake_case**

```python
def format_content(content: str) -> str:
    pass

def get_rules_by_category(category: RuleCategory) -> List[BaseRule]:
    pass
```

### Variables

**snake_case**

```python
rule_id = "trailing-spaces"
max_depth = 4
changed_lines = set()
```

Exception: Loop variables can be short:

```python
for i, line in enumerate(lines):
    pass

for rule in rules:
    pass
```

### Constants

**UPPER_SNAKE_CASE**

```python
MAX_HEADING_DEPTH = 4
DEFAULT_LIST_MARKER = "-"

# In classes
class MyClass:
    DEFAULT_VALUE = "default"
```

### Private Members

**Leading underscore**

```python
class FormatEngine:
    def _internal_method(self):
        """Internal method."""
        pass

    def _get_spell_checker(self):
        """Private getter."""
        pass
```

## Type Hints

### Always Use Type Hints

```python
# Good
def format(content: str, options: RuleOptions) -> FormatResult:
    pass

def get_rules(self) -> List[BaseRule]:
    pass

def lint(
    self,
    content: str,
    options: RuleOptions,
    changed_lines: Optional[List[int]] = None,
) -> List[LintResult]:
    pass
```

### Import from typing

```python
from typing import List, Optional, Dict, Set, Tuple, Callable
```

### Use TYPE_CHECKING for Imports

```python
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..core.models import RuleOptions, LintResult
```

## Docstrings

### Google Style

```python
class FormatEngine:
    """Main formatter engine.

    The FormatEngine manages rule registration and execution.

    Attributes:
        _rules: Dictionary of registered rules
        _default_options: Default formatting options

    Example:
        >>> engine = FormatEngine()
        >>> engine.register(TrailingSpacesRule())
        >>> result = engine.format(content)
    """

    def format(self, content: str, **options) -> FormatResult:
        """Format Markdown content.

        Args:
            content: Markdown content to format
            **options: Formatting options

        Returns:
            FormatResult object with formatted content

        Raises:
            ValueError: If unknown rule ID in enabled_rules

        Example:
            >>> result = engine.format(
            ...     content,
            ...     enabled_rules=["trailing-spaces"],
            ...     max_consecutive_blank_lines=2
            ... )
        """
        pass
```

### Function Docstrings

```python
def _extract_headings(content: str) -> List[HeadingNode]:
    """Extract heading tree from Markdown content.

    Args:
        content: Markdown content

    Returns:
        List of root heading nodes

    Example:
        >>> headings = _extract_headings("# Title\\n## Subtitle")
        >>> len(headings)
        1
    """
    pass
```

### Minimal Docstrings for Private Methods

```python
def _fix_line(self, line: str) -> str:
    """Fix a single line."""
    pass
```

## Spacing

### Blank Lines

- **Two blank lines** before top-level classes/functions
- **One blank line** before methods in classes
- **One blank line** between logical sections

```python
# Top-level
def function_one():
    pass


def function_two():
    pass


class MyClass:

    def method_one(self):
        pass

    def method_two(self):
        pass
```

### Spaces Around Operators

```python
# Good
x = a + b
if condition and other_condition:

# Avoid
x=a+b
if condition and other_condition:
```

### Spaces After Commas

```python
# Good
items = [1, 2, 3]
func(a, b, c)

# Avoid
items = [1,2,3]
func(a,b,c)
```

### No Spaces Inside Brackets/Parens

```python
# Good
items = [1, 2, 3]
func(a, b, c)

# Avoid
items = [ 1, 2, 3 ]
func( a, b, c )
```

## String Formatting

### Use f-strings

```python
# Good
name = "World"
message = f"Hello, {name}!"

# Acceptable (for logging)
logger.info("Processing %s", item)

# Avoid
message = "Hello, " + name + "!"
message = "Hello, {}".format(name)
```

### Multiline Strings

```python
# For long strings
def format_error(code: int, message: str) -> str:
    return (
        f"Error {code}: {message}\n"
        f"Please check the documentation."
    )
```

## Control Flow

### Prefer Early Returns

```python
# Good
def process(content: str) -> str:
    if not content:
        return ""
    if is_protected(content):
        return content
    return do_work(content)

# Avoid
def process(content: str) -> str:
    if content and not is_protected(content):
        return do_work(content)
    else:
        return ""
```

### Avoid Nested Conditions

```python
# Good
def process(item):
    if not item:
        return
    if not item.valid:
        return
    do_work(item)

# Avoid
def process(item):
    if item:
        if item.valid:
            do_work(item)
```

## Classes

### Inheritance

```python
from markdown_formatter.rules.base import BaseRule

class MyRule(BaseRule):
    """Custom rule."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="my-rule",
            name="My Rule",
            description="Description",
            category=RuleCategory.WHITESPACE,
            enabled=True,
        )
```

### Property vs Method

```python
# Use @property for simple attribute access
class FormatResult:
    @property
    def has_changes(self) -> bool:
        """Whether content was modified."""
        return len(self.changed_lines) > 0

# Use method for computation
class Engine:
    def get_rules_by_category(self, category: RuleCategory):
        """Get filtered rules."""
        return [r for r in self._rules.values() if r.category == category]
```

## Error Handling

### Specific Exceptions

```python
# Good
try:
    rule = self.get_rule(rule_id)
except ValueError as e:
    logger.error(f"Rule {rule_id} not found: {e}")
    raise

# Avoid
try:
    rule = self.get_rule(rule_id)
except Exception:
    pass
```

### Raise Specific Errors

```python
# Good
if rule_id in self._rules:
    raise ValueError(f"Rule {rule_id} already registered")

# Avoid
if rule_id in self._rules:
    raise Exception("Rule already registered")
```

## Regular Expressions

### Compile Patterns in __init__

```python
class MyRule(BaseRule):
    def __init__(self):
        super().__init__(...)
        # Pre-compile for performance
        self._heading_pattern = re.compile(r"^(#+)\s+(.+)$")
        self._code_pattern = re.compile(r"^```(\w+)")

    def fix(self, content: str, options: RuleOptions) -> str:
        match = self._heading_pattern.match(line)
```

### Use Raw Strings

```python
# Good
pattern = re.compile(r"^#+\s+.+$")

# Avoid
pattern = re.compile("^#+\\s+.+$")
```

## Logging

### Use logger, not print()

```python
import logging

logger = logging.getLogger(__name__)

class MyRule(BaseRule):
    def fix(self, content: str, options: RuleOptions) -> str:
        logger.debug(f"Processing {len(content)} characters")
        # ... work ...
        logger.info(f"Fixed {len(changed_lines)} lines")
        return content
```

### Log Levels

- `DEBUG`: Detailed diagnostic information
- `INFO`: General informational messages
- `WARNING`: Unexpected but recoverable situations
- `ERROR`: Errors that prevent operation

```python
logger.debug(f"Processing rule: {self.id}")
logger.info(f"Successfully formatted content")
logger.warning(f"Custom dictionary not found, using defaults")
logger.error(f"Failed to process content: {e}")
```

## Comments

### When to Comment

```python
# Good: Explains WHY
# We need to extract code blocks first to avoid modifying them
processed = protector.extract(content)

# Good: Explains COMPLEX logic
# Check if line is a heading but not inside a code block
if not in_fence and re.match(r"^#+\s", line):

# Avoid: Restates the obvious
# Increment the counter
i += 1
```

### Comment Style

```python
# Single-line comment

# Multi-line
# comment block
# explaining
# something

# For longer explanations, use docstrings or block comments
"""
This section handles code block detection.
We need to track both the opening and closing fences
to properly identify code block boundaries.
"""
```

## File Organization

### Rule File Template

```python
"""Heading formatting rules."""

import re
from typing import TYPE_CHECKING, List, Optional

from ..core.models import RuleCategory, LintSeverity
from .base import BaseRule

if TYPE_CHECKING:
    from ..core.models import RuleOptions, LintResult


class HeadingSpaceRule(BaseRule):
    """Rule description."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="heading-space",
            name="Heading Space",
            description="Ensure space after # in headings",
            category=RuleCategory.HEADING,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Fix content."""
        pass

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List["LintResult"]:
        """Check content."""
        pass


# Export list
heading_rules = [
    HeadingSpaceRule(),
]
```

## Formatting Tools

### Auto-formatters

```bash
# Format with Black
black markdown_formatter/

# Sort imports with isort
isort markdown_formatter/

# Format with both
black markdown_formatter/ && isort markdown_formatter/
```

### Linters

```bash
# Check style with flake8
flake8 markdown_formatter/

# Type check with mypy
mypy markdown_formatter/

# Check imports
isort --check-only markdown_formatter/
```

## Pre-commit Hooks

### .pre-commit-config.yaml

```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.3.0
    hooks:
      - id: black

  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort

  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8
```

## Review Checklist

Before submitting code, verify:

- [ ] Lines are ≤ 100 characters
- [ ] Type hints on all functions/methods
- [ ] Docstrings on public classes/functions
- [ ] f-strings for formatting
- [ ] Early returns preferred
- [ ] Specific exceptions raised
- [ ] Logger, not print()
- [ ] Raw strings for regex
- [ ] Proper import ordering
- [ ] Private methods prefixed with `_`

## See Also

- [PEP 8](https://peps.python.org/pep-0008/) - Python style guide
- [Adding Rules](./adding-rules.md) - Creating new rules
- [Testing](./testing.md) - Testing guidelines
