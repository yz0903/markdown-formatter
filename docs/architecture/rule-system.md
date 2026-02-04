# Rule System Architecture

## Overview

The rule system provides a modular, extensible framework for defining Markdown formatting and linting rules.

## Rule Hierarchy

```mermaid
graph TD
    BaseRule[BaseRule]
    BaseRule --> WhitespaceRule
    BaseRule --> HeadingRule
    BaseRule --> ListRule
    BaseRule --> BlockquoteRule
    BaseRule --> CodeRule
    BaseRule --> WritingRule
    BaseRule --> AcademicRule

    WhitespaceRule --> TrailingSpacesRule
    WhitespaceRule --> EOFNewlineRule
    WhitespaceRule --> ConsecutiveBlanksRule

    HeadingRule --> HeadingSpaceRule
    HeadingRule --> HeadingBlankLinesRule
    HeadingRule --> HeadingHierarchyRule
    HeadingRule --> HeadingTOCRule

    style BaseRule fill:#f9f9f9
    style WhitespaceRule fill:#e3f2fd
    style HeadingRule fill:#e3f2fd
```

## Base Rule Interface

```python
from markdown_formatter.rules.base import BaseRule, RuleCategory
from markdown_formatter.core.models import RuleOptions, LintResult, LintSeverity

class BaseRule:
    """Base class for all rules."""

    # Required metadata
    id: str                          # Unique identifier
    name: str                        # Human-readable name
    description: str                 # What the rule does
    category: RuleCategory            # Rule category
    enabled: bool = True             # Default enabled state

    # Required methods
    def fix(self, content: str, options: RuleOptions) -> str:
        """
        Auto-fix issues in content.

        Args:
            content: Markdown content
            options: Configuration options

        Returns:
            Fixed content
        """
        raise NotImplementedError

    def lint(self, content: str, options: RuleOptions,
             changed_lines: set[int]) -> list[LintResult]:
        """
        Check content for issues.

        Args:
            content: Markdown content
            options: Configuration options
            changed_lines: Lines modified by fix()

        Returns:
            List of detected issues
        """
        return []  # Default: no issues
```

## Rule Categories

```python
from markdown_formatter.core.models import RuleCategory

class RuleCategory(str, Enum):
    WHITESPACE = "whitespace"     # Spaces, newlines, blank lines
    HEADING = "heading"            # Titles, structure
    LIST = "list"                  # Bullet and numbered lists
    BLOCKQUOTE = "blockquote"      # Quoted blocks
    CODE = "code"                  # Code blocks, inline code
    WRITING = "writing"            # Quality, readability
    ACADEMIC = "academic"          # Papers, citations, references
```

## Fix-Only Rules

```python
class FixOnlyRule(BaseRule):
    """Rule that only fixes, doesn't lint."""

    id = "fix-only-example"
    name = "Fix Only Rule"
    description = "Auto-fixes issues"
    category = RuleCategory.WHITESPACE
    enabled = True

    def fix(self, content: str, options: RuleOptions) -> str:
        # Remove trailing spaces
        lines = content.split('\n')
        lines = [line.rstrip() for line in lines]
        return '\n'.join(lines)

    def lint(self, content: str, options: RuleOptions,
             changed_lines: set[int]) -> list:
        # No lint implementation
        return []
```

## Check-Only Rules

```python
class CheckOnlyRule(BaseRule):
    """Rule that only checks, doesn't modify."""

    id = "check-only-example"
    name = "Check Only Rule"
    description = "Checks for issues"
    category = RuleCategory.WRITING
    enabled = False

    def fix(self, content: str, options: RuleOptions) -> str:
        # Don't modify
        return content

    def lint(self, content: str, options: RuleOptions,
             changed_lines: set[int]) -> list:
        # Only check
        issues = []
        for i, line in enumerate(content.split('\n'), 1):
            if len(line) > 100:
                issues.append(LintResult(
                    id=str(i),
                    rule_id=self.id,
                    message=f"Line too long: {len(line)} chars",
                    line=i,
                    lines=[i],
                    severity=LintSeverity.WARNING,
                    fixable=False
                ))
        return issues
```

## Dual-Mode Rules

Most rules implement both `fix()` and `lint()`:

```python
class DualModeRule(BaseRule):
    """Rule that can both fix and check."""

    id = "dual-mode-example"
    name = "Dual Mode Rule"
    description = "Fixes and checks"
    category = RuleCategory.HEADING

    def fix(self, content: str, options: RuleOptions) -> str:
        # Fix: Ensure space after #
        lines = []
        for line in content.split('\n'):
            if line.startswith('#') and not line.startswith('# '):
                # Add space after #
                line = '#' + line[1:]
            lines.append(line)
        return '\n'.join(lines)

    def lint(self, content: str, options: RuleOptions,
             changed_lines: set[int]) -> list:
        # Check for remaining issues (after fix would run)
        issues = []
        for i, line in enumerate(content.split('\n'), 1):
            if line.startswith('#') and not line.startswith('# '):
                # This shouldn't happen after fix, but check anyway
                issues.append(LintResult(
                    id=str(i),
                    rule_id=self.id,
                    message="Heading missing space after #",
                    line=i,
                    lines=[i],
                    severity=LintSeverity.ERROR,
                    fixable=True
                ))
        return issues
```

## Rule Groups

### Organizing by Category

```python
# In each rule module (e.g., rules/whitespace.py)

whitespace_rules = [
    TrailingSpacesRule(),
    EOFNewlineRule(),
    ConsecutiveBlanksRule()
]

__all__ = ['whitespace_rules']
```

### Exporting

```python
# In rules/__init__.py

from . import whitespace, heading, list, blockquote, code, writing, academic

ALL_RULES = (
    *whitespace.whitespace_rules,
    *heading.heading_rules,
    *list.list_rules,
    *blockquote.blockquote_rules,
    *code.code_rules,
    *writing.writing_rules,
    *academic.academic_rules
)
```

## Rule Dependencies

### Declaration

```python
class DependsOnHeadingSpaceRule(BaseRule):
    """Rule that requires heading-space to run first."""

    id = "depends-on-heading-space"
    name = "Depends on Heading Space"
    category = RuleCategory.HEADING

    # Declare dependency
    dependencies = ["heading-space"]

    def fix(self, content: str, options: RuleOptions) -> str:
        # Ensure heading-space runs first
        # ...
        pass
```

### Execution

```python
class FormatEngine:
    def _sort_rules_by_dependencies(self, rules: list) -> list:
        """Topological sort of rules by dependencies."""
        # Simple Kahn's algorithm
        sorted_rules = []
        remaining = rules.copy()

        while remaining:
            # Find rules with no unmet dependencies
            ready = [
                r for r in remaining
                if all(d in [rule.id for rule in sorted_rules]
                       for d in getattr(r, 'dependencies', []))
            ]

            if not ready:
                raise ValueError(f"Circular dependency in {[r.id for r in remaining]}")

            for rule in ready:
                sorted_rules.append(rule)
                remaining.remove(rule)

        return sorted_rules
```

## Rule Configuration

### Accessing Options

```python
class ConfigurableRule(BaseRule):
    id = "configurable"
    name = "Configurable Rule"
    category = RuleCategory.WRITING

    def __init__(self, threshold: int = 100):
        super().__init__()
        self.threshold = threshold

    def fix(self, content: str, options: RuleOptions) -> str:
        # Access options
        custom_threshold = getattr(options, 'max_paragraph_chars', None)
        threshold = custom_threshold or self.threshold
        # ...
        return content
```

### Custom Options

```python
class RuleOptions:
    """Configuration options passed to rules."""

    # Standard options
    list_marker: str = "-"
    list_indent_size: int = 2
    max_consecutive_blank_lines: int = 1
    heading_blank_lines_before: int = 1
    heading_blank_lines_after: int = 1
    code_fence_style: str = "```"
    max_heading_depth: int = 4
    max_paragraph_chars: int = 800

    # Academic options
    figure_format: str = "Figure 1:"
    table_format: str = "Table 1:"
    citation_style: str = "ieee"

    # Spelling options
    enable_english_spell: bool = False
    enable_chinese_spell: bool = False
    spell_min_word_length: int = 3
```

## Rule Registry

### Registration

```python
class FormatEngine:
    def __init__(self):
        self._rules = {}  # id -> rule mapping
        self._categories = {}  # category -> [rules]

    def register(self, rule: BaseRule):
        """Register a rule."""
        if rule.id in self._rules:
            raise ValueError(f"Rule {rule.id} already registered")

        self._rules[rule.id] = rule

        # Update category index
        category = rule.category
        if category not in self._categories:
            self._categories[category] = []
        self._categories[category].append(rule)
```

### Retrieval

```python
def get_rule(self, rule_id: str) -> Optional[BaseRule]:
    """Get rule by ID."""
    return self._rules.get(rule_id)

def get_rules_by_category(self, category: RuleCategory) -> list[BaseRule]:
    """Get all rules in a category."""
    return self._categories.get(category, []).copy()
```

## Best Practices

### 1. Keep Rules Focused

```python
# Good: Single responsibility
class TrailingSpacesRule(BaseRule):
    def fix(self, content, options):
        return '\n'.join(line.rstrip() for line in content.split('\n'))

# Bad: Multiple responsibilities
class MiscRule(BaseRule):
    def fix(self, content, options):
        # Fixes trailing spaces
        # And heading spaces
        # And list markers...
        pass
```

### 2. Make Rules Testable

```python
def test_trailing_spaces_rule():
    rule = TrailingSpacesRule()

    input_text = "line one  \nline two\n"
    expected = "line one\nline two\n"

    result = rule.fix(input_text, RuleOptions())
    assert result == expected
```

### 3. Document Clearly

```python
class MyRule(BaseRule):
    """
    Clear description of what this rule does.

    Examples:
        Input:
            ```markdown
            #Heading without space
            ```

        Output:
            ```markdown
            # Heading without space
            ```
    """
    # ...
```

### 4. Use Appropriate Category

```python
# Choose category that best fits the rule
class MyRule(BaseRule):
    category = RuleCategory.WHITESPACE  # If it deals with spaces
    # or
    category = RuleCategory.HEADING     # If it deals with titles
```

## See Also

- [Engine](engine.md) - Core engine
- [Preset System](preset-system.md) - Rule configuration
- [Data Flow](data-flow.md) - Execution flow
