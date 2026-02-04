# Code Rules

Code rules handle code block formatting and detection.

## Overview

| Rule ID | Name | Type | Default |
|---------|------|------|---------|
| `code-fence-style` | Code Fence Style | Fix | ✅ Enabled |
| `code-fence-spacing` | Code Fence Spacing | Fix | ✅ Enabled |
| `unwrapped-code` | Unwrapped Code | Check | ✅ Enabled |

---

## Code Fence Style

**Rule ID:** `code-fence-style`

Unify code fence style to backticks (`` ` `` ``) or tildes (`~~~`).

### What it Checks

- Converts `~~~` to `` ` `` `` (or vice versa)
- Preserves language specifications
- Handles both opening and closing fences

### Example

**Input (default backtick style):**
```markdown
~~~python
def hello():
    print("Hello")
~~~

~~~javascript
function hello() {
  console.log("Hello");
}
~~~
```

**Output:**
```markdown
```python
def hello():
    print("Hello")
```

```javascript
function hello() {
  console.log("Hello");
}
```
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    code_fence_style="~~~"  # Use tildes instead
)
```

**Option:** `code_fence_style`
- **Type:** `" ```"` | `"~~~"`
- **Default:** `" ```"` (backticks)
- **Description:** Code fence character style

### Fence Styles

**Backticks (`` ` `` ``) - Default:**
```markdown
```python
code here
```
```

**Tildes (`~~~`):**
```markdown
~~~python
code here
~~~
```

### Language Preservation

Language specifications are preserved:

```markdown
~~~python
→
```python

~~~rust
→
```rust
```

### Related

- [Code Fence Spacing](#code-fence-spacing) - Add spacing around fences
- [Unwrapped Code](#unwrapped-code) - Detect code needing blocks
- [Example: `01_code_fence_style.md`](../../examples/code/01_code_fence_style.md)

---

## Code Fence Spacing

**Rule ID:** `code-fence-spacing`

Add blank lines before and after code fences.

### What it Checks

- Missing blank line before code fence
- Missing blank line after code fence
- Doesn't add duplicate blank lines

### Example

**Input:**
```markdown
Some text before.
```python
code here
```
Some text after.
```

**Output:**
```markdown
Some text before.

```python
code here
```

Some text after.
```

### Edge Cases

**Code fences at boundaries:**

At start of file:
```markdown
```python
code
```
```
→ No blank line added before (already at start)

At end of file:
```markdown
```python
code
```
```
→ Blank line added after

**Consecutive code fences:**
```markdown
```python
code1
```

```javascript
code2
```
```
→ Blank line maintained between fences

### Configuration

No specific configuration options. Uses general blank line settings.

### Related

- [Code Fence Style](#code-fence-style) - Normalize fence characters
- [Example: `02_code_fence_spacing.md`](../../examples/code/02_code_fence_spacing.md)

---

## Unwrapped Code

**Rule ID:** `unwrapped-code`

Detect code lines that should be wrapped in code blocks (lint-only rule).

### What it Checks

- Shell commands (`pip install`, `npm run`, etc.)
- Python statements (`import`, `def`, `class`, etc.)
- JavaScript/TypeScript (`const`, `function`, `import`, etc.)
- Rust (`fn`, `let`, `use`, etc.)
- Java (`public class`, `import`, etc.)
- Go (`func`, `import`, etc.)
- C/C++ (`#include`, `int`, etc.)
- And more...

### Example

**Input:**
```markdown
To install the package, run:

pip install markdown-formatter

Then import it in Python:

import markdown_formatter
```

**Lint Result:**
```
Line 3: This line looks like code but isn't wrapped in a code block
Line 7: This line looks like code but isn't wrapped in a code block
```

**Recommended Fix:**
```markdown
To install the package, run:

```bash
pip install markdown-formatter
```

Then import it in Python:

```python
import markdown_formatter
```
```

### Detected Patterns

**Shell commands:**
- `pip install ...`
- `npm install ...`
- `cargo build ...`
- `git commit ...`
- `docker run ...`

**Python:**
- `import ...`
- `from ... import ...`
- `def function_name(...):`
- `class ClassName:`

**JavaScript/TypeScript:**
- `const x = ...`
- `function name(...){`
- `import ... from ...`

**Rust:**
- `fn function_name(...){`
- `let x = ...`
- `use crate::...`

**And more...** (see `CODE_PATTERNS` in source code)

### Exclusions

The rule excludes:

- Lines inside code blocks (of course)
- Lines inside inline code (`` `code` ``)
- Markdown headings (`# Title`)
- List items and their continuations
- HTML tags
- C preprocessor directives that look like comments (e.g., `#include` is detected as code)

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    enabled_rules=["unwrapped-code"],  # Enable detection
)
```

### Lint Results

```python
result = engine.format(content)

for issue in result.lint_results:
    if issue.rule_id == "unwrapped-code":
        print(f"Line {issue.line}: {issue.message}")
        # "此行看起来像代码但没有被代码块包裹"
```

### Related

- [Writing Rules](./writing.md) - Other lint rules
- [Example: `03_unwrapped_code.md`](../../examples/code/03_unwrapped_code.md)

---

## Preset Usage

### Standard Preset

```bash
markdown-formatter format file.md --preset standard
```

Includes:
- ✅ `code-fence-style`
- ✅ `code-fence-spacing`

### Documentation Preset

```bash
markdown-formatter format docs.md --preset documentation
```

Additionally includes:
- ✅ `unwrapped-code` (check-only)

### Quality Preset

```bash
markdown-formatter format doc.md --check --preset quality
```

Includes for quality checks:
- ✅ `unwrapped-code` (check-only)

---

## Python API Usage

```python
from markdown_formatter import FormatEngine
from markdown_formatter.rules.code import code_rules

engine = FormatEngine()

# Register all code rules
engine.register_all(code_rules)

# Or register specific rules
from markdown_formatter.rules.code import CodeFenceStyleRule, UnwrappedCodeRule
engine.register(CodeFenceStyleRule())
engine.register(UnwrappedCodeRule())

# Format with fence style
result = engine.format(
    content,
    code_fence_style="```",  # Use backticks
)

# Check for unwrapped code
for issue in result.lint_results:
    if issue.rule_id == "unwrapped-code":
        print(f"Line {issue.line}: {issue.message}")
```

---

## Implementation Details

### Code Fence Detection

Both fix rules detect and track code fences:

```python
def fix(self, content: str, options: RuleOptions) -> str:
    lines = content.split("\n")
    result = []
    in_fence = False
    fence_char = None

    for line in lines:
        # Check if this is a fence line
        if re.match(r"^`{3,}", line):
            if not in_fence:
                in_fence = True
                fence_char = "```"
            else:
                in_fence = False
            # Process fence...
        elif re.match(r"^~{3,}", line):
            # Similar for tildes...
```

### Unwrapped Code Detection

The `unwrapped-code` rule uses compiled regex patterns:

```python
CODE_PATTERNS = [
    r"^\s*(pip|pip3|npm|cargo)\s",
    r"^\s*(import|from)\s+\w+",
    r"^\s*(def|class|async def)\s+\w+",
    # ... many more patterns
]

def _is_code_line(self, line: str) -> bool:
    for pattern in self._compiled_patterns:
        if pattern.match(line):
            return True
    return False
```

### Execution Order

Code rules execute in this order:

1. `code-fence-style` - Normalize fence characters (must be first)
2. `code-fence-spacing` - Add spacing around fences
3. `unwrapped-code` - Detect unwrapped code (lint phase)

---

## Testing

```bash
# Test code rules
pytest tests/test_rules/test_code.py -v

# Test specific rule
pytest tests/test_rules/test_code.py::test_code_fence_style -v

# Test unwrapped code detection
pytest tests/test_rules/test_code.py::test_unwrapped_code -v
```

---

## Best Practices

### Choosing a Fence Style

- **Backticks (`` ` `` ``)**: Most common, works everywhere
- **Tildes (`~~~`)**: Use if your code contains many backticks

### Spacing Around Fences

Always include blank lines around fences for readability:

```markdown
Text before.

```python
code
```

Text after.
```

### Detecting Unwrapped Code

The unwrapped code rule is especially useful for:

- Technical documentation
- Tutorials and guides
- README files
- Educational content

---

## See Also

- [Rules Overview](./overview.md) - All rules
- [Code Block Protector](../internals/code-block-protector.md) - How code is protected
- [Architecture](../architecture/overview.md) - System design
