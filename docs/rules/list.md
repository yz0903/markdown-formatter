# List Rules

List rules standardize list formatting and indentation.

## Overview

| Rule ID | Name | Type | Default |
|---------|------|------|---------|
| `list-marker-style` | List Marker Style | Fix | ✅ Enabled |
| `list-indent` | List Indent | Fix | ❌ Disabled |

---

## List Marker Style

**Rule ID:** `list-marker-style`

Unify unordered list markers to a consistent style.

### What it Checks

- Converts `*` markers to target style
- Converts `+` markers to target style
- Preserves ordered lists (1., 2., etc.)
- Respects code blocks

### Example

**Input (using default `-` style):**
```markdown
* Item 1
+ Item 2
- Item 3
```

**Output:**
```markdown
- Item 1
- Item 2
- Item 3
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    list_marker="*"  # Use * as the marker
)
```

**Option:** `list_marker`
- **Type:** `"-"` | `"*"` | `"+"`
- **Default:** `"-"`
- **Description:** Unordered list marker style

### Marker Styles

**Hyphen (`-`) - Default:**
```markdown
- First item
- Second item
```

**Asterisk (`*`):**
```markdown
* First item
* Second item
```

**Plus (`+`):**
```markdown
+ First item
+ Second item
```

### Code Block Protection

Markers inside code blocks are preserved:

```markdown
Regular list:
- Item

```python
# This is not affected
items = ["*", "+", "-"]
```

More items:
- Another item
```

### Related

- [Example: `01_list_marker_style.md`](../../examples/list/01_list_marker_style.md)
- [Example: `03_nested_lists.md`](../../examples/list/03_nested_lists.md)

---

## List Indent

**Rule ID:** `list-indent`

Standardize list indentation to a consistent size.

### What it Checks

- Indentation size for nested lists
- Maintains list structure
- Handles mixed ordered/unordered lists

### Example

**Input (inconsistent indentation):**
```markdown
- Item 1
  - Nested 1
    - Deep nested
  - Nested 2
- Item 2
```

**Output (with `list_indent_size=2`):**
```markdown
- Item 1
  - Nested 1
    - Deep nested
  - Nested 2
- Item 2
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    list_indent_size=4  # Use 4 spaces per indent level
)
```

**Option:** `list_indent_size`
- **Type:** `int`
- **Default:** `2`
- **Description:** Spaces per indent level

### Indentation Sizes

**2 spaces (default):**
```markdown
- Level 1
  - Level 2
    - Level 3
```

**4 spaces:**
```markdown
- Level 1
    - Level 2
        - Level 3
```

### Nested List Handling

**Mixed ordered/unordered:**
```markdown
1. First item
   - Sub-item a
   - Sub-item b
2. Second item
   - Sub-item c
```

**Deep nesting:**
```markdown
- Level 1
  - Level 2
    - Level 3
      - Level 4
```

### Why Disabled by Default?

This rule is more aggressive and can change document structure significantly. It's disabled by default but available in the `documentation` and `strict` presets.

### Related

- [Example: `02_list_indent.md`](../../examples/list/02_list_indent.md)
- [Example: `04_mixed_lists.md`](../../examples/list/04_mixed_lists.md)

---

## Preset Usage

### Standard Preset

```bash
markdown-formatter format file.md --preset standard
```

Includes:
- ✅ `list-marker-style` (with default `-` marker)

### Documentation Preset

```bash
markdown-formatter format docs.md --preset documentation
```

Includes:
- ✅ `list-marker-style`
- ✅ `list-indent`

### Custom Marker

```bash
# Use asterisk marker
markdown-formatter format file.md --list-marker "*"
```

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    list_marker="*",  # Use * marker
    list_indent_size=2,
)
```

---

## Python API Usage

```python
from markdown_formatter import FormatEngine
from markdown_formatter.rules.list import list_rules

engine = FormatEngine()

# Register all list rules
engine.register_all(list_rules)

# Or register specific rules
from markdown_formatter.rules.list import ListMarkerStyleRule
engine.register(ListMarkerStyleRule())

# Format with custom marker
result = engine.format(
    content,
    list_marker="*",
    list_indent_size=2,
)

# Check what was applied
print(f"Applied: {result.applied_rules}")
print(f"Changed lines: {result.changed_lines}")
```

---

## Implementation Details

### Code Block Detection

List rules detect code blocks to avoid modifying them:

```python
def fix(self, content: str, options: RuleOptions) -> str:
    lines = content.split("\n")
    result = []
    in_code_block = False
    code_fence = None

    for line in lines:
        # Check for code fence
        fence_match = re.match(r"^(```|~~~)", line)
        if fence_match:
            if not in_code_block:
                in_code_block = True
                code_fence = fence_match.group(1)
            elif code_fence == fence_match.group(1):
                in_code_block = False
                code_fence = None
            result.append(line)
            continue

        # Skip if inside code block
        if in_code_block:
            result.append(line)
            continue

        # Process list items...
```

### List Nesting Detection

The `list-indent` rule tracks nesting depth:

```python
list_stack = []  # Track indentation levels

for line in lines:
    list_match = re.match(r"^(\s*)([-*+])\s", line)
    if list_match:
        current_indent = len(list_match.group(1))

        # Determine nesting level
        while list_stack and list_stack[-1] > current_indent:
            list_stack.pop()

        if not list_stack or list_stack[-1] < current_indent:
            list_stack.append(current_indent)

        level = len(list_stack) - 1
        new_indent = " " * (level * indent_size)
```

### Execution Order

List rules execute in this order:

1. `list-marker-style` - Normalize markers
2. `list-indent` - Fix indentation

---

## Testing

```bash
# Test list rules
pytest tests/test_rules/test_list.py -v

# Test specific rule
pytest tests/test_rules/test_list.py::test_list_marker_style -v

# Test indentation
pytest tests/test_rules/test_list.py::test_list_indent -v
```

---

## Best Practices

### Choosing a Marker Style

- **Hyphen (`-`)**: Most common, works everywhere
- **Asterisk (`*`)**: Common in GitHub, bold text uses `**text**`
- **Plus (`+`)**: Less common, avoid if using `+` for other purposes

### Indentation Size

- **2 spaces**: Most common, readable
- **4 spaces**: For deeper nesting needs
- Avoid tabs (not supported by this rule)

### Mixed Lists

When mixing ordered and unordered lists, be consistent with indentation:

```markdown
1. First step
   - Sub-step a
   - Sub-step b
2. Second step
   - Sub-step c
```

---

## See Also

- [Rules Overview](./overview.md) - All rules
- [Code Rules](./code.md) - Code block handling
- [Architecture](../architecture/overview.md) - System design
