# Diff Computation

Internal implementation of change tracking and diff computation.

## Overview

The diff computation system tracks which lines are modified during formatting. This enables:
- Efficient change detection
- Targeted linting (check only changed lines)
- Informative reporting

## Location

```python
# In core/models.py and engine.py
```

## Data Structures

### FormatResult

```python
@dataclass
class FormatResult:
    """Result of formatting operation."""

    original: str              # Original input content
    formatted: str             # Formatted output content
    applied_rules: List[str]   # Rule IDs that were applied
    lint_results: List[LintResult]  # Issues found during linting
    changed_lines: Set[int]    # Line numbers that were modified (1-based)
    has_changes: bool          # Whether content was modified
```

## Change Detection Algorithm

### Line-by-Line Comparison

```python
def compute_changed_lines(original: str, formatted: str) -> Set[int]:
    """Compute which lines were modified.

    Args:
        original: Original content
        formatted: Formatted content

    Returns:
        Set of line numbers (1-based) that changed
    """
    orig_lines = original.split("\n")
    fmt_lines = formatted.split("\n")

    changed = set()

    # Compare line by line
    for i, (orig, fmt) in enumerate(zip(orig_lines, fmt_lines)):
        if orig != fmt:
            changed.add(i + 1)  # 1-based

    # Handle different lengths
    if len(orig_lines) != len(fmt_lines):
        # Track all extra lines as changed
        min_len = min(len(orig_lines), len(fmt_lines))
        for i in range(min_len, len(orig_lines)):
            changed.add(i + 1)
        for i in range(min_len, len(fmt_lines)):
            changed.add(i + 1)

    return changed
```

### Example

**Input:**

```markdown
#Title
Text

##Subtitle
```

**Output:**

```markdown
# Title

Text

## Subtitle
```

**Changed Lines:** `{1, 2, 4, 6}`

## Rule Execution Tracking

### During Formatting

```python
def format(content: str, **options) -> FormatResult:
    """Format content and track changes."""
    current_content = content
    changed_lines = set()
    applied_rules = []

    for rule_id in execution_order:
        rule = engine.get_rule(rule_id)
        if not rule:
            continue

        # Track changes before rule
        before = current_content

        # Apply rule
        current_content = rule.fix(current_content, RuleOptions(**options))

        # Track changed lines
        rule_changes = compute_changed_lines(before, current_content)
        changed_lines.update(rule_changes)

        if rule_changes:
            applied_rules.append(rule_id)

    # Create result
    return FormatResult(
        original=content,
        formatted=current_content,
        applied_rules=applied_rules,
        changed_lines=changed_lines,
        lint_results=[],  # Added during lint phase
        has_changes=bool(changed_lines)
    )
```

## Lint with Changed Lines Filter

### Filtered Linting

```python
def lint(
    content: str,
    options: RuleOptions,
    changed_lines: Optional[Set[int]] = None
) -> List[LintResult]:
    """Lint content, optionally filtering by changed lines.

    Args:
        content: Content to check
        options: Formatting options
        changed_lines: Lines to filter checks (optional)

    Returns:
        List of lint results
    """
    all_results = []

    for rule in engine.get_rules():
        # Run lint
        issues = rule.lint(content, options)

        # Filter by changed lines if provided
        if changed_lines:
            issues = [i for i in issues if i.line in changed_lines]

        all_results.extend(issues)

    return all_results
```

### Why Filter Changed Lines?

1. **Performance**: Only check relevant lines
2. **Accuracy**: Focus on new issues
3. **Noise reduction**: Don't report old issues

## Diff Visualization

### Unified Format

```python
def format_unified_diff(result: FormatResult) -> str:
    """Generate unified diff output.

    Args:
        result: FormatResult from formatting

    Returns:
        Unified diff string
    """
    import difflib

    orig_lines = result.original.splitlines(keepends=True)
    fmt_lines = result.formatted.splitlines(keepends=True)

    diff = difflib.unified_diff(
        orig_lines,
        fmt_lines,
        fromfile="original",
        tofile="formatted",
        lineterm=""
    )

    return "".join(diff)
```

### Example Output

```diff
--- original
+++ formatted
@@ -1,3 +1,4 @@
-#Title
-Text
+# Title
+
+Text

 ##Subtitle
```

## Performance

### Complexity

- **Line comparison:** O(n) where n = number of lines
- **Set operations:** O(1) average for add/lookup
- **Memory:** O(c) where c = number of changed lines

### Optimization

```python
# Efficient: Use sets for tracking
changed_lines = set()
changed_lines.update(rule_changes)  # O(k) where k = new changes

# Avoid: List operations
changed_lines = []  # Would need deduplication
for line in rule_changes:
    if line not in changed_lines:
        changed_lines.append(line)  # O(n) check
```

## Use Cases

### 1. Report Which Rules Changed Content

```python
result = engine.format(content)

print(f"Changed {len(result.changed_lines)} lines")
print(f"Applied rules: {result.applied_rules}")

# Output:
# Changed 5 lines
# Applied rules: ['trailing-spaces', 'heading-space']
```

---

### 2. Lint Only Changed Lines

```python
# Format first
result = engine.format(content)

# Then lint with filter
engine2 = FormatEngine()
register_all_rules(engine2)

issues = engine2.get_rule("heading-depth").lint(
    result.formatted,
    RuleOptions(),
    changed_lines=result.changed_lines  # Only check changed lines
)
```

---

### 3. Generate Blame Report

```python
def generate_blame_report(result: FormatResult) -> str:
    """Generate report showing which rules changed which lines."""
    if not result.has_changes:
        return "No changes"

    lines = []
    for line_num in sorted(result.changed_lines):
        orig_line = result.original.split("\n")[line_num - 1]
        fmt_line = result.formatted.split("\n")[line_num - 1]

        lines.append(f"Line {line_num}:")
        lines.append(f"  Before: {repr(orig_line)}")
        lines.append(f"  After:  {repr(fmt_line)}")

    return "\n".join(lines)
```

---

### 4. Visual Diff for UI

```python
def create_line_diffs(result: FormatResult) -> List[Dict]:
    """Create line-by-line diff for UI display.

    Returns:
        List of dicts with line info
    """
    orig_lines = result.original.split("\n")
    fmt_lines = result.formatted.split("\n")

    diffs = []

    for i, (orig, fmt) in enumerate(zip(orig_lines, fmt_lines), start=1):
        if orig == fmt:
            continue

        diffs.append({
            "line_number": i,
            "original": orig,
            "formatted": fmt,
            "type": "modified"
        })

    return diffs
```

## Edge Cases

### Empty Content

```python
# Empty input
result = engine.format("")

# Result:
# - original: ""
# - formatted: "\n"  # EOF newline rule
# - changed_lines: {1}
# - has_changes: True
```

### No Changes

```python
# Already formatted
result = engine.format("# Title\n\nText")

# Result:
# - has_changes: False
# - changed_lines: set()
```

### Only Trailing Changes

```python
# Only trailing space removal
result = engine.format("Title  \nText")

# changed_lines: {1}
# Even though only spaces removed
```

## Testing

### Unit Tests

```python
def test_changed_lines_detection():
    """Test change detection."""
    original = "#Title\n\nText"
    formatted = "# Title\n\nText"

    changed = compute_changed_lines(original, formatted)
    assert changed == {1, 2}  # Line 1 changed, line 2 is blank

def test_no_changes():
    """Test when content unchanged."""
    content = "# Title\nText"
    result = engine.format(content)

    assert not result.has_changes
    assert len(result.changed_lines) == 0

def test_empty_to_nonempty():
    """Test empty to non-empty."""
    result = engine.format("")

    assert result.has_changes
    assert 1 in result.changed_lines  # Added newline
```

## Advanced Features

### Character-Level Diff

For more precise change tracking:

```python
import difflib

def character_level_changes(orig_line: str, fmt_line: str) -> List[str]:
    """Get character-level changes."""
    matcher = difflib.SequenceMatcher(None, orig_line, fmt_line)
    changes = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "replace":
            changes.append(f"Replaced {orig_line[i1:i2]} with {fmt_line[j1:j2]}")
        elif tag == "delete":
            changes.append(f"Deleted {orig_line[i1:i2]}")
        elif tag == "insert":
            changes.append(f"Inserted {fmt_line[j1:j2]}")

    return changes
```

### Word-Level Diff

```python
def word_level_changes(orig_line: str, fmt_line: str) -> List[str]:
    """Get word-level changes."""
    orig_words = orig_line.split()
    fmt_words = fmt_line.split()

    matcher = difflib.SequenceMatcher(None, orig_words, fmt_words)
    changes = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "replace":
            orig = " ".join(orig_words[i1:i2])
            fmt = " ".join(fmt_words[j1:j2])
            changes.append(f"Replaced '{orig}' with '{fmt}'")
        # ... other tags

    return changes
```

## Integration Points

### In FormatEngine

```python
class FormatEngine:
    def format(self, content: str, **options) -> FormatResult:
        """Format content with change tracking."""
        current = content
        changed_lines = set()
        applied = []

        for rule in self._get_rules(options):
            before = current
            current = rule.fix(current, RuleOptions(**options))

            # Track changes
            new_changes = _compute_changes(before, current)
            if new_changes:
                changed_lines.update(new_changes)
                applied.append(rule.id)

        # Lint phase
        lint_results = self._lint_all(current, options, changed_lines)

        return FormatResult(
            original=content,
            formatted=current,
            applied_rules=applied,
            changed_lines=changed_lines,
            lint_results=lint_results,
            has_changes=bool(changed_lines)
        )
```

### In Exporters

```python
def export_markdown(result: FormatResult) -> str:
    """Export with diff highlighting."""
    lines = []

    if result.has_changes:
        lines.append("## Changes Made\n")

        for line_num in sorted(result.changed_lines):
            orig_line = result.original.split("\n")[line_num - 1]
            fmt_line = result.formatted.split("\n")[line_num - 1]

            lines.append(f"### Line {line_num}")
            lines.append("```diff")
            lines.append(f"-{orig_line}")
            lines.append(f"+{fmt_line}")
            lines.append("```\n")

    return "\n".join(lines)
```

## See Also

- [Core Models](../api/core.md) - FormatResult definition
- [Engine](../architecture/engine.md) - Engine implementation
- [Exporters](../api/exporters.md) - Export formats
