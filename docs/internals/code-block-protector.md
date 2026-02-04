# Code Block Protector

Internal implementation of code block protection mechanism.

## Overview

The `CodeBlockProtector` protects code blocks from being modified by formatting rules. This is essential because code blocks should preserve their exact formatting, including whitespace and special characters.

## Purpose

Without code block protection:

```markdown
Text before.

```python
def hello():
    print("Hello")    # Trailing space here
```

Text after.
```

Running trailing-spaces rule would incorrectly remove spaces inside the code block.

With code block protection:

1. Code blocks are extracted and replaced with placeholders
2. Formatting rules process non-code content
3. Code blocks are restored unchanged

## Implementation

### Location

```python
# markdown_formatter/utils/code_block.py
```

### Class Definition

```python
class CodeBlockProtector:
    """Protect code blocks from modification."""

    def extract(self, content: str) -> str:
        """Extract code blocks and replace with placeholders.

        Args:
            content: Input markdown content

        Returns:
            Content with code blocks replaced by placeholders
        """
        self._blocks = []
        self._block_map = {}  # placeholder -> original

        # Implementation...
        return protected_content

    def restore(self, protected_content: str) -> str:
        """Restore code blocks from placeholders.

        Args:
            protected_content: Content with placeholders

        Returns:
            Original content with code blocks restored
        """
        # Implementation...
        return original_content
```

## Algorithm

### Detection

Code blocks are detected using regex:

```python
# Pattern matches:
# ```python
# content
# ```

FENCE_PATTERN = re.compile(r"^(```|~~~)(\w*)\n(.*?)\n\1", re.MULTILINE | re.DOTALL)
```

### Protection Process

1. **Extract**: Find all code fences
2. **Store**: Save in list with metadata
3. **Replace**: Replace with placeholder: `__CODE_BLOCK_0__`

```python
# Example
original = """Text before.

```python
code here
```

Text after."""

# After extract
protected = """Text before.

__CODE_BLOCK_0__

Text after."""

# Blocks stored:
blocks = [
    {
        "index": 0,
        "fence": "```",
        "lang": "python",
        "content": "code here\n",
        "placeholder": "__CODE_BLOCK_0__"
    }
]
```

### Restoration

Replace placeholders with original content:

```python
for block in reversed(blocks):  # Reverse to handle correctly
    placeholder = block["placeholder"]
    original = block["fence"] + block["lang"] + "\n" + block["content"] + block["fence"]
    content = content.replace(placeholder, original, 1)
```

## Usage in Rules

### Basic Protection

```python
from markdown_formatter.utils.code_block import CodeBlockProtector

class MyRule(BaseRule):
    def fix(self, content: str, options: RuleOptions) -> str:
        protector = CodeBlockProtector()

        # Protect code blocks
        processed = protector.extract(content)

        # Apply fixes (won't affect code)
        processed = re.sub(r"[ \t]+$", "", processed)

        # Restore code blocks
        return protector.restore(processed)
```

### Advanced Protection

```python
def fix(self, content: str, options: RuleOptions) -> str:
    protector = CodeBlockProtector()

    # Extract blocks
    processed = protector.extract(content)

    # Get block info
    blocks = protector.get_blocks()

    # Apply fixes
    processed = self._apply_fixes(processed)

    # Restore
    return protector.restore(processed)
```

## Edge Cases

### Nested Fences

Code blocks inside HTML:

```markdown
<div>
```python
code
```
</div>
```

**Current behavior:** Detected as code block

**Limitation:** HTML with backticks may be misidentified

---

### Indented Code

```markdown
    Indented code block (4 spaces)
```

**Current behavior:** Not protected (only fence style)

**Note:** Consider using fenced code blocks for better protection

---

### Inline Code

Inline code is NOT affected:

```markdown
This is `inline code` here.
```

Protection only applies to fenced blocks.

---

### Empty Code Blocks

```markdown
```

```

**Current behavior:** Protected (preserved as-is)

---

## Performance

### Complexity

- **Extraction:** O(n) where n = content length
- **Restoration:** O(b) where b = number of blocks
- **Memory:** O(c) where c = total code content

### Optimization

- Pre-compile regex patterns
- Single pass extraction
- Efficient string replacement

```python
# Pre-compiled pattern
FENCE_PATTERN = re.compile(r"^(```|~~~)(.*?)\n", re.MULTILINE)
```

## Testing

### Unit Tests

```python
def test_extract_and_restore():
    """Test that extraction and restoration are lossless."""
    protector = CodeBlockProtector()

    original = "Text\n\n```python\ncode\n```\n\nMore text"

    # Extract
    protected = protector.extract(original)

    # Verify placeholder present
    assert "__CODE_BLOCK_0__" in protected
    assert "```python" not in protected

    # Restore
    restored = protector.restore(protected)

    # Verify lossless
    assert restored == original
```

### Edge Case Tests

```python
def test_multiple_blocks():
    """Test protection with multiple code blocks."""
    protector = CodeBlockProtector()

    original = "```py\na\n```\n\n```js\nb\n```"

    protected = protector.extract(original)
    restored = protector.restore(protected)

    assert restored == original

def test_nested_backticks():
    """Test handling of nested backticks."""
    protector = CodeBlockProtector()

    original = "Text with `backticks` and ```python\ncode\n```"

    protected = protector.extract(original)
    restored = protector.restore(protected)

    assert restored == original
```

## Integration with Rules

### Rules That Use Protection

- `trailing-spaces` - Whitespace rules
- `consecutive-blanks` - Whitespace rules
- `heading-space` - Heading rules
- `list-marker-style` - List rules
- And more...

### Rules That Don't Need Protection

- `code-fence-style` - Operates on fences directly
- `heading-hierarchy` - Only reads content
- `heading-depth` - Only reads content

## Data Structures

### CodeBlock Class

```python
@dataclass
class CodeBlock:
    """Represents a protected code block."""

    index: int              # Sequential index
    start: int              # Start position in content
    end: int                # End position in content
    marker: str             # ``` or ~~~
    info: str               # Language spec (if any)
    content: str            # Original code content
    placeholder: str        # Placeholder string
```

## Debugging

### Enable Debug Logging

```python
import logging

logging.basicConfig(level=logging.DEBUG)

# Run formatter
result = engine.format(content)

# Check extraction
# DEBUG logs will show:
# - Code blocks found
# - Placeholders generated
# - Content restored
```

### Inspect Protection

```python
from markdown_formatter.utils.code_block import CodeBlockProtector

protector = CodeBlockProtector()
protected = protector.extract(content)

# Get block info
blocks = protector.get_blocks()
for block in blocks:
    print(f"Block {block['index']}:")
    print(f"  Language: {block['lang']}")
    print(f"  Lines: {block['content'].count(chr(10))}")
```

## Future Enhancements

### Planned Features

- [ ] Support for indented code blocks
- [ ] Better HTML nested fence detection
- [ ] Configurable placeholder format
- [ ] Block-level validation

### Potential Optimizations

- [ ] Lazy restoration (only when needed)
- [ ] Shared block cache across rules
- [ ] Parallel block extraction

## See Also

- [Rule System](../architecture/rule-system.md) - How rules use protection
- [Code Rules](../rules/code.md) - Code block rules
- [Implementation](../architecture/data-flow.md) - Data flow and execution
