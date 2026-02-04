# Preset System Design

## Overview

The preset system provides pre-configured rule sets for common use cases. Presets are essentially configuration templates.

## Preset Structure

```mermaid
graph LR
    Preset --> RuleIDs
    Preset --> Options
    RuleIDs --> Rules
    Options --> Configuration

    style Preset fill:#e1f5ff
    style RuleIDs fill:#fff4e6
    style Options fill:#f3e5f5
```

## Preset Definition

```python
def _create_preset(
    enabled_rules: List[str],
    list_marker: Literal["-", "*", "+"] = "-",
    max_consecutive_blank_lines: int = 1,
    list_indent_size: int = 2,
    heading_blank_lines_before: int = 1,
    heading_blank_lines_after: int = 1,
    code_fence_style: Literal['```', '~~~'] = "```",
    max_heading_depth: int = 4,
    max_paragraph_chars: int = 800,
    figure_format: str = "Figure 1:",
    table_format: str = "Table 1:",
    citation_style: Literal["ieee", "acm", "apa"] = "ieee",
    toc_min_headings: int = 3,
    toc_max_depth: int = 3,
    toc_style: Literal["simple", "numbered"] = "simple",
    toc_title: str = "## Table of Contents",
    toc_position: Literal["start", "after-first-heading"] = "start",
    hierarchy_strict: bool = False,
) -> dict:
    """Helper to create a preset configuration."""
    return {
        "enabled_rules": enabled_rules,
        "list_marker": list_marker,
        "max_consecutive_blank_lines": max_consecutive_blank_lines,
        "list_indent_size": list_indent_size,
        "heading_blank_lines_before": heading_blank_lines_before,
        "heading_blank_lines_after": heading_blank_lines_after,
        "code_fence_style": code_fence_style,
        "max_heading_depth": max_heading_depth,
        "max_paragraph_chars": max_paragraph_chars,
        "figure_format": figure_format,
        "table_format": table_format,
        "citation_style": citation_style,
        "toc_min_headings": toc_min_headings,
        "toc_max_depth": toc_max_depth,
        "toc_style": toc_style,
        "toc_include_links": toc_include_links,
        "toc_title": toc_title,
        "toc_position": toc_position,
        "hierarchy_strict": hierarchy_strict,
    }
```

## Available Presets

```python
PRESETS = {
    "standard": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "consecutive-blanks",
            "heading-space",
            "heading-blank-lines",
            "heading-toc",
            "list-marker-style",
            "blockquote-space",
            "code-fence-style",
            "code-fence-spacing",
        ],
        toc_min_headings=3,
        toc_max_depth=3,
        toc_style="simple",
    ),

    "documentation": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "consecutive-blanks",
            "heading-space",
            "heading-blank-lines",
            "heading-hierarchy",  # Added
            "heading-toc",
            "list-marker-style",
            "list-indent",
            "blockquote-space",
            "code-fence-style",
            "code-fence-spacing",
            "unwrapped-code",    # Added
        ],
    ),

    "github": _create_preset(
        enabled_rules=[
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
        ],
        # No TOC for GitHub
    ),

    # ... more presets
}
```

## Preset Metadata

```python
PRESET_META = {
    "standard": {
        "label": "Standard",
        "description": "Balanced rules for most use cases with TOC generation",
        "rules_count": len(PRESETS["standard"]["enabled_rules"]),
    },
    "documentation": {
        "label": "Documentation",
        "description": "Full documentation preset with hierarchy validation and TOC",
        "rules_count": len(PRESETS["documentation"]["enabled_rules"]),
    },
    "github": {
        "label": "GitHub",
        "description": "GitHub Flavored Markdown style",
        "rules_count": len(PRESETS["github"]["enabled_rules"]),
    },
}
```

## Using Presets

### Getting a Preset

```python
from markdown_formatter.presets.definitions import get_preset, get_available_presets, PRESET_META

# List available presets
print(get_available_presets())
# ['standard', 'documentation', 'github', ...]

# Get a preset
config = get_preset("standard")

# View metadata
meta = PRESET_META["standard"]
print(f"{meta['label']}: {meta['description']}")
print(f"Rules: {meta['rules_count']}")
```

### Applying Preset

```python
engine = FormatEngine()
register_all_rules(engine)

# Use preset directly
result = engine.format(content, **get_preset("standard"))

# Or unpack
config = get_preset("ieee")
result = engine.format(
    content,
    enabled_rules=config["enabled_rules"],
    citation_style=config["citation_style"],
    figure_format=config["figure_format"]
)
```

## Creating Custom Presets

### Simple Custom Preset

```python
def my_custom_preset() -> dict:
    return {
        "enabled_rules": [
            "trailing-spaces",
            "eof-newline",
            "heading-space"
        ],
        "list_marker": "-",    # Standard options
        "max_consecutive_blank_lines": 1,
    }

# Use it
engine = FormatEngine()
register_all_rules(engine)
result = engine.format(content, **my_custom_preset())
```

### Extending Existing Preset

```python
from markdown_formatter.presets.definitions import get_preset

# Start with standard
config = get_preset("standard")

# Modify
config["enabled_rules"].append("heading-depth")
config["max_heading_depth"] = 3
config["toc_title"] = "## 📑 Contents"

# Use modified preset
result = engine.format(content, **config)
```

### Preset Factory

```python
class PresetFactory:
    """Factory for creating custom presets."""

    @staticmethod
    def create(
        name: str,
        description: str,
        rules: list[str],
        **options
    ) -> dict:
        """Create a new preset."""
        return {
            "name": name,
            "description": description,
            "enabled_rules": rules,
            **options
        }

    @classmethod
    def minimal(cls) -> dict:
        """Minimal preset with essential rules."""
        return cls.create(
            name="minimal",
            description="Minimal formatting",
            rules=[
                "trailing-spaces",
                "eof-newline"
            ]
        )

    @classmethod
    def strict(cls) -> dict:
        """Strict preset with all fix rules."""
        all_fix_rules = [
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
        ]
        return cls.create(
            name="strict",
            description="All fix rules enabled",
            rules=all_fix_rules
        )

# Usage
factory = PresetFactory()
custom = factory.create(
    name="blog-posts",
    description="For blog posts",
    rules=["trailing-spaces", "heading-space", "code-fence-style"],
    toc_style="simple",
    toc_title="## Contents"
)
```

## Preset Validation

### Validating Rule IDs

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

### Checking Preset Consistency

```python
def check_preset_consistency() -> dict:
    """Check preset for common issues."""
    issues = {}

    for name, preset in PRESETS.items():
        issues[name] = []

        # Check for duplicate rules
        rules = preset["enabled_rules"]
        if len(rules) != len(set(rules)):
            issues[name].append("Duplicate rule IDs")

        # Check for academic rules without citation style
        if "citation-format" in rules:
            if preset.get("citation_style") is None:
                issues[name].append("citation-format requires citation_style")

    return {k: v for k, v in issues.items() if v}
```

## Preset Inheritance

### Base Preset Concept

```python
# Define a base preset
BASE_PRESET = {
    "enabled_rules": [
        "trailing-spaces",
        "eof-newline",
        "heading-space"
    ],
    "list_marker": "-"
}

# Extend base preset
STANDARD_PRESET = {
    **BASE_PRESET,
    "enabled_rules": [
        *BASE_PRESET["enabled_rules"],
        "consecutive-blanks",
        "heading-blank-lines"
    ]
}
```

### Composition

```python
def compose_presets(*preset_names: str) -> dict:
    """Compose multiple presets."""

    merged = {
        "enabled_rules": [],
        "list_marker": "-",
        "max_consecutive_blank_lines": 1,
    }

    for name in preset_names:
        preset = get_preset(name)

        # Merge rules (union)
        rules_set = set(merged["enabled_rules"])
        rules_set.update(preset["enabled_rules"])
        merged["enabled_rules"] = list(rules_set)

        # Override options (later presets win)
        for key, value in preset.items():
            if key != "enabled_rules":
                merged[key] = value

    return merged

# Usage
# Combine quality + spellcheck
custom = compose_presets("quality", "english-spell")
```

## Preset Versioning

### Versioned Presets

```python
PRESETS_V1 = {
    "standard": {..."}
    "github": {..."}
}

PRESETS_V2 = {
    "standard": {..."},
    "github": {..."},
    "documentation": "{...}"  # New preset
}

PRESETS = PRESETS_V2  # Current version
```

### Migration

```python
def migrate_preset(v1_preset: dict) -> dict:
    """Migrate V1 preset to V2 format."""

    # Add new default option
    if "hierarchy_strict" not in v1_preset:
        v1_preset["hierarchy_strict"] = False

    return v1_preset
```

## See Also

- [Overview](overview.md) - System architecture
- [Engine](engine.md) - Core engine
- [Rule System](rule-system.md) - Rules
