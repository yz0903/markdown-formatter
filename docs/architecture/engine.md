# FormatEngine Design

## Overview

`FormatEngine` is the core orchestrator that manages rule registration and executes formatting operations.

## Architecture

```mermaid
classDiagram
    class FormatEngine {
        -_rules: List
        -_default_options: RuleOptions
        +register()
        +register_all()
        +format()
        +get_rules()
        +get_rule()
        +get_rules_by_category()
    }

    class BaseRule {
        <<interface>>
        +id: str
        +name: str
        +category: RuleCategory
        +fix()
        +lint()
    }

    class RuleOptions {
        +list_marker: str
        +max_consecutive_blank_lines: int
        +heading_blank_lines_before: int
        +heading_blank_lines_after: int
        +code_fence_style: str
    }

    FormatEngine --> BaseRule
    FormatEngine --> RuleOptions
```

## Core Methods

### Initialization

```python
from markdown_formatter import FormatEngine

# Create empty engine
engine = FormatEngine()

# Engine starts with no rules
print(len(engine.get_rules()))  # 0
```

### Rule Registration

```python
from markdown_formatter.rules.whitespace import TrailingSpacesRule

# Register single rule
engine.register(TrailingSpacesRule())

# Register multiple rules
from markdown_formatter.rules import whitespace, heading
engine.register_all(whitespace.whitespace_rules + heading.heading_rules)

# Using preset helper
from markdown_formatter.presets.definitions import register_all_rules
register_all_rules(engine)  # Register all 23 rules
```

### Format Execution

```python
# Basic formatting
result = engine.format(content)

# With preset
from markdown_formatter.presets.definitions import get_preset
result = engine.format(content, **get_preset("standard"))

# Custom options
result = engine.format(
    content,
    enabled_rules=["trailing-spaces", "heading-space"],
    list_marker="*"
)
```

## Execution Flow

```mermaid
flowchart TD
    A[Input Content] --> B{Code Block Protection}
    B --> C[Protected Content]
    C --> D[Rule 1: code-fence-style]
    D --> E[Rule 2: code-fence-spacing]
    E --> F[Rule 3: trailing-spaces]
    F --> G[... More Rules ...]
    G --> H[Rule N: lint checks]
    H --> I[Restore Code Blocks]
    I --> J[FormatResult]

    style D fill:#e1f5ff
    style I fill:#ffe1f5
```

### Step 1: Code Block Protection

```python
from markdown_formatter.utils.code_block import protect_code_blocks

# Before formatting, protect code blocks
protected_content, blocks = protect_code_blocks(content)

# content: "Text before\n```python\ncode\n```\nText after"
# protected_content: "Text before\n__CODE_BLOCK_0__\nText after"
# blocks: [(0, "```python\ncode\n```")]
```

### Step 2: Rule Execution

```python
# Rules execute in specific order
EXECUTION_ORDER = [
    "code-fence-style",      # 1. Normalize code fences first
    "code-fence-spacing",    # 2. Then add spacing
    "trailing-spaces",       # 3. Clean whitespace
    "heading-space",         # 4. Fix headings
    # ... etc
]

for rule_id in EXECUTION_ORDER:
    rule = engine.get_rule(rule_id)
    if rule and rule_id in enabled_rules:
        protected_content = rule.fix(protected_content, options)
```

### Step 3: Lint Phase

```python
# All rules can lint (check for issues)
lint_results = []
changed_lines_set = set(result.changed_lines)

for rule in engine.get_rules():
    if rule.id in enabled_rules:
        issues = rule.lint(
            protected_content,
            options,
            changed_lines_set
        )
        lint_results.extend(issues)
```

### Step 4: Restore Code Blocks

```python
from markdown_formatter.utils.code_block import restore_code_blocks

final_content = restore_code_blocks(protected_content, blocks)
```

## Rule Discovery

### Getting All Rules

```python
all_rules = engine.get_rules()
for rule in all_rules:
    print(f"{rule.id}: {rule.name} ({rule.category})")
```

### Getting by Category

```python
from markdown_formatter.core.models import RuleCategory

heading_rules = engine.get_rules_by_category(RuleCategory.HEADING)
code_rules = engine.get_rules_by_category(RuleCategory.CODE)
```

### Getting Specific Rule

```python
rule = engine.get_rule("trailing-spaces")
if rule:
    print(f"Found: {rule.name}")
else:
    print("Not found")
```

## Options Management

### Default Options

```python
# Get default options
defaults = engine.get_default_options()
print(defaults.list_marker)  # "-"
print(defaults.max_consecutive_blank_lines)  # 1
```

### Setting Defaults

```python
# Set default options for all future operations
engine.set_default_options(
    list_marker="*",
    max_consecutive_blank_lines=2
)
```

### Runtime Options

```python
# Options can be overridden per format() call
result1 = engine.format(content, list_marker="-")
result2 = engine.format(content, list_marker="*")
```

## State Management

### Engine is Stateless

```python
# Engine doesn't modify state during format()
result = engine.format(content)

# Engine is ready for next call
result2 = engine.format(other_content)
```

### Rules Keep State

```python
# Some rules may have internal state
class MyRule(BaseRule):
    def __init__(self):
        self._cache = {}

    def fix(self, content, options):
        # Use internal cache
        pass
```

## Performance Considerations

### Rule Order Optimization

```python
# Rules execute in optimized order
# This minimizes multiple passes

# Good: Rules build on each other
execution_order = [
    "code-fence-style",      # 1. Normalize
    "code-fence-spacing",    # 2. Add spacing (needs normalized)
    "trailing-spaces",       # 3. Clean up
]
```

### Single Pass

```python
# Each rule executes once
# Content is passed through all rules in order

# Not:
for rule in rules:
    content = rule.fix(content)  # Multiple passes

# Is:
protected = protect(content)
for rule in rules:
    protected = rule.fix(protected)  # Single pass through all rules
```

## Extension Points

### Custom Engine

```python
from markdown_formatter import FormatEngine

class LoggingEngine(FormatEngine):
    def format(self, content, **options):
        print(f"Formatting {len(content)} characters...")
        result = super().format(content, **options)
        print(f"Applied {len(result.applied_rules)} rules")
        return result

# Use custom engine
engine = LoggingEngine()
register_all_rules(engine)
result = engine.format(content)
```

### Engine Decorator

```python
def timing_decorator(engine_class):
    """Add timing to format() method."""
    class TimedEngine(engine_class):
        def format(self, content, **options):
            import time
            start = time.time()
            result = super().format(content, **options)
            elapsed = time.time() - start
            print(f"Formatting took {elapsed:.3f}s")
            return result
    return TimedEngine

@timing_decorator
class TimedFormatEngine(FormatEngine):
    pass
```

## See Also

- [Rule System](rule-system.md)
- [Preset System](preset-system.md)
- [Data Flow](data-flow.md)
