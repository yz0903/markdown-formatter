# Adding Custom Rules

This guide explains how to create custom formatting rules for markdown-formatter.

## Overview

A rule is a class that inherits from `BaseRule` and implements:
- `fix()` - Auto-fix content
- `lint()` - Check for issues

## Rule Structure

### Basic Template

```python
from markdown_formatter.rules.base import BaseRule, RuleCategory
from markdown_formatter.core.models import RuleOptions, LintResult, LintSeverity
from typing import List, Optional

class MyRule(BaseRule):
    """Brief description of what this rule does."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="my-rule",
            name="My Rule",
            description="What this rule does",
            category=RuleCategory.WHITESPACE,
            enabled=True,
        )

    def fix(self, content: str, options: RuleOptions) -> str:
        """Fix content."""
        # Implementation here
        return content

    def lint(
        self,
        content: str,
        options: RuleOptions,
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check content."""
        return []  # No issues
```

## Rule Categories

```python
from markdown_formatter.core.models import RuleCategory

RuleCategory.WHITESPACE  # Spaces, newlines
RuleCategory.HEADING     # Titles, structure
RuleCategory.LIST        # Bullets, numbers
RuleCategory.BLOCKQUOTE  # Quotes
RuleCategory.CODE        # Code blocks
RuleCategory.WRITING     # Quality, readability
RuleCategory.ACADEMIC    # Papers, citations
```

## Rule Types

### Fix-Only Rule

Modifies content, doesn't generate lint results:

```python
class TrailingSpacesRule(BaseRule):
    def fix(self, content: str, options: RuleOptions) -> str:
        import re
        return re.sub(r"[ \t]+$", "", content, flags=re.MULTILINE)

    def lint(self, content: str, options: RuleOptions, changed_lines=None):
        return []  # No lint results
```

### Check-Only Rule

Checks for issues, doesn't modify content:

```python
class HeadingDepthRule(BaseRule):
    def __init__(self) -> None:
        super().__init__(
            rule_id="heading-depth",
            name="Heading Depth",
            description="Check heading depth",
            category=RuleCategory.WRITING,
            enabled=False,  # Disabled by default (check-only)
        )

    def fix(self, content: str, options: RuleOptions) -> str:
        return content  # No modifications

    def lint(self, content: str, options: RuleOptions, changed_lines=None):
        results = []
        lines = content.split("\n")
        max_depth = options.max_heading_depth

        for i, line in enumerate(lines):
            match = re.match(r"^(#+)\s", line)
            if match:
                depth = len(match.group(1))
                if depth > max_depth:
                    results.append(
                        LintResult(
                            id=f"heading-depth-{i}",
                            rule_id=self.id,
                            severity=LintSeverity.WARNING,
                            message=f"Heading depth {depth} exceeds maximum of {max_depth}",
                            line=i + 1,
                        )
                    )
        return results
```

### Hybrid Rule

Both fixes and checks:

```python
class HeadingSpaceRule(BaseRule):
    def fix(self, content: str, options: RuleOptions) -> str:
        lines = content.split("\n")
        result = []
        for line in lines:
            match = re.match(r"^(#+)([^#\s].*)$", line)
            if match:
                result.append(f"{match.group(1)} {match.group(2)}")
            else:
                result.append(line)
        return "\n".join(result)

    def lint(self, content: str, options: RuleOptions, changed_lines=None):
        # Optional: can also check without fixing
        return []
```

## Common Patterns

### Code Block Protection

When writing rules that should skip code blocks:

```python
from markdown_formatter.utils.code_block import CodeBlockProtector

def fix(self, content: str, options: RuleOptions) -> str:
    protector = CodeBlockProtector()

    # Extract code blocks (replaced with placeholders)
    processed = protector.extract(content)

    # Apply fixes to non-code content
    processed = re.sub(r"[ \t]+$", "", processed)

    # Restore code blocks
    return protector.restore(processed)
```

### Line-by-Line Processing

```python
def fix(self, content: str, options: RuleOptions) -> str:
    lines = content.split("\n")
    result = []

    for line in lines:
        # Process each line
        fixed = self._fix_line(line, options)
        result.append(fixed)

    return "\n".join(result)

def _fix_line(self, line: str, options: RuleOptions) -> str:
    # Your logic here
    return line
```

### Using Options

```python
def fix(self, content: str, options: RuleOptions) -> str:
    # Access options
    max_lines = options.max_consecutive_blank_lines
    marker = options.list_marker
    max_depth = options.max_heading_depth

    # Use in your logic
    # ...
```

### Lint with Changed Lines Filter

```python
def lint(
    self,
    content: str,
    options: RuleOptions,
    changed_lines: Optional[List[int]] = None,
) -> List[LintResult]:
    results = []

    # Find all issues
    for i, line in enumerate(content.split("\n")):
        if self._has_issue(line):
            results.append(
                LintResult(
                    id=f"my-rule-{i}",
                    rule_id=self.id,
                    severity=LintSeverity.WARNING,
                    message="Issue found",
                    line=i + 1,
                )
            )

    # Filter by changed lines if provided
    if changed_lines:
        results = [r for r in results if r.line in changed_lines]

    return results
```

## Complete Example

Let's create a rule that enforces sentence case for headings:

```python
"""
Custom rule: Sentence case headings
"""
import re
from typing import List, Optional
from markdown_formatter.rules.base import BaseRule
from markdown_formatter.core.models import (
    RuleCategory,
    RuleOptions,
    LintResult,
    LintSeverity,
)

class SentenceCaseHeadingsRule(BaseRule):
    """Enforce sentence case for headings (except first word and proper nouns)."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="sentence-case-headings",
            name="Sentence Case Headings",
            description="Convert headings to sentence case",
            category=RuleCategory.HEADING,
            enabled=False,  # Opt-in rule
        )

    def _to_sentence_case(self, text: str) -> str:
        """Convert text to sentence case."""
        # Words to always capitalize
        always_capitalize = {
            "markdown", "github", "python", "javascript",
            "api", "json", "xml", "html",
        }

        # Words to lowercase (except at start)
        lowercase_words = {
            "a", "an", "the", "and", "or", "but",
            "in", "on", "at", "to", "for", "of", "with",
        }

        words = text.split()
        if not words:
            return text

        # First word always capitalized
        result = [words[0].capitalize()]

        # Process remaining words
        for word in words[1:]:
            if word.lower() in always_capitalize:
                result.append(word)
            elif word.lower() in lowercase_words:
                result.append(word.lower())
            else:
                result.append(word.capitalize())

        return " ".join(result)

    def fix(self, content: str, options: RuleOptions) -> str:
        """Convert headings to sentence case."""
        lines = content.split("\n")
        result = []

        for line in lines:
            match = re.match(r"^(#+\s+)(.+)$", line)
            if match:
                prefix, text = match.groups()
                fixed_text = self._to_sentence_case(text)
                result.append(f"{prefix}{fixed_text}")
            else:
                result.append(line)

        return "\n".join(result)

    def lint(
        self,
        content: str,
        options: RuleOptions,
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check for headings not in sentence case."""
        results = []

        for i, line in enumerate(content.split("\n")):
            match = re.match(r"^(#+\s+)(.+)$", line)
            if match:
                prefix, text = match.groups()
                expected = self._to_sentence_case(text)

                if text != expected:
                    results.append(
                        LintResult(
                            id=f"sentence-case-{i}",
                            rule_id=self.id,
                            severity=LintSeverity.INFO,
                            message=f"Heading should be: '{expected}'",
                            line=i + 1,
                        )
                    )

        if changed_lines:
            results = [r for r in results if r.line in changed_lines]

        return results

# Export
sentence_case_rules = [SentenceCaseHeadingsRule()]
```

## Registering Rules

### In Your Code

```python
from markdown_formatter import FormatEngine
from my_rules import SentenceCaseHeadingsRule

engine = FormatEngine()
engine.register(SentenceCaseHeadingsRule())

result = engine.format(content)
```

### Creating a Rule Module

```python
# markdown_formatter/rules/custom.py

from .base import BaseRule
from ..core.models import RuleCategory

class CustomRule(BaseRule):
    def __init__(self) -> None:
        super().__init__(
            rule_id="custom-rule",
            name="Custom Rule",
            description="Description",
            category=RuleCategory.WHITESPACE,
            enabled=True,
        )

    def fix(self, content: str, options) -> str:
        return content

# Export list
custom_rules = [CustomRule()]
```

### Registering in Package

```python
# markdown_formatter/rules/__init__.py

from . import custom

__all__ = [..., "custom"]
```

## Testing Rules

### Unit Test Template

```python
import pytest
from markdown_formatter.rules.custom import CustomRule
from markdown_formatter.core.models import RuleOptions

def test_custom_rule_fix():
    """Test rule's fix() method."""
    rule = CustomRule()

    input_text = "# TestHeading"
    expected = "# Test Heading"

    result = rule.fix(input_text, RuleOptions())
    assert result == expected

def test_custom_rule_lint():
    """Test rule's lint() method."""
    rule = CustomRule()

    content = "# Test"
    issues = rule.lint(content, RuleOptions(), set())

    assert len(issues) == expected_count
```

### Property-Based Tests

```python
@pytest.mark.parametrize("input,output", [
    ("# Test", "# Test"),
    ("#Test", "# Test"),
    ("##Test", "## Test"),
])
def test_heading_space_variations(input, output):
    """Test various heading formats."""
    rule = HeadingSpaceRule()
    result = rule.fix(input, RuleOptions())
    assert result == output
```

## Best Practices

### 1. Rule ID Convention

Use lowercase with hyphens:
```python
rule_id="trailing-spaces"  # Good
rule_id="trailingSpaces"   # Avoid
```

### 2. Enable by Default

- **Fix rules:** Usually enabled (`enabled=True`)
- **Check rules:** Usually disabled (`enabled=False`) - opt-in

### 3. Code Block Protection

Always protect code blocks for whitespace/formatting rules:

```python
from markdown_formatter.utils.code_block import CodeBlockProtector

def fix(self, content: str, options: RuleOptions) -> str:
    protector = CodeBlockProtector()
    processed = protector.extract(content)
    # ... fixes ...
    return protector.restore(processed)
```

### 4. Efficient Linting

Filter by `changed_lines` when possible:

```python
def lint(self, content, options, changed_lines=None):
    results = []
    for i, line in enumerate(content.split("\n")):
        if changed_lines and (i + 1) not in changed_lines:
            continue
        # ... check ...
    return results
```

### 5. Clear Messages

Provide helpful lint messages:

```python
LintResult(
    id=f"rule-{i}",
    rule_id=self.id,
    severity=LintSeverity.WARNING,
    message=f"Heading depth {depth} exceeds maximum of {max_depth}",
    line=i + 1,
)
```

### 6. Idempotent Operations

Fixes should be idempotent (running multiple times produces same result):

```python
def fix(self, content: str, options: RuleOptions) -> str:
    # Good: Can run multiple times safely
    return content.rstrip() + "\n"

# Bad: Adds newline every time
# return content + "\n"
```

## Advanced Patterns

### Multi-Line Fixes

```python
def fix(self, content: str, options: RuleOptions) -> str:
    # Fix involving multiple lines
    lines = content.split("\n")
    i = 0
    while i < len(lines):
        # Look ahead/behind
        if i > 0 and self._should_merge(lines[i-1], lines[i]):
            lines[i-1] = lines[i-1] + " " + lines[i]
            lines.pop(i)
        else:
            i += 1
    return "\n".join(lines)
```

### Context-Aware Fixes

```python
def fix(self, content: str, options: RuleOptions) -> str:
    lines = content.split("\n")
    result = []
    in_list = False

    for line in lines:
        # Track context
        if re.match(r"^[\s]*[-*+]\s", line):
            in_list = True
        elif line.strip() == "":
            in_list = False

        # Apply fix based on context
        if in_list:
            result.append(self._fix_list_line(line))
        else:
            result.append(line)

    return "\n".join(result)
```

### Preset Integration

Make your rule work with presets:

```python
# In preset definitions
def _create_preset(enabled_rules, **options):
    return {
        "enabled_rules": enabled_rules + ["my-custom-rule"],
        **options
    }

CUSTOM_PRESET = _create_preset(
    enabled_rules=["trailing-spaces", "eof-newline"],
    my_custom_option=True,
)
```

## Debugging Rules

### Print Debugging

```python
def fix(self, content: str, options: RuleOptions) -> str:
    lines = content.split("\n")
    for i, line in enumerate(lines):
        print(f"DEBUG: Line {i}: {repr(line)}")
        # ... process ...
    return "\n".join(lines)
```

### Using pytest with Breakpoints

```python
def test_rule_with_debug():
    rule = MyRule()
    import pdb; pdb.set_trace()
    result = rule.fix(content, RuleOptions())
    assert result == expected
```

### Logging

```python
import logging

logger = logging.getLogger(__name__)

def fix(self, content: str, options: RuleOptions) -> str:
    logger.debug(f"Processing {len(content)} characters")
    # ... ...
    return content
```

## See Also

- [Testing](./testing.md) - Testing guidelines
- [Code Style](./code-style.md) - Style conventions
- [Architecture](../architecture/rule-system.md) - Rule system design
- [Examples](../../examples/advanced/01_custom_rules.md) - Custom rule examples
