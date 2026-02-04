---
preset: quality
description: Writing-quality checks with safe fixes
rules: 7
difficulty: intermediate
tags: [preset, quality, checks]
---

# Quality Preset Example

## Preset Description

The `quality` preset focuses on detecting writing quality issues with minimal, safe automatic fixes. It's designed to check your document without making invasive changes.

## Enabled Rules

| Rule ID | Category | Type | Description |
|---------|----------|------|-------------|
| trailing-spaces | whitespace | fix | Remove trailing spaces |
| eof-newline | whitespace | fix | Ensure file ends with newline |
| heading-space | heading | fix | Ensure space after # |
| consecutive-blanks | whitespace | fix | Limit blank lines to 1 |
| **heading-depth** | writing | **check** | **Check max heading depth (4)** |
| **long-paragraph** | writing | **check** | **Check paragraph length (800 chars)** |
| **unwrapped-code** | code | **check** | **Detect code needing blocks** |

## Rules Breakdown

### Auto-fix Rules (4)

Safe, non-controversial fixes:
- Remove trailing spaces
- Ensure proper file ending
- Fix heading spacing
- Clean up excessive blank lines

### Check Rules (3)

Quality checks that require review:
- **heading-depth**: Warns if headings are too deep (> 4 levels)
- **long-paragraph**: Flags long paragraphs (> 800 chars)
- **unwrapped-code**: Detects code that should be in code blocks

## Input Example

```markdown
# Document Title

This is a very long paragraph that exceeds the recommended character limit. It contains a lot of text and goes on and on without breaking into smaller sections. When paragraphs are this long, they become difficult to read, especially on the web or in technical documentation where readers often scan rather than read word-for-word. This paragraph continues to add more content to ensure it surpasses the 800 character limit, which will trigger the long-paragraph warning from the quality preset. It's important to break long content into smaller, more digestible chunks for better readability and user experience. The quality preset will flag this as an issue that should be addressed by splitting it into multiple shorter paragraphs.

## Deep Section

### Sub Section

#### Very Deep Section

##### Too Deep Section

```python
code here
```

Command: npm install package
```

## Check Results

```
⚠️ Line 3: Paragraph too long (890 chars, max: 800)
⚠️ Line 12: Heading depth exceeds maximum (5 > 4)
⚠️ Line 20: Possible unwrapped command
```

## Configuration

```python
{
    "enabled_rules": [
        "trailing-spaces",
        "eof-newline",
        "heading-space",
        "consecutive-blanks",
        "heading-depth",
        "long-paragraph",
        "unwrapped-code"
    ],
    "max_heading_depth": 4,
    "max_paragraph_chars": 800
}
```

## Use Cases

- **Content Review**: Before publishing documentation
- **Quality Gates**: CI/CD quality checks
- **Technical Writing**: Ensuring readability
- **Blog Posts**: Checking post quality
- **Documentation Audits**: Reviewing existing docs

## When to Use

- Want quality checks without invasive formatting
- Reviewing content before publication
- Setting up CI quality gates
- Checking readability of technical writing
- Minimal changes wanted

## When NOT to Use

- Need comprehensive formatting (use `standard` or `documentation`)
- Academic papers (use `ieee`, `acm`, or `apa`)
- Only fixing formatting issues (use `writing`)

## Best Practices

1. **Review Warnings**: Check each warning manually
2. **Context Matters**: Not all long paragraphs need splitting
3. **Use in CI**: Perfect for pre-commit checks
4. **Combine with Review**: Use human judgment for check warnings

## CI/CD Integration

```yaml
# .github/workflows/quality.yml
name: Documentation Quality Check

on: [push, pull_request]

jobs:
  quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Check Markdown Quality
        run: |
          markdown-formatter format **/*.md --check --preset quality
```

## Related Presets

- [standard](./01_standard.md) - More comprehensive formatting
- [writing](./05_writing.md) - Minimal rules for prose
- [spellcheck](./10_spellcheck.md) - Adds spelling checks
