---
preset: standard
description: Balanced rules for most use cases with TOC generation
rules: 10
difficulty: basic
tags: [preset, standard, toc]
---

# Standard Preset Example

## Preset Description

The `standard` preset provides balanced formatting rules for most Markdown
documents. It includes essential whitespace, heading, and formatting rules,
plus automatic table of contents generation.

## Enabled Rules

| Rule ID | Category | Description |
|---------|----------|-------------|
| trailing-spaces | whitespace | Remove trailing spaces |
| eof-newline | whitespace | Ensure file ends with newline |
| consecutive-blanks | whitespace | Limit consecutive blank lines to 1 |
| heading-space | heading | Ensure space after # |
| heading-blank-lines | heading | Standardize blank lines around headings |
| heading-toc | heading | Generate table of contents |
| list-marker-style | list | Unify list markers to `-` |
| blockquote-space | blockquote | Ensure space after > |
| code-fence-style | code | Unify code fence style to ``` |
| code-fence-spacing | code | Add blank lines around code blocks |

## Input Example

```markdown
# My Document

This is a sample.


## Section One
Content here...


### Subsection
More content.



## Section Two

* Item one
+ Item two
- Item three

>Quote here
>Another line

```python
def hello():
    print("Hello")
```
End of document```

## Output Example

```markdown
# My Document

## Table of Contents

- [Section One](#section-one)
  - [Subsection](#subsection)
- [Section Two](#section-two)

## Section One

Content here.

### Subsection

More content.

## Section Two

- Item one
- Item two
- Item three

> Quote here
> Another line

```python
def hello():
    print("Hello")
```

End of document
```

## Configuration

```python
{
    "enabled_rules": [
        "trailing-spaces",
        "eof-newline",
        "consecutive-blanks",
        "heading-space",
        "heading-blank-lines",
        "heading-toc",
        "list-marker-style",
        "blockquote-space",
        "code-fence-style",
        "code-fence-spacing"
    ],
    "list_marker": "-",
    "max_consecutive_blank_lines": 1,
    "heading_blank_lines_before": 1,
    "heading_blank_lines_after": 1,
    "code_fence_style": "```",
    "toc_min_headings": 3,
    "toc_max_depth": 3,
    "toc_style": "simple",
    "toc_title": "## Table of Contents"
}
```

## Use Cases

- **General documentation**: Tech docs, README files
- **Blog posts**: Articles and tutorials
- **Project documentation**: Software project docs
- **Personal notes**: Organized notes and outlines

## When to Use

- Default choice for most Markdown documents
- When you need TOC generation
- For consistent formatting across projects
- When writing for web (GitHub, GitLab, etc.)

## When NOT to Use

- Academic papers (use `ieee`, `acm`, or `apa`)
- Minimal formatting needed (use `writing`)
- GitHub-specific formatting (use `github`)
- Quality checks only (use `quality`)

## Comparison with Other Presets

| Feature | standard | documentation | github | quality |
|---------|----------|---------------|--------|--------|
| TOC generation | ✅ | ✅ | ❌ | ❌ |
| List indentation | ❌ | ✅ | ✅ | ❌ |
| Heading hierarchy | ❌ | ✅ | ❌ | ❌ |
| Unwrapped code check | ❌ | ✅ | ❌ | ✅ |
| Blank lines limit | 1 | 1 | 1 | 1 |

## CLI Usage

```bash
# Use standard preset
markdown-formatter format document.md --preset standard

# Check mode
markdown-formatter format document.md --check --preset standard

# Batch format
markdown-formatter format **/*.md --preset standard
```

## Python API Usage

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset

engine = FormatEngine()
engine.register_all()

# Use standard preset
with open("document.md", "r") as f:
    content = f.read()

result = engine.format(content, **get_preset("standard"))

with open("document.md", "w") as f:
    f.write(result.formatted)
```

## Customizing the Preset

```python
# Extend standard preset
config = get_preset("standard")

# Customize TOC
config.update({
    "toc_title": "## 目录",
    "toc_style": "numbered",
    "toc_max_depth": 4
})

result = engine.format(content, **config)
```

## Tips

1. **TOC Generation**: Requires at least 3 headings by default
2. **Code Protection**: Code blocks are never modified
3. **List Markers**: All unified to `-` (can customize)
4. **Blank Lines**: Maximum 1 consecutive blank line

## Related Presets

- [documentation](./02_documentation.md) - More comprehensive for docs
- [github](./03_github.md) - Optimized for GitHub
- [quality](./04_quality.md) - Focus on quality checks
- [strict](./06_strict.md) - All formatting rules enabled
