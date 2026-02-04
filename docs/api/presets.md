# Presets API

Reference for working with preset configurations.

## Overview

Presets are pre-configured rule sets for common use cases.

```python
from markdown_formatter.presets.definitions import (
    get_preset,
    get_available_presets,
    PRESETS,
    PRESET_META,
    register_all_rules,
)
```

## Available Presets

| Preset | Description | Rules |
|--------|-------------|-------|
| `standard` | Balanced rules for most use cases with TOC | 10 |
| `documentation` | Full documentation with hierarchy and TOC | 12 |
| `github` | GitHub Flavored Markdown style | 10 |
| `quality` | Writing quality checks with safe fixes | 7 |
| `writing` | Minimal rules for prose and articles | 4 |
| `strict` | All rules for technical docs | 10 |
| `ieee` | Academic preset for IEEE submissions | 18 |
| `acm` | Academic preset for ACM submissions | 18 |
| `apa` | Academic preset for APA style papers | 18 |
| `spellcheck` | Enable both English and Chinese spelling | 7 |
| `english-spell` | Enable English spelling check only | 7 |

## Using Presets

### Get a Preset

```python
from markdown_formatter.presets.definitions import get_preset

config = get_preset("standard")
print(config)
# {
#     'enabled_rules': ['trailing-spaces', 'eof-newline', ...],
#     'list_marker': '-',
#     'max_consecutive_blank_lines': 1,
#     ...
# }
```

### List Available Presets

```python
from markdown_formatter.presets.definitions import get_available_presets

presets = get_available_presets()
# ['standard', 'documentation', 'github', ...]
```

### Get Preset Metadata

```python
from markdown_formatter.presets.definitions import PRESET_META

meta = PRESET_META["standard"]
print(meta)
# {
#     'label': 'Standard',
#     'description': 'Balanced rules for most use cases with TOC generation',
#     'rules_count': 10
# }
```

### Format with Preset

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

engine = FormatEngine()
register_all_rules(engine)

config = get_preset("standard")
result = engine.format(content, **config)
```

## Preset Details

### Standard

```python
get_preset("standard")
```

**Use case:** General Markdown formatting

**Rules:**
- Trailing spaces
- EOF newline
- Consecutive blanks
- Heading space
- Heading blank lines
- TOC generation
- List marker style
- Blockquote space
- Code fence style
- Code fence spacing

**Options:**
- `toc_min_headings`: 3
- `toc_max_depth`: 3
- `toc_style`: "simple"
- `list_marker`: "-"

---

### Documentation

```python
get_preset("documentation")
```

**Use case:** Technical documentation

**Rules:** (all standard rules plus)
- Heading hierarchy validation
- List indentation
- Unwrapped code detection

**Options:**
- Same as standard
- Additional structure validation

---

### GitHub

```python
get_preset("github")
```

**Use case:** GitHub README, docs, issues

**Rules:**
- Basic formatting rules
- List indentation
- No TOC generation

**Options:**
- No TOC (GitHub generates its own)

---

### Quality

```python
get_preset("quality")
```

**Use case:** Writing quality checks

**Rules:**
- Trailing spaces
- EOF newline
- Heading space
- Consecutive blanks
- Heading depth check
- Long paragraph check
- Unwrapped code detection

**Usage:** Use with `--check` flag

---

### Writing

```python
get_preset("writing")
```

**Use case:** Blog posts, articles

**Rules:** (minimal set)
- Trailing spaces
- EOF newline
- Heading space

**Options:**
- `max_consecutive_blank_lines`: 2 (more lenient)

---

### Strict

```python
get_preset("strict")
```

**Use case:** Strict technical documentation

**Rules:**
- All whitespace rules
- Heading rules
- List rules (including indent)
- Blockquote rules
- Code rules
- Unwrapped code detection

**Options:**
- Consistent formatting

---

### IEEE

```python
get_preset("ieee")
```

**Use case:** IEEE academic papers

**Rules:**
- All formatting rules
- Heading numbering validation
- Figure/table caption validation
- Citation format (IEEE style)
- Reference list format
- Figure reference order
- Abstract validation
- Keywords validation

**Options:**
- `figure_format`: "Figure 1:"
- `table_format`: "Table 1:"
- `citation_style`: "ieee"
- `max_heading_depth`: 4
- `max_paragraph_chars`: 800

---

### ACM

```python
get_preset("acm")
```

**Use case:** ACM academic papers

**Rules:** (same as IEEE)

**Options:**
- `figure_format`: "Figure 1."
- `table_format`: "Table 1."
- `citation_style`: "acm"

---

### APA

```python
get_preset("apa")
```

**Use case:** APA style papers

**Rules:** (same as IEEE/ACM)

**Options:**
- `figure_format`: "Figure 1"
- `table_format`: "Table 1"
- `citation_style`: "apa"
- `max_paragraph_chars`: 600 (shorter for APA)

---

### Spellcheck

```python
get_preset("spellcheck")
```

**Use case:** Check both English and Chinese spelling

**Rules:**
- Basic formatting
- Heading depth check
- Long paragraph check
- English spelling
- Chinese spelling

**Options:**
- `enable_english_spell`: True
- `enable_chinese_spell`: True

**Note:** Requires `spellchecker` and `word-checker` packages.

---

### English Spell

```python
get_preset("english-spell")
```

**Use case:** Check English spelling only

**Rules:** (similar to spellcheck)

**Options:**
- `enable_english_spell`: True
- `enable_chinese_spell`: False

## Preset Configuration

### Preset Structure

```python
{
    # Rules to enable
    "enabled_rules": ["trailing-spaces", "eof-newline", ...],

    # Basic formatting
    "list_marker": "-",                      # List marker (-, *, +)
    "max_consecutive_blank_lines": 1,        # Max blank lines
    "list_indent_size": 2,                  # Spaces per indent
    "heading_blank_lines_before": 1,         # Blank lines before headings
    "heading_blank_lines_after": 1,          # Blank lines after headings
    "code_fence_style": "```",               # Fence style

    # Writing limits
    "max_heading_depth": 4,                  # Max heading depth
    "max_paragraph_chars": 800,              # Max paragraph length

    # Academic formatting
    "figure_format": "Figure 1:",            # Figure caption format
    "table_format": "Table 1:",              # Table caption format
    "citation_style": "ieee",                # Citation style

    # Spell checking
    "enable_english_spell": False,           # Enable English spell check
    "enable_chinese_spell": False,           # Enable Chinese spell check
    "english_spell_ignore": [],              # Words to ignore
    "chinese_spell_ignore": [],              # Words to ignore
    "english_custom_dict": None,             # Custom dict path
    "chinese_custom_dict": None,             # Custom dict path
    "spell_check_code_blocks": False,        # Check code blocks
    "spell_min_word_length": 3,              # Min word length

    # TOC options
    "toc_min_headings": 3,                   # Min headings for TOC
    "toc_max_depth": 3,                      # Max TOC depth
    "toc_style": "simple",                   # TOC style
    "toc_include_links": True,               # Include links
    "toc_title": "## Table of Contents",     # TOC section title
    "toc_position": "start",                 # TOC position
    "hierarchy_strict": False,               # Strict hierarchy
}
```

## Modifying Presets

### Override Specific Options

```python
from markdown_formatter.presets.definitions import get_preset

config = get_preset("standard")

# Modify options
config["list_marker"] = "*"
config["toc_max_depth"] = 4
config["toc_title"] = "## 📑 Contents"

# Use modified preset
result = engine.format(content, **config)
```

### Add/Remove Rules

```python
config = get_preset("standard")

# Add rules
config["enabled_rules"].append("heading-depth")

# Remove rules
config["enabled_rules"].remove("heading-toc")

# Use modified preset
result = engine.format(content, **config)
```

### Combine Presets

```python
from markdown_formatter.presets.definitions import get_preset

# Start with base
config = get_preset("quality")

# Add spell check options
config["enable_english_spell"] = True
config["enabled_rules"].append("english-spelling")

# Use combined preset
result = engine.format(content, **config)
```

## Creating Custom Presets

### Simple Custom Preset

```python
def my_custom_preset() -> dict:
    """Custom preset configuration."""
    return {
        "enabled_rules": [
            "trailing-spaces",
            "eof-newline",
            "heading-space",
        ],
        "list_marker": "-",
        "max_consecutive_blank_lines": 1,
    }

# Use it
engine = FormatEngine()
register_all_rules(engine)
result = engine.format(content, **my_custom_preset())
```

### Preset Factory

```python
class PresetFactory:
    """Factory for creating custom presets."""

    @staticmethod
    def create(name: str, rules: list, **options) -> dict:
        """Create a new preset."""
        return {
            "name": name,
            "enabled_rules": rules,
            **options
        }

# Usage
custom = PresetFactory.create(
    name="blog-posts",
    rules=["trailing-spaces", "heading-space", "code-fence-style"],
    toc_style="simple",
    toc_title="## Contents",
)
```

### Register Custom Preset

```python
from markdown_formatter.presets.definitions import PRESETS, PRESET_META

# Define preset
MY_PRESET = {
    "enabled_rules": ["trailing-spaces", "eof-newline"],
    "list_marker": "-",
    "max_consecutive_blank_lines": 1,
}

# Register
PRESETS["my-custom"] = MY_PRESET
PRESET_META["my-custom"] = {
    "label": "My Custom",
    "description": "My custom preset",
    "rules_count": len(MY_PRESET["enabled_rules"]),
}

# Now available
config = get_preset("my-custom")
```

## Registering Rules

### Register All Rules

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# All rules now available
rules = engine.get_rules()
```

### Register Specific Rules

```python
from markdown_formatter import FormatEngine
from markdown_formatter.rules.whitespace import whitespace_rules

engine = FormatEngine()

# Register only whitespace rules
for rule in whitespace_rules:
    engine.register(rule)
```

## Preset Validation

### Validate Rule IDs

```python
def validate_preset(preset: dict, available_rules: set) -> bool:
    """Validate that all rule IDs exist."""
    for rule_id in preset["enabled_rules"]:
        if rule_id not in available_rules:
            raise ValueError(f"Unknown rule: {rule_id}")
    return True

# Usage
available = {rule.id for rule in engine.get_rules()}
validate_preset(get_preset("standard"), available)
```

## See Also

- [Core API](./core.md) - FormatEngine and models
- [CLI Reference](./cli.md) - Command-line usage
- [Preset System](../architecture/preset-system.md) - Preset design
