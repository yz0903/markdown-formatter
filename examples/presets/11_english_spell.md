---
preset: english-spell
description: Enable English spelling check only
rules: 7
difficulty: intermediate
tags: [preset, spellcheck, spelling, english]
---

# English Spell Preset Example

## Preset Description

The `english-spell` preset enables English spelling check with basic quality rules. It's designed for English-only documentation.

## Enabled Rules

| Rule ID | Category | Description |
|---------|----------|-------------|
| trailing-spaces | whitespace | Remove trailing spaces |
| eof-newline | whitespace | Ensure file ends with newline |
| heading-space | heading | Ensure space after # |
| consecutive-blanks | whitespace | Limit blank lines to 1 |
| heading-depth | writing | Check max heading depth (4) |
| **english-spelling** | writing | **Check English spelling** |

## Configuration

```python
{
    "enabled_rules": [
        "trailing-spaces",
        "eof-newline",
        "heading-space",
        "consecutive-blanks",
        "heading-depth",
        "english-spelling"
    ],
    "enable_english_spell": True,
    "enable_chinese_spell": False,  # Disabled
    "spell_check_code_blocks": False,
    "spell_min_word_length": 3
}
```

## Example Errors Detected

```markdown
# Document with spelling errors

## Instalation Guide

The folowing steps describe the instalation process:

1. Downlod the packge
2. Exctract the files
3. Run the instalation script

The systm will automatcally configure the settings.

⚠️ Line 4: Possible spelling error: "Instalation" (Installation)
⚠️ Line 6: Possible spelling error: "folowing" (following)
⚠️ Line 6: Possible spelling error: "instalation" (installation)
⚠️ Line 8: Possible spelling error: "Downlod" (Download)
⚠️ Line 8: Possible spelling error: "packge" (package)
⚠️ Line 9: Possible spelling error: "Exctract" (Extract)
⚠️ Line 12: Possible spelling error: "systm" (system)
⚠️ Line 12: Possible spelling error: "automatcally" (automatically)
```

## Configuring Ignore Lists

```python
# Python API
result = engine.format(
    content,
    **get_preset("english-spell"),
    english_spell_ignore=[
        # Technical terms
        "async", "await", "iterator",
        # Brand names
        "GitHub", "GitLab", "Docker",
        # API terms
        "endpoint", "middleware"
    ]
)
```

```bash
# CLI
markdown-formatter format doc.md \
  --preset english-spell \
  --english-spell-ignore "repo,api,cli,docker"
```

## Use Cases

- **English-Only Documentation**: No Chinese content
- **Technical Writing**: API docs, tutorials
- **Blog Posts**: English articles
- **Academic Papers**: English journals
- **Books**: English-language books

## When to Use

- Writing in English only
- Need spelling validation
- Don't need Chinese spell check
- Focus on English content quality
- English-language publications

## Best Practices

1. **Build Custom Dict**: Create project-specific word lists
2. **Review First Pass**: Check initial output, add to ignore list
3. **Version Control**: Track ignore list in repo
4. **Team Consensus**: Agree on ignore list as team
5. **Domain Terms**: Include field-specific vocabulary

## Common Technical Terms to Ignore

```python
# Computing/Software
english_spell_ignore = [
    # Programming
    "async", "await", "callback", "deferred",
    # Web
    "endpoint", "middleware", "frontend", "backend",
    # Tools
    "github", "docker", "kubernetes", "jenkins",
    # Formats
    "json", "yaml", "xml", "csv",
    # Concepts
    "namespace", "interface", "polymorphism"
]
```

## False Positives

### Company/Product Names

```python
# These are real names, not errors
english_spell_ignore = [
    "PayPal", "YouTube", "JavaScript", "iPhone",
    "WordPress", "JetBrains", "OpenAI"
]
```

### Industry Jargon

```python
# Acceptable in context
english_spell_ignore = [
    "bandwidth", "latency", "throughput",
    "scalability", "microservices", "monorepo",
    "deployment", "continous", "integration"
]
```

## Related Presets

- [spellcheck](./10_spellcheck.md) - English + Chinese
- [quality](./04_quality.md) - Without spell checking
