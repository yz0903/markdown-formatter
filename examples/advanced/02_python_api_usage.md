---
scenario: python-api
difficulty: advanced
tags: [advanced, api, python]
---

# Advanced Usage: Python API

## Overview

Comprehensive guide to using markdown-formatter as a Python library.

## Basic Usage

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

# Create engine and register all rules
engine = FormatEngine()
register_all_rules(engine)

# Load content
with open("document.md", "r") as f:
    content = f.read()

# Format with preset
result = engine.format(content, **get_preset("standard"))

# Save result
with open("document.md", "w") as f:
    f.write(result.formatted)
```

## FormatResult Object

```python
from markdown_formatter.core.models import FormatResult

result = engine.format(content)

# Check if changes were made
if result.has_changes:
    print(f"Modified {len(result.changed_lines)} lines")

# See which rules were applied
print(f"Applied rules: {result.applied_rules}")

# Check for lint issues
for issue in result.lint_results:
    print(f"Line {issue.line}: {issue.message}")
    print(f"  Severity: {issue.severity}")
    print(f"  Fixable: {issue.fixable}")

# Get formatted content
formatted = result.formatted
```

## Custom Configuration

### Selective Rule Enabling

```python
# Enable specific rules only
result = engine.format(
    content,
    enabled_rules=[
        "trailing-spaces",
        "heading-space",
        "list-marker-style"
    ]
)
```

### Disabling Rules

```python
# Use preset but disable specific rule
config = get_preset("standard")
config["enabled_rules"] = [
    r for r in config["enabled_rules"]
    if r != "heading-toc"  # Disable TOC
]

result = engine.format(content, **config)
```

### Rule Options

```python
result = engine.format(
    content,
    # List options
    list_marker="*",           # Use * for lists
    list_indent_size=4,        # 4-space indentation
    max_consecutive_blank_lines=2,  # Allow 2 blank lines

    # Heading options
    heading_blank_lines_before=2,
    heading_blank_lines_after=2,

    # Code options
    code_fence_style="~~~",     # Use tildes
    max_heading_depth=3,        # Max H3

    # Writing options
    max_paragraph_chars=600,    # Shorter paragraphs

    # TOC options
    toc_min_headings=5,
    toc_max_depth=2,
    toc_style="numbered",
    toc_title="## 📑 Contents"
)
```

## Working with Rules

### Getting Available Rules

```python
from markdown_formatter.presets.definitions import BASE_RULE_IDS

print("Available base rules:")
for rule_id in BASE_RULE_IDS:
    print(f"  - {rule_id}")

# Get rule objects
all_rules = engine.get_rules()

# Group by category
from markdown_formatter.core.models import RuleCategory

by_category = {}
for rule in all_rules:
    category = rule.category.value
    if category not in by_category:
        by_category[category] = []
    by_category[category].append(rule)

for category, rules in sorted(by_category.items()):
    print(f"\n{category.upper()}:")
    for rule in rules:
        print(f"  - {rule.id}: {rule.name}")
```

### Getting Specific Rules

```python
# Get rule by ID
rule = engine.get_rule("trailing-spaces")
if rule:
    print(f"Found: {rule.name}")

# Get rules by category
heading_rules = engine.get_rules_by_category(RuleCategory.HEADING)
print(f"Found {len(heading_rules)} heading rules")
```

### Registering Individual Rules

```python
from markdown_formatter.rules.whitespace import TrailingSpacesRule
from markdown_formatter.rules.heading import HeadingSpaceRule

engine = FormatEngine()
engine.register(TrailingSpacesRule())
engine.register(HeadingSpaceRule())

result = engine.format(content)
```

## Error Handling

```python
from markdown_formatter.core.models import FormatError

try:
    result = engine.format(content, **config)
except FormatError as e:
    print(f"Formatting error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Processing Multiple Files

```python
from pathlib import Path

engine = FormatEngine()
register_all_rules(engine)

config = get_preset("standard")

# Process all MD files
for md_file in Path("docs").glob("**/*.md"):
    content = md_file.read_text(encoding="utf-8")
    result = engine.format(content, **config)

    if result.has_changes:
        print(f"Formatted: {md_file}")
        md_file.write_text(result.formatted, encoding="utf-8")
```

## Export Formats

### JSON Export

```python
from markdown_formatter.exporters import export_json

engine = FormatEngine()
register_all_rules(engine)

result = engine.format(content, **config)

# Export to JSON
json_output = export_json(result)
print(json_output)
```

### Markdown Report

```python
from markdown_formatter.exporters import export_markdown

report = export_markdown(result)
print(report)
```

### SARIF Export (for CI/CD)

```python
from markdown_formatter.exporters import export_sarif

sarif = export_sarif(result)
# Write SARIF file for CI tools
with open("results.sarif", "w") as f:
    f.write(sarif)
```

## Advanced Patterns

### Creating Custom Preset

```python
def my_custom_preset() -> dict:
    return {
        "enabled_rules": [
            "trailing-spaces",
            "eof-newline",
            "heading-space",
            "heading-toc",
            "list-marker-style",
            "code-fence-style"
        ],
        "list_marker": "-",
        "toc_style": "numbered",
        "toc_title": "## 📑 Contents"
    }

# Use custom preset
result = engine.format(content, **my_custom_preset())
```

### Conditional Formatting

```python
def smart_format(content: str, academic: bool = False) -> str:
    engine = FormatEngine()
    register_all_rules(engine)

    if academic:
        config = get_preset("ieee")
    else:
        config = get_preset("standard")

    return engine.format(content, **config)

# Usage
academic_paper = smart_format(paper_content, academic=True)
blog_post = smart_format(post_content, academic=False)
```

### Pipeline Processing

```python
class FormattingPipeline:
    def __init__(self):
        self.engine = FormatEngine()
        register_all_rules(self.engine)

    def format_and_validate(self, content: str, config: dict) -> dict:
        """Format and return detailed results."""
        result = self.engine.format(content, **config)

        return {
            "formatted": result.formatted,
            "has_changes": result.has_changes,
            "changed_lines": len(result.changed_lines),
            "applied_rules": result.applied_rules,
            "issues": [
                {
                    "line": issue.line,
                    "rule": issue.rule_id,
                    "message": issue.message,
                    "severity": issue.severity
                }
                for issue in result.lint_results
            ]
        }

# Usage
pipeline = FormattingPipeline()
results = pipeline.format_and_validate(content, get_preset("strict"))

if results["issues"]:
    print(f"Found {len(results['issues'])} issues:")
    for issue in results["issues"]:
        print(f"  Line {issue['line']}: {issue['message']}")
```

### Streaming Processing for Large Files

```python
def process_large_file(file_path: Path, engine: FormatEngine, config: dict):
    """Process file in chunks for memory efficiency."""

    # Read entire file (markdown requires full context)
    content = file_path.read_text(encoding="utf-8")

    # Format
    result = engine.format(content, **config)

    # Write if changed
    if result.has_changes:
        file_path.write_text(result.formatted, encoding="utf-8")

    return result
```

## Integration Examples

### With Web Frameworks

```python
# Flask example
from flask import Flask, request, jsonify

app = Flask(__name__)
engine = FormatEngine()
register_all_rules(engine)

@app.route('/format', methods=['POST'])
def format_markdown():
    data = request.json
    content = data.get('content', '')
    preset = data.get('preset', 'standard')

    result = engine.format(content, **get_preset(preset))

    return jsonify({
        'formatted': result.formatted,
        'changed': result.has_changes,
        'issues': len(result.lint_results)
    })
```

### With File Watchers

```python
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class MarkdownFormatterHandler(FileSystemEventHandler):
    def __init__(self, engine: FormatEngine, config: dict):
        self.engine = engine
        self.config = config

    def on_modified(self, event):
        if event.src_path.endswith('.md'):
            print(f"Formatting: {event.src_path}")

            content = Path(event.src_path).read_text(encoding="utf-8")
            result = self.engine.format(content, **self.config)

            if result.has_changes:
                Path(event.src_path).write_text(result.formatted, encoding="utf-8")

# Usage
observer = Observer()
handler = MarkdownFormatterHandler(engine, get_preset("standard"))
observer.schedule(handler, path='.', recursive=True)
observer.start()
```

## Performance Tips

1. **Reuse Engine**: Create one engine, use multiple times
2. **Register Once**: Call `register_all_rules()` once
3. **Batch Operations**: Process multiple files in one session
4. **Caching**: Cache formatted results if needed

```python
# Bad: Create new engine each time
def format_bad(content):
    engine = FormatEngine()  # Expensive
    register_all_rules(engine)
    return engine.format(content)

# Good: Reuse engine
engine = FormatEngine()
register_all_rules(engine)

def format_good(content):
    return engine.format(content)
```

## See Also

- [Custom Rules](./01_custom_rules.md)
- [CI Integration](./03_ci_integration.md)
- [Batch Processing](./04_batch_processing.md)
