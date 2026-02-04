# Whitespace Rules

Whitespace rules handle basic spacing issues in Markdown documents. These are fundamental rules that should be enabled in almost all presets.

## Overview

| Rule ID | Name | Type | Default |
|---------|------|------|---------|
| `trailing-spaces` | Trailing Spaces | Fix | ✅ Enabled |
| `eof-newline` | EOF Newline | Fix | ✅ Enabled |
| `consecutive-blanks` | Consecutive Blank Lines | Fix | ✅ Enabled |

All whitespace rules are **auto-fix** rules that modify content.

---

## Trailing Spaces

**Rule ID:** `trailing-spaces`

Remove trailing spaces and tabs from the end of lines.

### What it Checks

- Spaces at the end of lines
- Tabs at the end of lines
- Preserves content within code blocks

### Example

**Input:**
```markdown
# Title

Line with spaces at end.
Another line.

```python
code = "with    spaces    "
```
```

**Output:**
```markdown
# Title

Line with spaces at end.
Another line.

```python
code = "with    spaces    "
```
```

### Configuration

No specific configuration options. Uses `max_consecutive_blank_lines` from general options.

### Related

- [Code Rules](./code.md) - Code block protection
- [Example: `01_trailing_spaces.md`](../../examples/basic/01_trailing_spaces.md)

---

## EOF Newline

**Rule ID:** `eof-newline`

Ensure files end with exactly one newline character.

### What it Checks

- Files that don't end with a newline
- Files that end with multiple newlines
- Empty files (will be normalized to a single newline)

### Example

**Input:**
```markdown
# Title

Content without newline at end```

**Output:**
```markdown
# Title

Content without newline at end
```

### Why This Matters

- POSIX standard requires files to end with newlines
- Git and version tools work better with proper newlines
- Many command-line tools expect trailing newlines
- Prevents issues when concatenating files

### Configuration

No specific configuration options.

### Related

- [Example: `02_eof_newline.md`](../../examples/basic/02_eof_newline.md)

---

## Consecutive Blank Lines

**Rule ID:** `consecutive-blanks`

Limit consecutive blank lines to a configurable maximum (default: 1).

### What it Checks

- Multiple consecutive blank lines
- Blank lines with only whitespace
- Preserves content within code blocks

### Example

**Input:**
```markdown
# Section 1



Content here.



# Section 2
```

**Output:**
```markdown
# Section 1

Content here.

# Section 2
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    max_consecutive_blank_lines=2  # Allow up to 2 blank lines
)
```

**Option:** `max_consecutive_blank_lines`
- **Type:** `int`
- **Default:** `1`
- **Description:** Maximum consecutive blank lines allowed

### Code Block Protection

This rule uses `CodeBlockProtector` to preserve blank lines within code blocks:

```markdown
Regular text gets normalized.

```python
def example():
    # This blank line is preserved
    x = 1
```

More regular text.
```

### Related

- [Code Block Protector](../internals/code-block-protector.md) - How code is protected
- [Example: `03_consecutive_blanks.md`](../../examples/basic/03_consecutive_blanks.md)

---

## Preset Usage

### Standard Preset

```bash
markdown-formatter format file.md --preset standard
```

Includes all whitespace rules:
- ✅ `trailing-spaces`
- ✅ `eof-newline`
- ✅ `consecutive-blanks`

### Minimal Preset

```bash
markdown-formatter format file.md --preset writing
```

Includes subset:
- ✅ `trailing-spaces`
- ✅ `eof-newline`

---

## Python API Usage

```python
from markdown_formatter import FormatEngine
from markdown_formatter.rules.whitespace import whitespace_rules

engine = FormatEngine()

# Register all whitespace rules
engine.register_all(whitespace_rules)

# Or register specific rules
from markdown_formatter.rules.whitespace import TrailingSpacesRule
engine.register(TrailingSpacesRule())

# Format content
result = engine.format(content)

# Check what was applied
print(f"Applied: {result.applied_rules}")
print(f"Changed lines: {len(result.changed_lines)}")
```

---

## Implementation Details

### Code Block Protection

All whitespace rules use `CodeBlockProtector` to avoid modifying code blocks:

```python
from markdown_formatter.utils.code_block import CodeBlockProtector

def fix(self, content: str, options: RuleOptions) -> str:
    protector = CodeBlockProtector()

    # Extract and protect code blocks
    processed = protector.extract(content)

    # Apply whitespace fixes
    processed = re.sub(r"[ \t]+$", "", processed)

    # Restore code blocks
    return protector.restore(processed)
```

### Execution Order

Whitespace rules execute in this order:

1. `trailing-spaces` - Clean line endings
2. `consecutive-blanks` - Normalize spacing
3. `eof-newline` - Ensure proper file ending

---

## Testing

```bash
# Test whitespace rules
pytest tests/test_rules/test_whitespace.py -v

# Test specific rule
pytest tests/test_rules/test_whitespace.py::test_trailing_spaces -v
```

---

## See Also

- [Rules Overview](./overview.md) - All rules
- [Code Rules](./code.md) - Code block handling
- [Architecture](../architecture/overview.md) - System design
