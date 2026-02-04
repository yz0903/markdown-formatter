# Heading Rules

Heading rules manage title formatting, structure validation, and table of contents generation.

## Overview

| Rule ID | Name | Type | Default |
|---------|------|------|---------|
| `heading-space` | Heading Space | Fix | ✅ Enabled |
| `heading-blank-lines` | Heading Blank Lines | Fix | ✅ Enabled |
| `heading-hierarchy` | Heading Hierarchy | Check | ❌ Disabled |
| `heading-toc` | Heading TOC | Fix | ✅ Enabled |

---

## Heading Space

**Rule ID:** `heading-space`

Ensure a space exists between `#` symbols and heading text.

### What it Checks

- Missing space after `#`: `#Title` → `# Title`
- Multiple spaces collapsed to one: `##  Title` → `## Title`

### Example

**Input:**
```markdown
#Main Title
##Subtitle
###   Deep Heading
```

**Output:**
```markdown
# Main Title
## Subtitle
### Deep Heading
```

### Configuration

No specific configuration options.

### Related

- [Example: `01_heading_space.md`](../../examples/heading/01_heading_space.md)

---

## Heading Blank Lines

**Rule ID:** `heading-blank-lines`

Standardize blank lines before and after headings.

### What it Checks

- Missing blank lines before headings
- Missing blank lines after headings
- Too many blank lines (respects `max_consecutive_blank_lines`)

### Example

**Input:**
```markdown
# Title
Content right after.

## Subtitle

Content before.

### Sub-subtitle
End.
```

**Output:**
```markdown
# Title

Content right after.

## Subtitle

Content before.

### Sub-subtitle

End.
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    heading_blank_lines_before=2,  # 2 blank lines before headings
    heading_blank_lines_after=1    # 1 blank line after headings
)
```

**Options:**

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `heading_blank_lines_before` | int | 1 | Blank lines before headings |
| `heading_blank_lines_after` | int | 1 | Blank lines after headings |

### Special Cases

- **File start:** No blank lines added before the first heading if it's the first content
- **Headings in sequence:** Blank lines are maintained between consecutive headings

### Related

- [Consecutive Blanks](./whitespace.md#consecutive-blank-lines) - Global blank line handling
- [Example: `02_heading_blank_lines.md`](../../examples/heading/02_heading_blank_lines.md)

---

## Heading Hierarchy

**Rule ID:** `heading-hierarchy`

Check heading level continuity (lint-only rule).

### What it Checks

- First heading must be H1 (`# Title`)
- No level skipping (H1 → H3 is invalid)
- Proper nesting structure

### Example Issues

**Invalid: First heading not H1**
```markdown
## Introduction  # ⚠️ Warning: Should be H1
Content.
```

**Invalid: Level skipping**
```markdown
# Main Title

### Subsection  # ⚠️ Warning: Skips H2
Content.
```

**Valid hierarchy:**
```markdown
# Title

## Section 1

### Subsection 1.1

#### Detail 1.1.1

## Section 2
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    enabled_rules=["heading-hierarchy"],  # Enable this rule
)
```

**Option:** `hierarchy_strict`
- **Type:** `bool`
- **Default:** `False`
- **Description:** Enable strict hierarchy validation

### Lint Results

```python
# Check for hierarchy issues
result = engine.format(content)

for issue in result.lint_results:
    if issue.rule_id == "heading-hierarchy":
        print(f"Line {issue.line}: {issue.message}")
```

### Related

- [Heading Tree](../internals/heading-tree.md) - Internal tree structure
- [Example: `03_heading_hierarchy.md`](../../examples/heading/03_heading_hierarchy.md)

---

## Heading TOC

**Rule ID:** `heading-toc`

Generate or validate table of contents.

### What it Does

- Generates TOC when headings exceed threshold
- Updates existing TOC
- Removes TOC when headings removed
- Supports multiple styles and positions

### TOC Generation Example

**Input:**
```markdown
# Main Title

## Section 1

### Subsection 1.1

## Section 2
```

**Output (with default settings):**
```markdown
# Main Title

## Table of Contents

- [Section 1](#section-1)
  - [Subsection 1.1](#subsection-11)
- [Section 2](#section-2)

## Section 1

### Subsection 1.1

## Section 2
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    toc_min_headings=3,        # Minimum headings for TOC
    toc_max_depth=3,           # Maximum TOC depth
    toc_style="simple",        # "simple" or "numbered"
    toc_title="## Contents",   # TOC section title
    toc_position="start",      # "start" or "after-first-heading"
    toc_include_links=True,    # Include anchor links
)
```

**Options:**

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `toc_min_headings` | int | 3 | Minimum headings required for TOC |
| `toc_max_depth` | int | 3 | Maximum depth in TOC |
| `toc_style` | str | "simple" | "simple" or "numbered" |
| `toc_title` | str | "## Table of Contents" | TOC section title |
| `toc_position` | str | "start" | "start" or "after-first-heading" |
| `toc_include_links` | bool | True | Include anchor links |

### TOC Styles

**Simple style:**
```markdown
## Table of Contents

- [Section 1](#section-1)
  - [Subsection 1.1](#subsection-11)
- [Section 2](#section-2)
```

**Numbered style:**
```markdown
## Table of Contents

1. [Section 1](#section-1)
    1.1. [Subsection 1.1](#subsection-11)
2. [Section 2](#section-2)
```

### TOC Position

**Start (default):** TOC placed at beginning of document

```markdown
[TOC here]

# Title

## Section
```

**After first heading:** TOC placed after the first heading

```markdown
# Title

[TOC here]

## Section
```

### Linting

Checks if TOC is missing when it should exist:

```python
result = engine.format(content)

for issue in result.lint_results:
    if issue.rule_id == "heading-toc":
        print(f"Line {issue.line}: {issue.message}")
        # "Document has multiple headings but no TOC"
```

### Related

- [Heading Tree](../internals/heading-tree.md) - Tree extraction and anchor generation
- [Example: `04_heading_toc_simple.md`](../../examples/heading/04_heading_toc_simple.md)
- [Example: `05_heading_toc_numbered.md`](../../examples/heading/05_heading_toc_numbered.md)

---

## Preset Usage

### Standard Preset

```bash
markdown-formatter format file.md --preset standard
```

Includes:
- ✅ `heading-space`
- ✅ `heading-blank-lines`
- ✅ `heading-toc`

### Documentation Preset

```bash
markdown-formatter format docs.md --preset documentation
```

Additionally includes:
- ✅ `heading-hierarchy` (check-only)

### Academic Presets

```bash
markdown-formatter format paper.md --preset ieee
```

Heading rules work alongside academic numbering validation:
- ✅ `heading-space`
- ✅ `heading-blank-lines`
- ✅ `heading-numbering` (academic rule)

---

## Python API Usage

```python
from markdown_formatter import FormatEngine
from markdown_formatter.rules.heading import heading_rules

engine = FormatEngine()

# Register all heading rules
engine.register_all(heading_rules)

# Or register specific rules
from markdown_formatter.rules.heading import HeadingSpaceRule, HeadingTOCRule
engine.register(HeadingSpaceRule())
engine.register(HeadingTOCRule())

# Format with TOC options
result = engine.format(
    content,
    toc_min_headings=3,
    toc_max_depth=3,
    toc_style="numbered",
    toc_title="## 📑 Contents",
)

# Check TOC generation
if "heading-toc" in result.applied_rules:
    print("TOC was generated or updated")
```

---

## Implementation Details

### Heading Tree Structure

```python
from markdown_formatter.utils.heading_tree import extract_heading_tree

headings = extract_heading_tree(content)

# Each heading has:
# - level: H1-H6 depth
# - text: Heading text
# - anchor: URL-friendly slug
# - line: Line number
# - children: Nested headings
```

### Anchor Generation

Anchors are generated automatically:
1. Lowercase the text
2. Remove special characters
3. Replace spaces with hyphens
4. Remove consecutive hyphens

```python
"My Section Title" → "my-section-title"
"API & REST" → "api-rest"
```

### Execution Order

Heading rules execute in this order:

1. `heading-space` - Fix spacing
2. `heading-blank-lines` - Add spacing
3. `heading-toc` - Generate TOC (last, so it includes all headings)
4. `heading-hierarchy` - Validate (lint phase)

---

## Testing

```bash
# Test heading rules
pytest tests/test_rules/test_heading.py -v

# Test specific rule
pytest tests/test_rules/test_heading.py::test_heading_space -v

# Test TOC generation
pytest tests/test_rules/test_heading.py::test_heading_toc -v
```

---

## See Also

- [Rules Overview](./overview.md) - All rules
- [Academic Rules](./academic.md) - Academic heading numbering
- [Heading Tree](../internals/heading-tree.md) - Tree implementation
- [Data Flow](../architecture/data-flow.md) - Processing pipeline
