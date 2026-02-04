---
scenario: custom-rules
difficulty: advanced
tags: [advanced, custom, rules]
---

# Advanced Usage: Custom Rules

## Overview

Learn how to create custom formatting rules for markdown-formatter.

## Base Rule Interface

All rules inherit from `BaseRule`:

```python
from markdown_formatter.rules.base import BaseRule, RuleCategory
from markdown_formatter.core.models import RuleOptions, LintResult, LintSeverity

class MyCustomRule(BaseRule):
    # Rule metadata
    id = "my-custom-rule"
    name = "My Custom Rule"
    description = "Does something custom"
    category = RuleCategory.WHITESPACE
    enabled = True  # Default enabled state

    def fix(self, content: str, options: RuleOptions) -> str:
        """
        Auto-fix issues in content.

        Args:
            content: The markdown content
            options: Rule options

        Returns:
            Fixed content
        """
        # Implementation here
        return content

    def lint(self, content: str, options: RuleOptions,
             changed_lines: set[int]) -> list[LintResult]:
        """
        Check content for issues.

        Args:
            content: The markdown content
            options: Rule options
            changed_lines: Lines that were modified

        Returns:
            List of LintResult objects
        """
        # Implementation here
        return []
```

## Example: Emphasize Important Notes

```python
from markdown_formatter.rules.base import BaseRule, RuleCategory
from markdown_formatter.core.models import RuleOptions
import re

class EmphasizeImportantRule(BaseRule):
    id = "emphasize-important"
    name = "Emphasize Important Notes"
    description = "Add bold formatting to lines starting with IMPORTANT:"
    category = RuleCategory.WRITING
    enabled = False  # Opt-in rule

    def fix(self, content: str, options: RuleOptions) -> str:
        lines = content.split('\n')
        result = []

        for line in lines:
            if line.strip().startswith('IMPORTANT:'):
                # Add bold formatting
                line = line.replace('IMPORTANT:', '**IMPORTANT:**')
            result.append(line)

        return '\n'.join(result)

    def lint(self, content: str, options: RuleOptions,
             changed_lines: set[int]) -> list[LintResult]:
        results = []
        lines = content.split('\n')

        for i, line in enumerate(lines, start=1):
            if line.strip().startswith('IMPORTANT:'):
                if not '**IMPORTANT:**' in line:
                    results.append(LintResult(
                        id=self.id,
                        rule_id=self.id,
                        message="IMPORTANT: note should be emphasized",
                        line=i,
                        lines=[i],
                        severity=LintSeverity.INFO,
                        fixable=True
                    ))

        return results
```

## Using Custom Rules

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()

# Register custom rule
engine.register(EmphasizeImportantRule())

# Use it
content = """
IMPORTANT: This is critical information.

Regular text here.
"""

result = engine.format(content)

print(result.formatted)
```

## Example: Word Count Rule (Check-only)

```python
from markdown_formatter.rules.base import BaseRule, RuleCategory
from markdown_formatter.core.models import LintResult, LintSeverity

class WordCountRule(BaseRule):
    id = "word-count"
    name = "Word Count"
    description = "Check if document has minimum word count"
    category = RuleCategory.WRITING
    enabled = False

    def __init__(self, min_words: int = 100):
        super().__init__()
        self.min_words = min_words

    def fix(self, content: str, options: RuleOptions) -> str:
        # Check-only rule, doesn't modify content
        return content

    def lint(self, content: str, options: RuleOptions,
             changed_lines: set[int]) -> list[LintResult]:
        import re

        # Remove code blocks
        content_no_code = re.sub(r'```.*?```', '', content, flags=re.DOTALL)
        # Remove inline code
        content_no_code = re.sub(r'`[^`]+`', '', content_no_code)

        # Count words
        words = re.findall(r'\b\w+\b', content_no_code)
        word_count = len(words)

        results = []
        if word_count < self.min_words:
            results.append(LintResult(
                id=self.id,
                rule_id=self.id,
                message=f"Document has only {word_count} words (minimum: {self.min_words})",
                line=1,
                lines=[1],
                severity=LintSeverity.WARNING,
                fixable=False
            ))

        return results

# Usage
engine = FormatEngine()
engine.register(WordCountRule(min_words=500))

result = engine.format(short_content)
for issue in result.lint_results:
    print(f"Line {issue.line}: {issue.message}")
```

## Example: Enforce Section Order

```python
from markdown_formatter.rules.base import BaseRule, RuleCategory
from markdown_formatter.core.models import LintResult, LintSeverity
import re

class SectionOrderRule(BaseRule):
    id = "section-order"
    name = "Section Order"
    description = "Enforce standard section order"
    category = RuleCategory.HEADING
    enabled = False

    # Required order (None means optional)
    required_order = [
        ('Abstract', True),
        ('Introduction', True),
        ('Related Work', False),
        ('Method', True),
        ('Experiments', True),
        ('Results', True),
        ('Discussion', False),
        ('Conclusion', True),
        ('References', True),
    ]

    def fix(self, content: str, options: RuleOptions) -> str:
        # Can't auto-fix section order
        return content

    def lint(self, content: str, options: RuleOptions,
             changed_lines: set[int]) -> list[LintResult]:
        results = []
        lines = content.split('\n')

        # Extract section headings
        sections = {}
        for i, line in enumerate(lines, start=1):
            if line.startswith('## '):
                section_name = line[3:].strip()
                sections[section_name] = i

        # Check order
        found_order = [name for name, _ in self.required_order if name in sections]
        actual_order = list(sections.keys())

        # Check if actual order matches required order
        pos = 0
        for section_name in actual_order:
            if section_name in found_order:
                expected_pos = found_order.index(section_name)
                if pos > expected_pos:
                    results.append(LintResult(
                        id=self.id,
                        rule_id=self.id,
                        message=f"Section '{section_name}' appears out of order",
                        line=sections[section_name],
                        lines=[sections[section_name]],
                        severity=LintSeverity.ERROR,
                        fixable=False
                    ))
                pos += 1

        # Check for missing required sections
        for section_name, required in self.required_order:
            if required and section_name not in sections:
                results.append(LintResult(
                    id=self.id,
                    rule_id=self.id,
                    message=f"Required section '{section_name}' is missing",
                    line=1,
                    lines=[1],
                    severity=LintSeverity.ERROR,
                    fixable=False
                ))

        return results
```

## Example: Custom TOC Generator

```python
from markdown_formatter.rules.base import BaseRule, RuleCategory
import re

class CustomTOCRule(BaseRule):
    id = "custom-toc"
    name = "Custom TOC"
    description = "Generate custom TOC with badges"
    category = RuleCategory.HEADING
    enabled = False

    def __init__(self, min_headings: int = 2):
        super().__init__()
        self.min_headings = min_headings

    def fix(self, content: str, options: RuleOptions) -> str:
        # Extract headings
        headings = []
        for line in content.split('\n'):
            match = re.match(r'^(#{1,6})\s+(.+)', line)
            if match:
                level = len(match.group(1))
                title = match.group(2).strip()
                # Strip markdown links from title
                title = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', title)
                headings.append((level, title, line))

        if len(headings) < self.min_headings:
            return content

        # Generate TOC
        toc_lines = ["## 📚 Table of Contents", ""]
        for level, title, _ in headings[1:]:  # Skip main title
            indent = "  " * (level - 1)
            # Create slug
            slug = title.lower()
            slug = re.sub(r'[^\w\s-]', '', slug)
            slug = slug.replace(' ', '-')
            toc_lines.append(f"{indent}- [{title}](#{slug})")

        toc = "\n".join(toc_lines)

        # Insert TOC after first heading
        if len(headings) > 0:
            first_heading_end = content.find('\n', content.find(headings[0][2]))
            if first_heading_end != -1:
                content = (content[:first_heading_end + 1] +
                         "\n" + toc + "\n" +
                         content[first_heading_end + 1:])

        return content

    def lint(self, content: str, options: RuleOptions,
             changed_lines: set[int]) -> list:
        return []  # Check not needed
```

## Creating Rule Packages

```python
# my_rules/__init__.py

from .custom_rules import (
    EmphasizeImportantRule,
    WordCountRule,
    SectionOrderRule
)

__all__ = [
    "EmphasizeImportantRule",
    "WordCountRule",
    "SectionOrderRule"
]

# my_rules/custom_rules.py

# (Rule implementations here)

# Usage
from my_rules import EmphasizeImportantRule, WordCountRule

engine = FormatEngine()
engine.register(EmphasizeImportantRule())
engine.register(WordCountRule(min_words=500))
```

## Rule Configuration

### Adding Options

```python
class ConfigurableRule(BaseRule):
    id = "configurable-rule"
    name = "Configurable Rule"
    category = RuleCategory.WHITESPACE

    def __init__(self, max_length: int = 100):
        super().__init__()
        self.max_length = max_length

    def fix(self, content: str, options: RuleOptions) -> str:
        # Use self.max_length
        lines = content.split('\n')
        result = []

        for line in lines:
            if len(line) > self.max_length:
                # Truncate long lines
                line = line[:self.max_length] + "..."
            result.append(line)

        return '\n'.join(result)

# Usage with custom config
engine.register(ConfigurableRule(max_length=80))
```

### Accessing Rule Options

```python
class MyRule(BaseRule):
    def fix(self, content: str, options: RuleOptions) -> str:
        # Access options
        list_marker = options.list_marker  # "-", "*", or "+"
        max_blank_lines = options.max_consecutive_blank_lines  # 1, 2, etc.

        # Use them in your logic
        # ...
```

## Testing Custom Rules

```python
import pytest
from markdown_formatter import FormatEngine

def test_emphasize_important_rule():
    engine = FormatEngine()
    engine.register(EmphasizeImportantRule())

    input_text = "IMPORTANT: Read this carefully."
    expected = "**IMPORTANT:** Read this carefully."

    result = engine.format(input_text)
    assert result.formatted == expected

def test_word_count_rule():
    engine = FormatEngine()
    engine.register(WordCountRule(min_words=100))

    short_text = "Too short."
    result = engine.format(short_text)

    # Should have lint result
    assert len(result.lint_results) == 1
    assert "word count" in result.lint_results[0].message.lower()
```

## Best Practices

1. **Start Simple**: Create simple rules first
2. **Test Thoroughly**: Unit tests for edge cases
3. **Document Clearly**: Explain what the rule does
4. **Handle Edge Cases**: Empty files, code blocks, etc.
5. **Make Configurable**: Add options for customization

## Advanced Topics

### Rule Dependencies

```python
class DependentRule(BaseRule):
    """Rule that depends on another rule running first."""

    def fix(self, content: str, options: RuleOptions) -> str:
        # Ensure heading-space runs first
        from markdown_formatter.rules.heading import HeadingSpaceRule
        heading_rule = HeadingSpaceRule()
        content = heading_rule.fix(content, options)

        # Now apply your logic
        # ...
        return content
```

### Performance Optimization

```python
import re

class CachedPatternRule(BaseRule):
    """Rule with compiled regex patterns for performance."""

    def __init__(self):
        super().__init__()
        # Compile patterns once
        self.heading_pattern = re.compile(r'^(#{1,6})\s+(.+)')
        self.code_pattern = re.compile(r'```.*?```', re.DOTALL)

    def fix(self, content: str, options: RuleOptions) -> str:
        # Use pre-compiled patterns
        for match in self.heading_pattern.finditer(content):
            # Process matches
            pass
        return content
```

## See Also

- [Python API Usage](./02_python_api_usage.md)
- [CI Integration](./03_ci_integration.md)
- [Batch Processing](./04_batch_processing.md)
