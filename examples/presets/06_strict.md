---
preset: strict
description: All rules for technical docs
rules: 11
difficulty: advanced
tags: [preset, strict, technical]
---

# Strict Preset Example

## Preset Description

The `strict` preset enables all auto-fix formatting rules for maximum consistency. It's designed for technical documentation where uniform formatting is critical.

## Enabled Rules

| Rule ID | Category | Description |
|---------|----------|-------------|
| trailing-spaces | whitespace | Remove trailing spaces |
| eof-newline | whitespace | Ensure file ends with newline |
| consecutive-blanks | whitespace | Limit blank lines to 1 |
| heading-space | heading | Ensure space after # |
| heading-blank-lines | heading | Standardize blank lines around headings |
| list-marker-style | list | Unify list markers to `-` |
| list-indent | list | Standardize list indentation |
| blockquote-space | blockquote | Ensure space after > |
| code-fence-style | code | Unify code fence style |
| code-fence-spacing | code | Add blank lines around code blocks |
| **unwrapped-code** | code | **Detect code needing blocks** |

## Differences from Other Presets

| Feature | strict | standard | documentation | quality |
|---------|--------|----------|---------------|--------|
| All fix rules | ✅ | Most | Most | Minimal |
| List indentation | ✅ | ❌ | ✅ | ❌ |
| Unwrapped code check | ✅ | ❌ | ✅ | ✅ |
| Heading hierarchy | ❌ | ❌ | ✅ | ✅ |
| TOC generation | ❌ | ✅ | ✅ | ❌ |
| Quality checks | 1 | 0 | 2 | 3 |

## Configuration

```python
{
    "enabled_rules": [
        "trailing-spaces",
        "eof-newline",
        "consecutive-blanks",
        "heading-space",
        "heading-blank-lines",
        "list-marker-style",
        "list-indent",
        "blockquote-space",
        "code-fence-style",
        "code-fence-spacing",
        "unwrapped-code"
    ],
    "list_marker": "-",
    "list_indent_size": 2,
    "max_consecutive_blank_lines": 1,
    "code_fence_style": "```"
}
```

## Use Cases

- **Technical Documentation**: Software/hardware docs
- **API References**: Programming interfaces
- **Style Guides**: Enforce consistent style
- **Team Documentation**: Multi-author projects
- **Automated Formatting**: Pre-commit hooks, CI/CD

## When to Use

- Need maximum consistency
- Multi-author documentation
- Large documentation sets
- Automated formatting workflows
- Technical specifications

## Strict Mode Characteristics

### 1. Consistent Lists

All lists formatted identically:

```markdown
- Item one
  - Nested item
- Item two
```

### 2. Clean Whitespace

No trailing spaces, single blank lines:

```markdown
# Section

Content here.

## Subsection

More content.
```

### 3. Proper Code Blocks

All code in fenced blocks with spacing:

```markdown
Text before code.

```python
def example():
    pass
```

Text after code.
```

### 4. Standardized Headings

Consistent heading formatting:

```markdown
# Main Title

## Section Title

### Subsection
```

## Pre-commit Hook

```bash
# .git/hooks/pre-commit
#!/bin/bash
# Format all Markdown files with strict preset

markdown-formatter format **/*.md --preset strict

if [ $? -ne 0 ]; then
    echo "Formatting failed. Please review the changes."
    exit 1
fi

git add **/*.md
```

## CI/CD Pipeline

```yaml
# .github/workflows/format.yml
name: Format Check

on: [push, pull_request]

jobs:
  format:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2

      - name: Check formatting
        run: |
          markdown-formatter format **/*.md --check --preset strict

      - name: Auto-format
        if: github.event_name == 'push'
        run: |
          markdown-formatter format **/*.md --preset strict

      - name: Commit changes
        if: github.event_name == 'push'
        run: |
          git config --local user.email "action@github.com"
          git config --local user.name "GitHub Action"
          git commit -am "Auto-format Markdown [skip ci]"
          git push
```

## Team Workflow

### For Developers

```bash
# Format before committing
markdown-formatter format doc.md --preset strict

# Check if formatting is needed
markdown-formatter format doc.md --check --preset strict

# Format entire project
markdown-formatter format **/*.md --preset strict
```

### For Reviewers

Use `strict` preset to ensure:
- All contributors follow same style
- No personal formatting preferences
- Consistent review experience
- Easier maintenance

## Comparison Table

| Rule Category | strict | documentation | standard |
|---------------|--------|---------------|----------|
| Whitespace fixes | All | All | All |
| Heading fixes | Basic | Basic + TOC | Basic + TOC |
| List fixes | Full | Full | Markers only |
| Code fixes | Full + check | Full + check | Full |
| Check rules | 1 (unwrapped) | 2 (hierarchy, unwrapped) | 0 |

## When NOT to Use

- **Creative writing**: Use `writing` preset
- **Blog posts**: Use `standard` or `writing`
- **Quick notes**: Use `writing` preset
- **Academic papers**: Use `ieee`, `acm`, or `apa`

## Related Presets

- [documentation](./02_documentation.md) - Similar but with TOC and hierarchy
- [standard](./01_standard.md) - Less aggressive formatting
- [quality](./04_quality.md) - Focus on checks, not formatting
