---
preset: writing
description: Minimal rules for prose and articles
rules: 3
difficulty: basic
tags: [preset, writing, minimal]
---

# Writing Preset Example

## Preset Description

The `writing` preset provides minimal, non-intrusive formatting for prose, articles, and creative writing. It focuses on the absolute essentials while preserving the author's style.

## Enabled Rules

| Rule ID | Category | Description |
|---------|----------|-------------|
| trailing-spaces | whitespace | Remove trailing spaces |
| eof-newline | whitespace | Ensure file ends with newline |
| heading-space | heading | Ensure space after # |

## What's NOT Included

| Rule | Reason |
|------|--------|
| consecutive-blanks | Writers may use extra space for pacing |
| heading-blank-lines | Artistic choice for visual separation |
| list-marker-style | Different markers for different list types |
| list-indent | Writers may use custom indentation |
| heading-toc | Creative works don't need TOC |
| heading-hierarchy | Non-standard heading structure is OK |

## Configuration

```python
{
    "enabled_rules": [
        "trailing-spaces",
        "eof-newline",
        "heading-space"
    ],
    "max_consecutive_blank_lines": 2,  # More lenient
    "heading_blank_lines_before": 0,    # Minimal
    "heading_blank_lines_after": 0      # Minimal
}
```

## Input Example

```markdown
# The Art of Writing

Writing is an art form.



It requires patience, practice, and passion.


## The Creative Process

### Inspiration

* Dreams
* Nature
* Conversations

+ Ideas from books
+ Personal experiences

- Daily life
- Random thoughts



The flow of creativity cannot be constrained by rigid formatting rules.

```python
# Writers shouldn't worry about code blocks in prose
def write():
    return "artistic expression"
```

End of article```

## Output Example

```markdown
# The Art of Writing

Writing is an art form.


It requires patience, practice, and passion.


## The Creative Process

### Inspiration

* Dreams
* Nature
* Conversations

+ Ideas from books
+ Personal experiences

- Daily life
- Random thoughts



The flow of creativity cannot be constrained by rigid formatting rules.

```python
# Writers shouldn't worry about code blocks in prose
def write():
    return "artistic expression"
```

End of article
```

## Use Cases

- **Blog Posts**: Articles and essays
- **Creative Writing**: Stories and narratives
- **Personal Notes**: Journals and diaries
- **Literary Works**: Poetry and prose
- **Newsletters**: Email newsletters
- **Essays**: Academic and personal essays

## When to Use

- Writing prose or creative content
- Want minimal formatting interference
- Preserving author's style is important
- Non-technical content
- Blogging and journalism

## When NOT to Use

- Technical documentation (use `documentation`)
- Academic papers (use `ieee`/`acm`/`apa`)
- API docs (use `github` or `documentation`)
- Need structure validation (use `quality`)

## Philosophy

The `writing` preset follows the principle of **minimal intervention**:

1. **Preserve Voice**: Keep the author's unique style
2. **Fix Only Errors**: Correct clear mistakes only
3. **Allow Variation**: Different formatting for different effects
4. **Respect Intent**: Assume the writer made deliberate choices

## Comparison with Other Presets

| Feature | writing | standard | documentation |
|---------|---------|----------|---------------|
| Trailing spaces | ✅ | ✅ | ✅ |
| EOF newline | ✅ | ✅ | ✅ |
| Heading space | ✅ | ✅ | ✅ |
| Blank lines limit | 2 | 1 | 1 |
| TOC generation | ❌ | ✅ | ✅ |
| List formatting | ❌ | ✅ | ✅ |
| Hierarchy check | ❌ | ❌ | ✅ |

## Example: Blog Post

```markdown
# Finding Peace in Nature

A journey into the wilderness changed my perspective.



## The Mountains

Standing at the base of towering peaks, I felt small but connected.

### First Morning

The sunrise painted the sky in colors I had never seen before.

* Pink clouds
* Golden light
* Blue shadows

This moment would stay with me forever.

## The River

Following the river's path led to unexpected discoveries.

## Conclusion

Nature teaches us patience, beauty, and humility.
```

The formatting above is preserved exactly as the writer intended.

## Related Presets

- [standard](./01_standard.md) - More structured formatting
- [quality](./04_quality.md) - Quality checks without heavy formatting
- [spellcheck](./10_spellcheck.md) - Add spelling to writing preset
