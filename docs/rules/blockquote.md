# Blockquote Rules

Blockquote rules handle blockquote formatting.

## Overview

| Rule ID | Name | Type | Default |
|---------|------|------|---------|
| `blockquote-space` | Blockquote Space | Fix | ✅ Enabled |

---

## Blockquote Space

**Rule ID:** `blockquote-space`

Ensure a space exists after `>` in blockquotes.

### What it Checks

- Missing space after `>`: `>Quote` → `> Quote`
- Multiple `>` symbols: `>>Nested` → `>> Nested`

### Example

**Input:**
```markdown
>Blockquote without space
>>Nested without space

>Paragraph with space.
>>Nested quote with space.
```

**Output:**
```markdown
> Blockquote without space
>> Nested without space

> Paragraph with space.
>> Nested quote with space.
```

### Edge Cases

**Empty blockquotes:**
```markdown
>
> Line below empty
```
→ No change needed (space is already present after `>`)

**Code in blockquotes:**
```markdown
>```python
>code here
>```
```
→ No change (special case, preserved as-is)

### Configuration

No specific configuration options.

### Related

- [Example: `01_blockquote_space.md`](../../examples/blockquote/01_blockquote_space.md)

---

## Preset Usage

### Standard Preset

```bash
markdown-formatter format file.md --preset standard
```

Includes:
- ✅ `blockquote-space`

### All Fix Presets

Almost all presets include this rule since it's a basic formatting fix.

---

## Python API Usage

```python
from markdown_formatter import FormatEngine
from markdown_formatter.rules.blockquote import BlockquoteSpaceRule

engine = FormatEngine()

# Register the rule
engine.register(BlockquoteSpaceRule())

# Format content
result = engine.format(content)

# Check what was applied
print(f"Applied: {result.applied_rules}")
```

---

## Implementation Details

### Regex Pattern

```python
def fix(self, content: str, options: RuleOptions) -> str:
    lines = content.split("\n")
    result = []

    for line in lines:
        # Match > followed immediately by non-space character
        match = re.match(r"^(\s*>,)([^\s])", line)
        if match:
            # Add space after >
            result.append(f"{match.group(1)} {match.group(2)}")
        else:
            result.append(line)

    return "\n".join(result)
```

### Pattern Explanation

- `^(\s*>,)` - Start of line, optional whitespace, `>,`
- `([^\s])` - First non-whitespace character (what we want to preserve)

### Execution Order

This rule executes after code fence processing:

1. Code fence rules (normalize first)
2. `blockquote-space`

---

## Testing

```bash
# Test blockquote rules
pytest tests/test_rules/test_blockquote.py -v

# Test specific rule
pytest tests/test_rules/test_blockquote.py::test_blockquote_space -v
```

---

## See Also

- [Rules Overview](./overview.md) - All rules
- [Basic Examples](../../examples/basic/) - Basic formatting examples
