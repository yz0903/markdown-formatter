# Error Codes

Reference for error codes and messages in markdown-formatter.

## Overview

markdown-formatter uses structured error reporting through:
- **LintResult** objects for rule violations
- **Exception** classes for programming errors
- **Exit codes** for CLI operations

## Lint Severity Levels

### LintSeverity Enum

```python
from markdown_formatter.core.models import LintSeverity

LintSeverity.INFO = "info"      # Informational suggestions
LintSeverity.WARNING = "warning"  # Potential issues
LintSeverity.ERROR = "error"      # Serious problems
```

### Usage in Rules

```python
LintResult(
    id="unique-id",
    rule_id="heading-depth",
    severity=LintSeverity.WARNING,
    message="Heading depth exceeds maximum",
    line=15
)
```

---

## Rule Error Messages

### Whitespace Rules

#### trailing-spaces

No error messages (fix-only rule).

#### eof-newline

No error messages (fix-only rule).

#### consecutive-blanks

No error messages (fix-only rule).

---

### Heading Rules

#### heading-space

No error messages (fix-only rule).

#### heading-blank-lines

No error messages (fix-only rule).

#### heading-hierarchy

| Message | Severity | Condition |
|---------|----------|-----------|
| `First heading should be H1, found H{level}` | WARNING | First heading is not H1 |
| `Heading level skips from H{parent} to H{level}` | WARNING | Level jump detected |
| `Heading numbering prefix is inconsistent` | WARNING | Number prefix doesn't match parent |

#### heading-toc

| Message | Severity | Condition |
|---------|----------|-----------|
| `Document has multiple headings but no TOC` | INFO | Headings >= minimum but no TOC |

---

### List Rules

#### list-marker-style

No error messages (fix-only rule).

#### list-indent

No error messages (fix-only rule).

---

### Blockquote Rules

#### blockquote-space

No error messages (fix-only rule).

---

### Code Rules

#### code-fence-style

No error messages (fix-only rule).

#### code-fence-spacing

No error messages (fix-only rule).

#### unwrapped-code

| Message | Severity | Condition |
|---------|----------|-----------|
| `此行看起来像代码但没有被代码块包裹` | WARNING | Code-like line not in code block |

**Pattern matches:**
- Shell commands: `pip install`, `npm run`
- Python: `import`, `def`, `class`
- JavaScript: `const`, `function`
- And more...

---

### Writing Rules

#### heading-depth

| Message | Severity | Condition |
|---------|----------|-----------|
| `Heading depth {depth} exceeds maximum of {max}` | WARNING | Heading too deep |

#### long-paragraph

| Message | Severity | Condition |
|---------|----------|-----------|
| `Paragraph is {chars} characters, exceeding maximum of {max}` | WARNING | Paragraph too long |

#### english-spelling

| Message | Severity | Condition |
|---------|----------|-----------|
| `Possible spelling error: '{word}'` | WARNING | Word not in dictionary |

**Dependencies:**
- Requires `spellchecker` package
- Enable with `enable_english_spell=True`

#### chinese-spelling

| Message | Severity | Condition |
|---------|----------|-----------|
| `Possible错别字: '{word}'` | WARNING | Chinese typo detected |

**Dependencies:**
- Requires `word-checker` package
- Enable with `enable_chinese_spell=True`

---

### Academic Rules

#### heading-numbering

| Message | Severity | Condition |
|---------|----------|-----------|
| `Heading numbering is missing or malformed` | WARNING | Number not found or invalid |
| `Heading numbering depth should match heading level` | WARNING | Number depth ≠ heading level |
| `Heading numbering skipped a parent level` | WARNING | Hierarchy violation |
| `Heading numbering prefix is inconsistent` | WARNING | Prefix doesn't match parent |
| `Heading number should be {expected}` | WARNING | Wrong number in sequence |

#### figure-caption-format

| Message | Severity | Condition |
|---------|----------|-----------|
| `Figure caption label is inconsistent` | WARNING | Label doesn't match format |
| `Figure caption should use the configured punctuation` | WARNING | Wrong punctuation |
| `Figure numbering should continue with {n}` | WARNING | Number sequence broken |
| `Figure caption should include descriptive text` | WARNING | No caption text |

#### table-caption-format

| Message | Severity | Condition |
|---------|----------|-----------|
| `Table caption label is inconsistent` | WARNING | Label doesn't match format |
| `Table caption should use the configured punctuation` | WARNING | Wrong punctuation |
| `Table numbering should continue with {n}` | WARNING | Number sequence broken |
| `Table caption should include descriptive text` | WARNING | No caption text |

#### citation-format

| Message | Severity | Condition |
|---------|----------|-----------|
| `Citations should use bracketed numeric style (e.g., [1])` | WARNING | Wrong style (IEEE/ACM) |
| `Citations should use APA author-year style (e.g., (Smith, 2024))` | WARNING | Wrong style (APA) |

#### reference-list-format

| Message | Severity | Condition |
|---------|----------|-----------|
| `References should use bracketed numeric entries (e.g., [1])` | WARNING | Wrong style (IEEE/ACM) |
| `Reference numbering should continue with [{n}]` | WARNING | Number sequence broken |
| `APA reference entries should not be bracket-numbered` | WARNING | Wrong style (APA) |
| `APA references should start with author and year` | WARNING | Format incorrect |

#### figure-reference

| Message | Severity | Condition |
|---------|----------|-----------|
| `Figure {n} is referenced before it is defined` | WARNING | Forward reference |
| `Figure {n} should be defined before it is referenced` | WARNING | Order violation |

#### abstract-format

| Message | Severity | Condition |
|---------|----------|-----------|
| `Abstract section is missing` | WARNING | No abstract found |
| `Abstract section has no content` | WARNING | Empty abstract |

#### keywords-format

| Message | Severity | Condition |
|---------|----------|-----------|
| `Keywords section is missing` | WARNING | No keywords found |
| `Keywords section has no content` | WARNING | Empty keywords |
| `Keywords should be a comma- or semicolon-separated list` | WARNING | Bad format |
| `Too many keywords; keep the list concise` | WARNING | More than ~12 keywords |

---

## Exceptions

### ValueError

Raised for invalid configuration or operations.

#### Unknown Rule

```python
ValueError: Unknown rule: 'non-existent-rule'
```

**Cause:** Rule ID not registered

**Fix:** Use valid rule ID from `list-rules`

---

#### Duplicate Rule

```python
ValueError: Rule trailing-spaces already registered
```

**Cause:** Registering rule with same ID twice

**Fix:** Check `engine.get_rule()` before registering

---

#### Unknown Preset

```python
KeyError: Unknown preset 'non-existent'
Available presets: standard, documentation, github, ...
```

**Cause:** Invalid preset name

**Fix:** Use preset from `list-presets`

---

### ImportError

#### Missing Dependencies

```python
ImportError: spellchecker package not installed
```

**Cause:** Using spell check rules without dependencies

**Fix:**
```bash
pip install spellchecker
# or
pip install word-checker
```

---

## CLI Exit Codes

### Standard Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success (no issues in check mode) |
| 1 | Errors found (check mode) or failure |

### CLI Error Messages

#### No Files Specified

```bash
Error: No files specified
```

**Fix:** Provide file path(s)

---

#### File Read Error

```bash
Error reading document.md: Permission denied
```

**Fix:** Check file permissions

---

#### File Write Error

```bash
Error writing document.md: Permission denied
```

**Fix:** Check file permissions or disk space

---

## Lint Result IDs

Each lint result has a unique ID format:

```
{rule_id}-{specific-info}
```

### Examples

```
heading-depth-15
heading-hierarchy-first-1
heading-hierarchy-skip-3
figure-caption-label-10
figure-caption-sequence-5
long-paragraph-42
english-spelling-line-123-word
```

**Format:**
- `{rule_id}-{line_number}` - Basic
- `{rule_id}-{detail}-{line}` - With additional detail
- `{rule_id}-{line}-{word}` - Word-specific

---

## Debugging Errors

### Enable Debug Logging

```python
import logging

logging.basicConfig(level=logging.DEBUG)

# Run formatter
result = engine.format(content)
```

### Verbose CLI Mode

```bash
# Verbose output
markdown-formatter format file.md --verbose

# Debug logging
LOGLEVEL=DEBUG markdown-formatter format file.md
```

### Get Detailed Lint Info

```python
result = engine.format(content)

for issue in result.lint_results:
    print(f"{issue.rule_id}: {issue.id}")
    print(f"  Line: {issue.line}")
    print(f"  Message: {issue.message}")
    print(f"  Severity: {issue.severity}")
    print(f"  Fixable: {issue.fixable}")
```

---

## Error Handling Best Practices

### 1. Always Check lint_results

```python
result = engine.format(content)

if result.lint_results:
    print("Issues found:")
    for issue in result.lint_results:
        if issue.severity == LintSeverity.ERROR:
            print(f"ERROR: {issue.message}")
        elif issue.severity == LintSeverity.WARNING:
            print(f"WARNING: {issue.message}")
```

---

### 2. Use Try-Except for Exceptions

```python
try:
    result = engine.format(content, **get_preset("ieee"))
except ValueError as e:
    print(f"Configuration error: {e}")
    # Handle error
```

---

### 3. Validate Configuration

```python
def validate_preset(preset_name: str) -> bool:
    """Validate preset exists."""
    available = get_available_presets()
    if preset_name not in available:
        print(f"Invalid preset. Available: {available}")
        return False
    return True

# Usage
if validate_preset("ieee"):
    result = engine.format(content, **get_preset("ieee"))
```

---

## Common Issues and Solutions

### Issue: Spell Check Not Working

**Error:** No spelling issues found

**Diagnosis:**
```python
# Check if enabled
result = engine.format(content, enable_english_spell=True)
```

**Solution:**
```bash
pip install spellchecker
```

---

### Issue: TOC Not Generated

**Diagnosis:**
```python
# Check heading count
headings = extract_heading_tree(content)
print(f"Headings: {count_all_headings(headings)}")

# Check minimum
from markdown_formatter.presets.definitions import get_preset
config = get_preset("standard")
print(f"Min headings for TOC: {config['toc_min_headings']}")
```

**Solution:**
Ensure `toc_min_headings` threshold is met, or add more headings.

---

### Issue: Academic Rules Not Firing

**Diagnosis:**
```python
# Check if enabled
config = get_preset("ieee")
print("Enabled rules:", config["enabled_rules"])
```

**Solution:**
Academic rules are check-only and don't modify content. Use `--check` mode:

```bash
markdown-formatter format paper.md --check --preset ieee
```

---

## See Also

- [LintResult](../api/core.md#lintresult) - LintResult API
- [Rules Reference](./rule-reference.md) - All rules documented
- [Debugging](../development/testing.md) - Testing and debugging
