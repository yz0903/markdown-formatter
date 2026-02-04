# Exporters API

Reference for exporting FormatResults to various formats.

## Overview

Exporters convert `FormatResult` objects to different output formats.

```python
from markdown_formatter.exporters import (
    export_json,
    export_markdown,
    export_sarif,
)
```

## FormatResult

The result object from formatting.

```python
from markdown_formatter.core.models import FormatResult

result = engine.format(content)
```

### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `original` | str | Original input content |
| `formatted` | str | Formatted output content |
| `applied_rules` | List[str] | Rule IDs that were applied |
| `lint_results` | List[LintResult] | Issues found during linting |
| `changed_lines` | Set[int] | Line numbers that were modified |
| `has_changes` | bool | Whether content was modified |

## Export Formats

### Markdown Export

Human-readable report in Markdown format.

```python
from markdown_formatter.exporters import export_markdown

report = export_markdown(result)
print(report)
```

**Output Example:**

````markdown
# Formatting Report

## Summary

- **File:** document.md
- **Changes:** Yes
- **Modified Lines:** 5
- **Applied Rules:** trailing-spaces, heading-space

## Issues Found

### Warning: Heading depth exceeds maximum

- **Line:** 15
- **Message:** Heading depth 5 exceeds maximum of 4
- **Fixable:** No

## Changes Made

### Line 3
```diff
-#Title
+# Title
```

### Line 10
```diff
-Text with trailing spaces
+Text with trailing spaces
```

---
````

---

### JSON Export

Structured JSON format for programmatic processing.

```python
from markdown_formatter.exporters import export_json

json_str = export_json(result)
print(json_str)
```

**Output Example:**

```json
{
  "original": "#Title\n\nText",
  "formatted": "# Title\n\nText",
  "has_changes": true,
  "changed_lines": [1],
  "applied_rules": ["trailing-spaces", "heading-space"],
  "lint_results": [
    {
      "id": "heading-depth-1",
      "rule_id": "heading-depth",
      "message": "Heading depth 5 exceeds maximum of 4",
      "line": 1,
      "severity": "warning",
      "fixable": false
    }
  ]
}
```

**Usage:**

```python
import json

result = engine.format(content)
data = json.loads(export_json(result))

# Access data
print(f"Changed {len(data['changed_lines'])} lines")
print(f"Issues: {len(data['lint_results'])}")
```

---

### SARIF Export

SARIF (Static Analysis Results Interchange Format) for CI/CD integration.

```python
from markdown_formatter.exporters import export_sarif

sarif = export_sarif(result)
print(sarif)
```

**Output Example:**

```json
{
  "version": "2.1.0",
  "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
  "runs": [
    {
      "tool": {
        "driver": {
          "name": "markdown-formatter",
          "version": "0.1.0",
          "informationUri": "https://github.com/your-org/markdown-formatter"
        }
      },
      "results": [
        {
          "ruleId": "heading-depth",
          "level": "warning",
          "message": {
            "text": "Heading depth 5 exceeds maximum of 4"
          },
          "locations": [
            {
              "physicalLocation": {
                "artifactLocation": {
                  "uri": "document.md"
                },
                "region": {
                  "startLine": 15
                }
              }
            }
          ]
        }
      ]
    }
  ]
}
```

**Usage in CI/CD:**

```bash
# Generate SARIF report
markdown-formatter format doc.md --format sarif --output results.sarif

# Upload to GitHub (using GitHub Actions)
- name: Upload SARIF
  uses: github/codeql-action/upload-sarif@v2
  with:
    sarif_file: results.sarif
```

---

## Python API Usage

### Export to File

```python
from markdown_formatter.exporters import export_json, export_markdown, export_sarif

result = engine.format(content)

# Save JSON report
with open("report.json", "w") as f:
    f.write(export_json(result))

# Save Markdown report
with open("report.md", "w") as f:
    f.write(export_markdown(result))

# Save SARIF report
with open("results.sarif", "w") as f:
    f.write(export_sarif(result))
```

### Process JSON Result

```python
import json
from markdown_formatter.exporters import export_json

result = engine.format(content)

# Parse JSON
data = json.loads(export_json(result))

# Check for issues
if data["lint_results"]:
    for issue in data["lint_results"]:
        print(f"Line {issue['line']}: {issue['message']}")

# Check if file was modified
if data["has_changes"]:
    print(f"Modified {len(data['changed_lines'])} lines")
```

### Filter by Severity

```python
from markdown_formatter.core.models import LintSeverity

result = engine.format(content)

# Count warnings
warnings = [
    r for r in result.lint_results
    if r.severity == LintSeverity.WARNING
]

print(f"Found {len(warnings)} warnings")
```

---

## CLI Export Formats

### Format Selection

```bash
# Markdown report (default)
markdown-formatter format doc.md

# JSON report
markdown-formatter format doc.md --format json

# SARIF report
markdown-formatter format doc.md --format sarif
```

### Output to File

```bash
# Save report separately
markdown-formatter format doc.md --format json --output report.json

# Format in-place, save report
markdown-formatter format doc.md --format markdown --output report.md
```

### Check Mode with Export

```bash
# Check and export report
markdown-formatter format doc.md --check --format json --output report.json

# Output to stdout
markdown-formatter format doc.md --check --format sarif
```

---

## Custom Exporters

### Create Custom Exporter

```python
def export_custom(result: FormatResult) -> str:
    """Export format result to custom format."""
    lines = []
    lines.append(f"Format Report")
    lines.append(f"=" * 50)
    lines.append(f"Changes: {result.has_changes}")
    lines.append(f"Lines Modified: {len(result.changed_lines)}")

    if result.lint_results:
        lines.append(f"\nIssues:")
        for issue in result.lint_results:
            lines.append(f"  Line {issue.line}: {issue.message}")

    return "\n".join(lines)

# Use it
result = engine.format(content)
report = export_custom(result)
print(report)
```

---

## LintResult Structure

Understanding lint results for custom exporters.

```python
from markdown_formatter.core.models import LintResult, LintSeverity

result = LintResult(
    id="unique-id",
    rule_id="heading-depth",
    message="Heading too deep",
    line=15,
    lines=[15],
    severity=LintSeverity.WARNING,
    fixable=False,
)
```

### Attributes

| Attribute | Type | Description |
|-----------|------|-------------|
| `id` | str | Unique result identifier |
| `rule_id` | str | Rule that generated this result |
| `message` | str | Human-readable message |
| `line` | int | Line number (1-based) |
| `lines` | List[int] | Related line numbers |
| `severity` | LintSeverity | Severity level |
| `fixable` | bool | Whether this can be auto-fixed |

### Severity Levels

```python
from markdown_formatter.core.models import LintSeverity

LintSeverity.INFO     # Informational
LintSeverity.WARNING  # Warning
LintSeverity.ERROR    # Error
```

---

## Integration Examples

### Git Integration

```python
import subprocess
from markdown_formatter import FormatEngine
from markdown_formatter.exporters import export_markdown

# Get changed files
result = subprocess.run(
    ["git", "diff", "--name-only", "HEAD~1"],
    capture_output=True,
    text=True,
)
changed_files = result.stdout.strip().split("\n")

# Check each file
for file_path in changed_files:
    if file_path.endswith(".md"):
        content = Path(file_path).read_text()
        result = engine.format(content)

        if result.has_changes or result.lint_results:
            report = export_markdown(result)
            print(f"--- {file_path} ---")
            print(report)
```

### Pre-commit Hook

```python
#!/usr/bin/env python3
"""Pre-commit hook for markdown-formatter."""

import sys
from pathlib import Path

from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules

def check_file(file_path: Path) -> bool:
    """Check a single file. Returns True if OK."""
    engine = FormatEngine()
    register_all_rules(engine)

    content = file_path.read_text(encoding="utf-8")
    result = engine.format(content, **get_preset("standard"))

    if result.has_changes:
        print(f"{file_path}: Would format file")
        return False

    if result.lint_results:
        for issue in result.lint_results:
            print(f"{file_path}:{issue.line}: {issue.message}")
        return False

    return True

# Main
for file_path in sys.argv[1:]:
    if not check_file(Path(file_path)):
        sys.exit(1)

sys.exit(0)
```

### GitHub Actions

```yaml
name: Lint Markdown

on: [push, pull_request]

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install markdown-formatter
        run: pip install markdown-formatter

      - name: Lint all Markdown files
        run: |
          for file in $(find . -name "*.md"); do
            markdown-formatter format "$file" --check --format sarif >> results.sarif
          done

      - name: Upload SARIF
        uses: github/codeql-action/upload-sarif@v2
        with:
          sarif_file: results.sarif
```

---

## See Also

- [Core API](./core.md) - FormatResult and models
- [CLI Reference](./cli.md) - Command-line usage
- [Rules API](./rules.md) - Working with rules
