---
preset: spellcheck
description: Enable both English and Chinese spelling checks
rules: 7
difficulty: intermediate
tags: [preset, spellcheck, spelling]
---

# Spellcheck Preset Example

## Preset Description

The `spellcheck` preset enables both English and Chinese spelling checks along with basic quality checks.

## Enabled Rules

| Rule ID | Category | Description |
|---------|----------|-------------|
| trailing-spaces | whitespace | Remove trailing spaces |
| eof-newline | whitespace | Ensure file ends with newline |
| heading-space | heading | Ensure space after # |
| consecutive-blanks | whitespace | Limit blank lines to 1 |
| heading-depth | writing | Check max heading depth (4) |
| **english-spelling** | writing | **Check English spelling** |
| **chinese-spelling** | writing | **Check Chinese spelling** |

## Configuration

```python
{
    "enabled_rules": [
        "trailing-spaces",
        "eof-newline",
        "heading-space",
        "consecutive-blanks",
        "heading-depth",
        "english-spelling",
        "chinese-spelling"
    ],
    "enable_english_spell": True,
    "enable_chinese_spell": True,
    "spell_check_code_blocks": False,
    "spell_min_word_length": 3
}
```

## English Spelling Check

### Detected Errors

```markdown
# Input
This is a sampl of text with misspellings.

The applicaton was succesful.

# Output warnings
⚠️ Line 2: Possible spelling error: "sampl" (did you mean "sample"?)
⚠️ Line 4: Possible spelling error: "applicaton" (did you mean "application"?)
⚠️ Line 4: Possible spelling error: "succesful" (did you mean "successful"?)
```

### Ignoring Words

```python
english_spell_ignore = [
    "repo",
    "api",
    "cli",
    "docker",
    "kubernetes"
]
```

## Chinese Spelling Check

### Detected Errors

```markdown
# Input
请注薏：系统需要重新启动。

# Output warning
⚠️ Line 2: 可能的错别字: "注薏" (是否应为 "注意"?)
```

### Ignoring Words

```python
chinese_spell_ignore = [
    "帐号",
    "云端",
    "并发"
]
```

## Use Cases

- **Multilingual Docs**: Documents with English and Chinese
- **Technical Documentation**: API docs with tech terms
- **Academic Papers**: Bilingual research papers
- **Blog Posts**: International audience blogs
- **Quality Assurance**: Pre-publication checks

## When to Use

- Writing in both English and Chinese
- Need spelling validation
- Technical documentation with jargon
- Content with proper nouns/brands
- Quality-focused workflows

## Best Practices

1. **Configure Ignore Lists**: Add domain-specific terms
2. **Code Blocks**: Default is to NOT check code blocks
3. **Review Warnings**: Spell check produces false positives
4. **Custom Dicts**: Use for specialized vocabularies

## CI/CD Integration

```yaml
# .github/workflows/spellcheck.yml
name: Spell Check

on: [push, pull_request]

jobs:
  spellcheck:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Check spelling
        run: |
          markdown-formatter format **/*.md --check --preset spellcheck
```

## Common False Positives

### Technical Terms

```python
# Add to ignore list
english_spell_ignore = [
    # Programming terms
    "async", "await", "defer",
    # Framework names
    "react", "vue", "angular",
    # Libraries
    "numpy", "pandas", "tensorflow"
]
```

### Brand Names

```python
english_spell_ignore = [
    "GitHub", "GitLab", "Bitbucket",
    "Docker", "Kubernetes", "Jenkins",
    "AWS", "Azure", "GCP"
]
```

## Related Presets

- [english-spell](./11_english_spell.md) - English only
- [quality](./04_quality.md) - Quality without spelling
