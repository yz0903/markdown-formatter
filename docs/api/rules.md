# Rules API

Reference for working with rules in markdown-formatter.

## BaseRule Class

All rules inherit from `BaseRule`.

```python
from markdown_formatter.rules.base import BaseRule, RuleCategory
```

### Class Definition

```python
class BaseRule:
    """Base class for all formatting rules."""

    id: str
    """Unique identifier for the rule."""

    name: str
    """Human-readable name."""

    description: str
    """Brief description of what the rule does."""

    category: RuleCategory
    """Which category the rule belongs to."""

    enabled: bool
    """Whether the rule is enabled by default."""
```

### Methods

#### `fix(content: str, options: RuleOptions) -> str`

Apply formatting fixes to content.

```python
def fix(self, content: str, options: RuleOptions) -> str:
    """Fix content according to this rule.

    Args:
        content: Input markdown content
        options: Formatting options

    Returns:
        Fixed markdown content
    """
```

#### `lint(content: str, options: RuleOptions, changed_lines: set[int]) -> list[LintResult]`

Check content for issues.

```python
def lint(
    self,
    content: str,
    options: RuleOptions,
    changed_lines: Optional[set[int]] = None,
) -> List[LintResult]:
    """Check content for issues.

    Args:
        content: Input markdown content
        options: Formatting options
        changed_lines: Line numbers to filter checks

    Returns:
        List of lint results
    """
```

## Rule Categories

```python
from markdown_formatter.core.models import RuleCategory

RuleCategory.WHITESPACE   # Spaces, newlines
RuleCategory.HEADING      # Titles, structure
RuleCategory.LIST         # Bullets, numbers
RuleCategory.BLOCKQUOTE   # Quotes
RuleCategory.CODE         # Code blocks
RuleCategory.WRITING      # Quality, readability
RuleCategory.ACADEMIC     # Papers, citations
```

## Accessing Rules

### Get All Rules

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

rules = engine.get_rules()
for rule in rules:
    print(f"{rule.id}: {rule.name}")
```

### Get Rule by ID

```python
rule = engine.get_rule("trailing-spaces")
if rule:
    print(rule.name)
    print(rule.description)
```

### Get Rules by Category

```python
from markdown_formatter.core.models import RuleCategory

heading_rules = engine.get_rules_by_category(RuleCategory.HEADING)
for rule in heading_rules:
    print(f"{rule.id}: {rule.name}")
```

## Using Rules Directly

### Single Rule

```python
from markdown_formatter.rules.whitespace import TrailingSpacesRule
from markdown_formatter.core.models import RuleOptions

rule = TrailingSpacesRule()

# Fix content
fixed = rule.fix("Text with trailing spaces  ", RuleOptions())
# Result: "Text with trailing spaces"

# Check for issues
issues = rule.lint("Text", RuleOptions(), set())
```

### Multiple Rules

```python
from markdown_formatter.rules.whitespace import whitespace_rules
from markdown_formatter.rules.heading import heading_rules

content = "#Title\n\nText  "

# Apply rules sequentially
for rule in whitespace_rules + heading_rules:
    content = rule.fix(content, RuleOptions())
```

## Creating Custom Rules

### Rule Template

```python
from markdown_formatter.rules.base import BaseRule
from markdown_formatter.core.models import (
    RuleCategory,
    RuleOptions,
    LintResult,
    LintSeverity,
)

class MyRule(BaseRule):
    """Custom rule description."""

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
        # Implementation
        return content

    def lint(
        self,
        content: str,
        options: RuleOptions,
        changed_lines: Optional[set[int]] = None,
    ) -> List[LintResult]:
        """Check content."""
        return []
```

### Registering Custom Rules

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
engine.register(MyRule())
```

See [Adding Rules](../development/adding-rules.md) for complete guide.

## Rule Modules

```python
# Import rule modules
from markdown_formatter.rules import whitespace, heading, list, blockquote, code, writing, academic

# Access rule lists
whitespace.whitespace_rules
heading.heading_rules
list.list_rules
blockquote.blockquote_rules
code.code_rules
writing.writing_rules
academic.academic_rules
```

## Rule Properties

### Checking Rule Type

```python
from markdown_formatter.rules.whitespace import TrailingSpacesRule

rule = TrailingSpacesRule()

# Check if rule is fix-only
has_fix = hasattr(rule, 'fix') and callable(rule.fix)

# Check if rule is lint-only
is_check_only = not rule.enabled  # Convention
```

### Rule Metadata

```python
rule.id                    # "trailing-spaces"
rule.name                  # "Trailing Spaces"
rule.description           # "Remove trailing spaces from lines"
rule.category.value        # "whitespace"
rule.enabled               # True
```

## Built-in Rules Reference

### Whitespace Rules

| Rule ID | Name | Type |
|---------|------|------|
| `trailing-spaces` | Trailing Spaces | Fix |
| `eof-newline` | EOF Newline | Fix |
| `consecutive-blanks` | Consecutive Blank Lines | Fix |

```python
from markdown_formatter.rules.whitespace import (
    TrailingSpacesRule,
    EofNewlineRule,
    ConsecutiveBlanksRule,
)
```

### Heading Rules

| Rule ID | Name | Type |
|---------|------|------|
| `heading-space` | Heading Space | Fix |
| `heading-blank-lines` | Heading Blank Lines | Fix |
| `heading-hierarchy` | Heading Hierarchy | Check |
| `heading-toc` | Heading TOC | Fix |

```python
from markdown_formatter.rules.heading import (
    HeadingSpaceRule,
    HeadingBlankLinesRule,
    HeadingHierarchyRule,
    HeadingTOCRule,
)
```

### List Rules

| Rule ID | Name | Type |
|---------|------|------|
| `list-marker-style` | List Marker Style | Fix |
| `list-indent` | List Indent | Fix |

```python
from markdown_formatter.rules.list import (
    ListMarkerStyleRule,
    ListIndentRule,
)
```

### Blockquote Rules

| Rule ID | Name | Type |
|---------|------|------|
| `blockquote-space` | Blockquote Space | Fix |

```python
from markdown_formatter.rules.blockquote import BlockquoteSpaceRule
```

### Code Rules

| Rule ID | Name | Type |
|---------|------|------|
| `code-fence-style` | Code Fence Style | Fix |
| `code-fence-spacing` | Code Fence Spacing | Fix |
| `unwrapped-code` | Unwrapped Code | Check |

```python
from markdown_formatter.rules.code import (
    CodeFenceStyleRule,
    CodeFenceSpacingRule,
    UnwrappedCodeRule,
)
```

### Writing Rules

| Rule ID | Name | Type |
|---------|------|------|
| `heading-depth` | Heading Depth | Check |
| `long-paragraph` | Long Paragraph | Check |
| `english-spelling` | English Spelling | Check |
| `chinese-spelling` | Chinese Spelling | Check |

```python
from markdown_formatter.rules.writing import (
    HeadingDepthRule,
    LongParagraphRule,
    EnglishSpellingRule,
    ChineseSpellingRule,
)
```

### Academic Rules

| Rule ID | Name | Type |
|---------|------|------|
| `heading-numbering` | Heading Numbering | Check |
| `figure-caption-format` | Figure Caption Format | Check |
| `table-caption-format` | Table Caption Format | Check |
| `citation-format` | Citation Format | Check |
| `reference-list-format` | Reference List Format | Check |
| `figure-reference` | Figure Reference | Check |
| `abstract-format` | Abstract Format | Check |
| `keywords-format` | Keywords Format | Check |

```python
from markdown_formatter.rules.academic import (
    HeadingNumberingRule,
    FigureCaptionFormatRule,
    TableCaptionFormatRule,
    CitationFormatRule,
    ReferenceListFormatRule,
    FigureReferenceRule,
    AbstractFormatRule,
    KeywordsFormatRule,
)
```

## Rule Execution Order

Rules execute in a specific order to ensure correct results:

1. `code-fence-style` - Normalize first
2. `code-fence-spacing` - Add spacing
3. `trailing-spaces` - Clean line endings
4. `heading-space` - Fix headings
5. `heading-blank-lines` - Add spacing
6. `list-marker-style` - Normalize markers
7. `list-indent` - Fix indentation
8. `blockquote-space` - Fix blockquotes
9. `consecutive-blanks` - Normalize spacing
10. `eof-newline` - Ensure file ending

Lint rules execute after all fix rules.

## See Also

- [Core API](./core.md) - FormatEngine and models
- [Rules Overview](../rules/overview.md) - All rules documented
- [Adding Rules](../development/adding-rules.md) - Creating custom rules
