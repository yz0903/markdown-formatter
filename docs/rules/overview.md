# Rules Overview

This document provides a complete overview of all rules in markdown-formatter.

## Rule Summary

| Category | Rules | Auto-fix | Check-only | Total |
|----------|-------|----------|------------|-------|
| Whitespace | 3 | 3 | 0 | 3 |
| Heading | 4 | 3 | 1 | 4 |
| List | 2 | 2 | 0 | 2 |
| Blockquote | 1 | 1 | 0 | 1 |
| Code | 3 | 2 | 1 | 3 |
| Writing | 4 | 0 | 4 | 4 |
| Academic | 8 | 0 | 8 | 8 |
| **Total** | **25** | **11** | **14** | **25** |

## Rule Categories

### Whitespace Rules (3 rules)

Fix basic spacing issues in Markdown documents.

| Rule ID | Description | Fixes | Checks |
|--------|-------------|-------|--------|
| `trailing-spaces` | Remove trailing spaces | ✅ | ❌ |
| `eof-newline` | Ensure file ends with newline | ✅ | ❌ |
| `consecutive-blanks` | Limit consecutive blank lines to 1 | ✅ | ❌ |

**Examples:** [basic/01_trailing_spaces.md](../examples/basic/01_trailing_spaces.md)

### Heading Rules (4 rules)

Manage heading formatting, structure, and table of contents.

| Rule ID | Description | Fixes | Checks |
|---------|-------------|-------|--------|
| `heading-space` | Ensure space after `#` | ✅ | ❌ |
| `heading-blank-lines` | Standardize blank lines around headings | ✅ | ❌ |
| `heading-hierarchy` | Check heading level jumps | ❌ | ✅ |
| `heading-toc` | Generate table of contents | ✅ | ❌ |

**Examples:** [heading/](../examples/heading/)

### List Rules (2 rules)

Standardize list formatting and indentation.

| Rule ID | Description | Fixes | Checks |
|---------|-------------|-------|--------|
| `list-marker-style` | Unify list markers to `-` | ✅ | ❌ |
| `list-indent` | Standardize list indentation | ✅ | ❌ |

**Examples:** [list/](../examples/list/)

### Blockquote Rules (1 rule)

| Rule ID | Description | Fixes | Checks |
|---------|-------------|-------|--------|
| `blockquote-space` | Ensure space after `>` | ✅ | ❌ |

**Examples:** [blockquote/01_blockquote_space.md](../examples/blockquote/01_blockquote_space.md)

### Code Rules (3 rules)

Handle code block formatting and detection.

| Rule ID | Description | Fixes | Checks |
|---------|-------------|-------|--------|
| `code-fence-style` | Unify code fence style to ` ``` ` | ✅ | ❌ |
| `code-fence-spacing` | Add blank lines around code | ✅ | ❌ |
| `unwrapped-code` | Detect code needing blocks | ❌ | ✅ |

**Examples:** [code/](../examples/code/)

### Writing Rules (4 rules)

Check writing quality and readability.

| Rule ID | Description | Fixes | Checks |
|---------|-------------|-------|--------|
| `heading-depth` | Check max heading depth (4) | ❌ | ✅ |
| `long-paragraph` | Check paragraph length (800 chars) | ❌ | ✅ |
| `english-spelling` | Check English spelling | ❌ | ✅ |
| `chinese-spelling` | Check Chinese spelling | ❌ | ✅ |

**Examples:** [writing/](../examples/writing/)

### Academic Rules (8 rules)

Validate academic paper formatting (IEEE, ACM, APA).

| Rule ID | Description | Fixes | Checks |
|---------|-------------|-------|--------|
| `heading-numbering` | Validate heading numbering (I., 1., 1.1) | ❌ | ✅ |
| `figure-caption-format` | Check figure captions (Figure 1:) | ❌ | ✅ |
| `table-caption-format` | Check table captions (Table 1:) | ❌ | ✅ |
| `citation-format` | Validate citation style | ❌ | ✅ |
| `reference-list-format` | Check reference list | ❌ | ✅ |
| `figure-reference` | Validate figure references | ❌ | ✅ |
| `abstract-format` | Check abstract section | ❌ | ✅ |
| `keywords-format` | Check keywords section | ❌ | ✅ |

**Examples:** [academic/](../examples/academic/)

## Execution Order

Rules execute in this specific order:

```mermaid
graph LR
    A[code-fence-style] --> B[code-fence-spacing]
    B --> C[trailing-spaces]
    C --> D[heading-space]
    D --> E[heading-blank-lines]
    E --> F[list-marker-style]
    F --> G[list-indent]
    G --> H[blockquote-space]
    H --> I[consecutive-blanks]
    I --> J[eof-newline]
```

## By Use Case

### For Blog Posts

Use `standard` preset:
```bash
markdown-formatter format post.md --preset standard
```

Included rules:
- All whitespace rules
- Heading formatting
- List formatting
- Code formatting

### For Technical Documentation

Use `documentation` preset:
```bash
markdown-formatter format docs.md --preset documentation
```

Additionally includes:
- List indentation
- Heading hierarchy validation
- Unwrapped code detection

### For Academic Papers

Use IEEE/ACM/APA preset:
```bash
markdown-formatter format paper.md --preset ieee
```

Additionally includes:
- All formatting rules
- Citation format validation
- Figure/table caption validation
- Reference list validation

### For Quality Checks

Use `quality` preset:
```bash
markdown-formatter format doc.md --check --preset quality
```

Focuses on:
- Heading depth
- Paragraph length
- Unwrapped code detection

### For Minimal Changes

Use `writing` preset:
```bash
markdown-formatter format essay.md --preset writing
```

Minimal changes:
- Trailing spaces only
- EOF newline
- Heading space

## Quick Reference

### Find Rule by ID

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

rule = engine.get_rule("trailing-spaces")
print(rule.name)  # "Trailing Spaces"
```

### Get All Rules in Category

```python
from markdown_formatter.core.models import RuleCategory

heading_rules = engine.get_rules_by_category(RuleCategory.HEADING)
for rule in heading_rules:
    print(f"{rule.id}: {rule.name}")
```

### List All Rules

```python
for rule in engine.get_rules():
    print(f"{rule.id}: {rule.name} ({rule.category.value})")
```

## Examples Reference

Each rule has detailed examples in the `examples/` directory:

- [Basic Rules](../examples/basic/) - Whitespace fundamentals
- [Heading Rules](../examples/heading/) - Titles and structure
- [List Rules](../examples/list/) - Lists and nesting
- [Code Rules](../examples/code/) - Code blocks
- [Writing Rules](../examples/writing/) - Quality checks
- [Academic Rules](../examples/academic/) - Paper formatting

## See Also

- [Development Guide](../development/adding-rules.md) - Creating custom rules
- [API Reference](../api/rules.md) - Rules API
