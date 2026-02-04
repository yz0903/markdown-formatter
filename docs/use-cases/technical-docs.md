# Technical Documentation

Guide to using markdown-formatter for technical documentation.

## Overview

Technical documentation requires consistent formatting, clear structure, and proper code examples. The `documentation` preset is designed for this use case.

## Quick Start

```bash
# Format documentation
markdown-formatter format README.md --preset documentation

# Check documentation
markdown-formatter format docs/**/*.md --check --preset documentation

# Format all docs
find docs -name "*.md" -exec markdown-formatter format {} \;
```

## Documentation Preset

### Included Rules

- ✅ Trailing spaces
- ✅ EOF newline
- ✅ Consecutive blanks
- ✅ Heading space
- ✅ Heading blank lines
- ✅ Heading hierarchy validation
- ✅ TOC generation
- ✅ List marker style
- ✅ List indentation
- ✅ Blockquote space
- ✅ Code fence style
- ✅ Code fence spacing
- ✅ Unwrapped code detection

### Settings

```python
from markdown_formatter.presets.definitions import get_preset

config = get_preset("documentation")
```

- TOC min headings: 3
- TOC max depth: 3
- TOC style: simple
- List marker: `-`
- List indent: 2 spaces

---

## Documentation Structure

### Recommended Layout

```markdown
# Project Name

## Table of Contents

<!-- Auto-generated -->

## Overview

Brief project description.

## Installation

```bash
pip install project-name
```

## Quick Start

```python
import project_name

# Your code here
```

## Usage

### Basic Usage

### Advanced Usage

## API Reference

### Functions

### Classes

## Configuration

## Examples

## Troubleshooting

## Contributing

## License
```

---

## Best Practices

### 1. Use Numbered TOC for Long Docs

```bash
markdown-formatter format guide.md --toc-style numbered --toc-depth 4
```

---

### 2. Validate Heading Hierarchy

The documentation preset checks for:

- First heading is H1
- No level skipping (H1 → H3 is invalid)
- Proper nesting

```python
result = engine.format(docs_content, **get_preset("documentation"))

# Check for hierarchy issues
for issue in result.lint_results:
    if issue.rule_id == "heading-hierarchy":
        print(f"Line {issue.line}: {issue.message}")
```

---

### 3. Detect Unwrapped Code

The `unwrapped-code` rule detects code that should be in code blocks:

```markdown
To install the package:

pip install markdown-formatter  # ⚠️ Should be in code block
```

**Fix:**

```markdown
To install the package:

```bash
pip install markdown-formatter
```
```

---

### 4. Consistent Code Fences

```markdown
# Good
```python
def hello():
    print("Hello")
```

# Avoid (inconsistent)
~~~python
def hello():
    print("Hello")
~~~
```

The `code-fence-style` rule normalizes all to backticks.

---

### 5. Proper Code Block Spacing

```markdown
# Good
Text before code.

```python
code here
```

Text after code.

# Missing spacing
Text before code.
```python
code here
```
Text after code.
```

The `code-fence-spacing` rule adds proper spacing.

---

## API Documentation

### Function Documentation

```markdown
### `format(content: str, **options) -> FormatResult`

Format markdown content.

**Parameters:**

- `content` (str): Markdown content to format
- `**options`: Formatting options

**Returns:** `FormatResult` object

**Example:**

```python
result = engine.format(content, list_marker="*")
```

**Raises:**

- `ValueError`: If unknown rule ID
```

---

### Class Documentation

```markdown
## FormatEngine

Main formatter engine.

### Constructor

```python
FormatEngine()
```

Create a new engine instance.

### Methods

#### `register(rule: BaseRule)`

Register a single rule.

**Parameters:**
- `rule` (BaseRule): Rule instance to register

**Raises:**
- `ValueError`: If rule ID already registered

#### `format(content: str, **options) -> FormatResult`

Format markdown content.

[...]
```

---

## Configuration Examples

### README

```markdown
# Project Name

[![License](license.svg)](LICENSE)

## Overview

## Installation

\`\`\`bash
pip install project-name
\`\`\`

## Quick Start

\`\`\`python
import project_name

project_name.run()
\`\`\`

## Documentation

- [User Guide](docs/user-guide.md)
- [API Reference](docs/api.md)

## Contributing

## License
```

---

### Multi-File Documentation

```
docs/
├── README.md                    # Main landing
├── installation.md              # Installation guide
├── quick-start.md               # Quick start
├── user-guide/
│   ├── overview.md
│   ├── configuration.md
│   └── examples.md
├── api/
│   ├── core.md
│   ├── rules.md
│   └── presets.md
└── contributing.md
```

Format all:

```bash
markdown-formatter format docs/**/*.md --preset documentation
```

---

## Python API Usage

### Batch Processing

```python
from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

engine = FormatEngine()
register_all_rules(engine)

config = get_preset("documentation")

# Process all markdown files
for md_file in Path("docs").rglob("*.md"):
    content = md_file.read_text(encoding="utf-8")
    result = engine.format(content, **config)

    # Save formatted content
    md_file.write_text(result.formatted, encoding="utf-8")

    # Report issues
    if result.lint_results:
        print(f"{md_file}: Issues found")
        for issue in result.lint_results:
            print(f"  Line {issue.line}: {issue.message}")
```

---

### Validate Before Build

```python
def validate_docs(docs_dir: str) -> bool:
    """Validate all documentation. Returns True if all OK."""
    engine = FormatEngine()
    register_all_rules(engine)

    config = get_preset("documentation")
    has_issues = False

    for md_file in Path(docs_dir).rglob("*.md"):
        content = md_file.read_text(encoding="utf-8")
        result = engine.format(content, **config)

        if result.lint_results:
            print(f"{md_file}:")
            for issue in result.lint_results:
                print(f"  Line {issue.line}: {issue.message}")
            has_issues = True

    return not has_issues

# Use
if not validate_docs("docs"):
    print("Documentation has issues!")
    exit(1)
```

---

## CI/CD Integration

### GitHub Actions

```yaml
name: Check Documentation

on: [push, pull_request]

jobs:
  lint-docs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install markdown-formatter
        run: pip install markdown-formatter

      - name: Check documentation formatting
        run: |
          markdown-formatter format docs/**/*.md --check --preset documentation

      - name: Generate SARIF
        if: always()
        run: |
          markdown-formatter format docs/**/*.md --format sarif --output docs.sarif

      - name: Upload SARIF
        uses: github/codeql-action/upload-sarif@v2
        with:
          sarif_file: docs.sarif
```

---

### Pre-commit Hook

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/your-org/markdown-formatter
    rev: v0.1.0
    hooks:
      - id: markdown-formatter
        name: Format documentation
        files: ^docs/.*\.md$
        args: [--preset, documentation]
```

---

## MkDocs Integration

### Hook Before Build

```python
# hooks.py
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

def on_files(source_files, **kwargs):
    """Format files before build."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset("documentation")

    for file in source_files:
        if file.src_path.endswith(".md"):
            full_path = file.abs_src_path
            content = Path(full_path).read_text(encoding="utf-8")
            result = engine.format(content, **config)
            Path(full_path).write_text(result.formatted, encoding="utf-8")
```

```yaml
# mkdocs.yml
hooks:
  - hooks.py
```

---

## Docusaurus Integration

### Format Before Build

```bash
# Add to package.json scripts
{
  "scripts": {
    "format:docs": "markdown-formatter format docs/**/*.md --preset documentation",
    "prebuild": "npm run format:docs",
    "build": "docusaurus build"
  }
}
```

---

## Version Control

### Git Workflow

```bash
# Format before commit
git add .
markdown-formatter format docs/**/*.md --preset documentation
git commit -m "docs: format documentation"

# Check CI
git push
```

### Pre-commit Hook

```bash
#!/bin/bash
# .git/hooks/pre-commit

# Check for formatting issues
if ! markdown-formatter format docs/**/*.md --check --preset documentation; then
    echo "Documentation formatting issues found. Run:"
    echo "  markdown-formatter format docs/**/*.md --preset documentation"
    exit 1
fi
```

---

## Advanced Topics

### Cross-References

```markdown
See [Installation](installation.md) for setup instructions.

The [`format()`](api/core.md#format) function formats content.

For more, see [User Guide](user-guide/overview.md).
```

---

### Inline Code

```markdown
Use the `FormatEngine` class to format content.

Run with `--preset` flag.
```

---

### Code Block Syntax

```markdown
```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(content)
```
```

Always specify language for syntax highlighting.

---

### Admonitions

```markdown
> **Note:** This is important information.

> **Warning:** Be careful with this option.

> **Tip:** Use the `--check` flag first.
```

---

## See Also

- [CLI Reference](../api/cli.md) - Command-line usage
- [API Reference](../api/core.md) - Python API
- [Presets](../api/presets.md) - Preset configurations
- [Documentation Example](../../examples/real-world/02_api_documentation.md) - Complete example
