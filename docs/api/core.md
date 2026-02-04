# API Reference

## Core Classes

### FormatEngine

The main formatter engine.

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
```

#### Methods

##### `__init__()`

Create a new engine instance.

```python
engine = FormatEngine()
```

##### `register(rule: BaseRule)`

Register a single rule.

```python
from markdown_formatter.rules.whitespace import TrailingSpacesRule

engine.register(TrailingSpacesRule())
```

**Parameters:**
- `rule` (BaseRule): Rule instance to register

**Raises:**
- `ValueError`: If rule ID already registered

##### `register_all(rules: List[BaseRule])`

Register multiple rules at once.

```python
from markdown_formatter.rules import whitespace, heading

rules = whitespace.whitespace_rules + heading.heading_rules
engine.register_all(rules)
```

##### `format(content: str, **options) -> FormatResult`

Format Markdown content.

```python
result = engine.format(
    content,
    enabled_rules=["trailing-spaces", "heading-space"],
    list_marker="*",
    max_consecutive_blank_lines=2
)
```

**Parameters:**
- `content` (str): Markdown content to format
- `enabled_rules` (List[str], optional): Rules to enable
- `disabled_rules` (List[str], optional): Rules to disable
- `**options`: Rule options (see RuleOptions)

**Returns:** `FormatResult` object

##### `get_rules() -> List[BaseRule]`

Get all registered rules.

```python
rules = engine.get_rules()
for rule in rules:
    print(f"{rule.id}: {rule.name}")
```

##### `get_rule(rule_id: str) -> Optional[BaseRule]`

Get rule by ID.

```python
rule = engine.get_rule("trailing-spaces")
if rule:
    print(rule.name)
```

##### `get_rules_by_category(category: RuleCategory) -> List[BaseRule]`

Get all rules in a category.

```python
from markdown_formatter.core.models import RuleCategory

heading_rules = engine.get_rules_by_category(RuleCategory.HEADING)
```

##### `set_default_options(**options)`

Set default options for all formatting operations.

```python
engine.set_default_options(
    list_marker="*",
    max_consecutive_blank_lines=2
)
```

##### `get_default_options() -> RuleOptions`

Get current default options.

```python
options = engine.get_default_options()
print(options.list_marker)
```

### FormatResult

Result object returned by `FormatEngine.format()`.

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `original` | str | Original input content |
| `formatted` | str | Formatted output content |
| `applied_rules` | List[str] | Rule IDs that were applied |
| `lint_results` | List[LintResult] | Issues found during linting |
| `changed_lines` | Set[int] | Line numbers that were modified |
| `has_changes` | bool | Whether content was modified |

#### Usage

```python
result = engine.format(content)

# Check if changes were made
if result.has_changes:
    print(f"Modified {len(result.changed_lines)} lines")

# View applied rules
for rule_id in result.applied_rules:
    print(f"Applied: {rule_id}")

# Check for issues
for issue in result.lint_results:
    print(f"Line {issue.line}: {issue.message}")
    print(f"  Severity: {issue.severity}")
    print(f"  Fixable: {issue.fixable}")

# Get formatted content
output = result.formatted
```

### RuleOptions

Configuration options for formatting.

#### Attributes

| Option | Type | Default | Description |
|--------|------|--------|-------------|
| `list_marker` | str | "-" | Unordered list marker (`-`, `*`, or `+`) |
| `list_indent_size` | int | 2 | Spaces per indent level |
| `max_consecutive_blank_lines` | int | 1 | Maximum consecutive blank lines |
| `heading_blank_lines_before` | int | 1 | Blank lines before heading |
| `heading_blank_lines_after` | int | 1 | Blank lines after heading |
| `code_fence_style` | str | "```" | Code fence style (``` or ~~~) |
| `max_heading_depth` | int | 4 | Maximum heading depth allowed |
| `max_paragraph_chars` | int | 800 | Maximum paragraph characters |
| `figure_format` | str | "Figure 1:" | Figure caption format |
| `table_format` | str | "Table 1:" | Table caption format |
| `citation_style` | str | "ieee" | Citation style (ieee/acm/apa) |

#### Academic Options

| Option | Type | Default | Description |
|--------|------|--------|-------------|
| `enable_english_spell` | bool | False | Enable English spelling check |
| `enable_chinese_spell` | bool | False | Enable Chinese spelling check |
| `spell_check_code_blocks` | bool | False | Check spelling in code blocks |
| `spell_min_word_length` | int | 3 | Minimum word length for spell check |

#### TOC Options

| Option | Type | Default | Description |
|--------|------|--------|-------------|
| `toc_min_headings` | int | 3 | Minimum headings for TOC generation |
| `toc_max_depth` | int | 3 | Maximum TOC depth |
| `toc_style` | str | "simple" | TOC style (simple/numbered) |
| `toc_title` | str | "## Table of Contents" | TOC section title |
| `toc_position` | str | "start" | Where to place TOC |
| `toc_include_links` | bool | True | Include links in TOC |
| `hierarchy_strict` | bool | False | Strict hierarchy validation |

### LintResult

Result from a lint check.

#### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `id` | str | Unique result identifier |
| `rule_id` | str | Rule that generated this result |
| `message` | str | Human-readable message |
| `line` | int | Line number (1-based) |
| `lines` | List[int] | Related line numbers |
| `severity` | LintSeverity | Severity level (INFO/WARNING/ERROR) |
| `fixable` | bool | Whether this can be auto-fixed |

#### LintSeverity

```python
from markdown_formatter.core.models import LintSeverity

LintSeverity.INFO = "info"
LintSeverity.WARNING = "warning"
LintSeverity.ERROR = "error"
```

## Exporters

### JSON Export

```python
from markdown_formatter.exporters import export_json

json_str = export_json(result)
print(json_str)
```

### Markdown Report

```python
from markdown_formatter.exporters import export_markdown

report = export_markdown(result)
print(report)
```

### SARIF Export

```python
from markdown_formatter.exporters import export_sarif

sarif = export_sarif(result)
```

## See Also

- [Engine](../architecture/engine.md) - Engine details
- [Rule System](../architecture/rule-system.md) - Rule details
- [CLI Reference](cli.md) - CLI commands
