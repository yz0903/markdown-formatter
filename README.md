# Python Markdown Formatter

A powerful Markdown formatter and linter with academic writing support.

## Features

- **14 Auto-fix Rules**: Automatically fix common formatting issues
- **9+ Lint Rules**: Detect writing quality and academic formatting issues
- **11 Presets**: Pre-configured styles (Standard, GitHub, IEEE, ACM, APA, Spellcheck, etc.)
- **CLI & Library**: Use as command-line tool or Python library
- **Export Formats**: JSON, Markdown, SARIF

## Documentation

- **[Full Documentation](./docs/)** - Complete API and architecture docs
- **[Examples](./examples/)** - 70+ example files demonstrating all features
- **[CLI Reference](./docs/api/cli.md)** - Complete CLI documentation
- **[Development Guide](./docs/development/)** - Contributing and extending

## Installation

```bash
# Install in editable mode for development
pip install -e .

# Or install from directory
cd markdown_formatter
pip install -e .
```

## Quick Start

### CLI Usage

```bash
# Format a file
markdown-formatter format document.md

# Use a preset
markdown-formatter format paper.md --preset ieee

# Check without modifying (exits with non-zero on issues)
markdown-formatter format paper.md --check --preset apa

# Export report to JSON
markdown-formatter format doc.md --format json --output report.json

# List all rules
markdown-formatter list-rules

# List all presets
markdown-formatter list-presets

# Enable/disable specific rules
markdown-formatter format doc.md --enable trailing-spaces --disable list-indent
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset

# Create engine and register rules
engine = FormatEngine()
from markdown_formatter.presets.definitions import register_all_rules
register_all_rules(engine)

# Load preset
preset = get_preset("ieee")

# Format content
with open("paper.md") as f:
    content = f.read()

result = engine.format(content, **preset)

print(f"Applied rules: {result.applied_rules}")
print(f"Issues found: {len(result.lint_results)}")
print(result.formatted)
```

## Rules

### Fix Rules (10)

| Rule ID | Description | Default Enabled |
|---------|-------------|-----------------|
| `trailing-spaces` | Remove trailing spaces from lines | Yes |
| `eof-newline` | Ensure file ends with a single newline | Yes |
| `consecutive-blanks` | Limit consecutive blank lines | Yes |
| `heading-space` | Ensure space after `#` in headings | Yes |
| `heading-blank-lines` | Standardize blank lines around headings | Yes |
| `list-marker-style` | Unify unordered list markers to `-` | Yes |
| `list-indent` | Standardize list indentation (aggressive) | No |
| `blockquote-space` | Ensure space after `>` in blockquotes | Yes |
| `code-fence-style` | Unify code fence style to ` ``` ` | Yes |
| `code-fence-spacing` | Add blank lines around code blocks | Yes |

### Lint Rules (9)

| Rule ID | Description | Default Enabled |
|---------|-------------|-----------------|
| `heading-depth` | Check heading depth (default max 4) | No |
| `long-paragraph` | Check paragraph length (default max 800 chars) | No |
| `heading-numbering` | Validate numbered heading structure | No |
| `figure-caption-format` | Check figure caption format | No |
| `table-caption-format` | Check table caption format | No |
| `citation-format` | Validate citation style (IEEE/ACM/APA) | No |
| `reference-list-format` | Check reference list format | No |
| `figure-reference` | Validate figure reference order | No |
| `abstract-format` | Validate abstract section exists | No |
| `keywords-format` | Validate keywords section exists | No |

## Presets

| Preset | Description | Rules Count |
|--------|-------------|-------------|
| `standard` | Balanced for most use cases | 9 |
| `github` | GitHub Flavored Markdown style | 10 |
| `quality` | Writing quality checks with safe fixes | 6 |
| `writing` | Minimal rules for prose and articles | 3 |
| `strict` | All rules for technical docs | 10 |
| `ieee` | Academic preset for IEEE submissions | 18 |
| `acm` | Academic preset for ACM submissions | 18 |
| `apa` | Academic preset for APA style papers | 18 |

### Preset Details

**Standard**: Good balance of formatting rules for general use.

**GitHub**: Optimized for GitHub Flavored Markdown, includes list indentation.

**Quality**: Focuses on writing quality checks with minimal formatting changes.

**Writing**: Minimal interference, only fixes critical issues.

**Strict**: All base rules enabled for technical documentation.

**IEEE**: Full academic format with IEEE citation style and figure/table formatting.

**ACM**: Full academic format with ACM citation style.

**APA**: Full academic format with APA author-year citation style.

## Testing

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_engine.py -v

# Run with coverage
pytest --cov=markdown_formatter
```

## Development

```bash
# Install with dev dependencies
pip install -e ".[dev]"

# Run formatter on examples
python -m markdown_formatter format examples/sample.md

# Run with preset
python -m markdown_formatter format examples/academic_sample.md --preset ieee --check
```

## Project Structure

```
markdown_formatter/
├── README.md                # This file
├── docs/                    # Complete documentation (39+ files)
│   ├── README.md            # Documentation index
│   ├── architecture/        # Architecture docs
│   ├── api/                 # API reference
│   ├── rules/               # Rule documentation
│   └── ...
├── examples/                # 70+ example files
│   ├── README.md            # Examples index
│   ├── basic/               # Basic rule examples (4)
│   ├── heading/             # Heading examples (6)
│   ├── list/                # List examples (4)
│   ├── code/                # Code examples (4)
│   ├── writing/             # Writing examples (5)
│   ├── academic/            # Academic examples (12)
│   ├── presets/             # Preset examples (11)
│   ├── real-world/          # Real-world scenarios (5)
│   └── advanced/            # Advanced usage (4)
├── markdown_formatter/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── core/
│   │   ├── engine.py
│   │   ├── models.py
│   │   └── registry.py
│   ├── rules/
│   │   ├── base.py
│   │   ├── whitespace.py
│   │   ├── heading.py
│   │   ├── list.py
│   │   ├── blockquote.py
│   │   ├── code.py
│   │   ├── writing.py
│   │   └── academic.py
│   ├── presets/
│   │   └── definitions.py
│   ├── exporters/
│   └── utils/
└── tests/
    ├── conftest.py
    ├── test_engine.py
    └── test_rules/
```

## License

MIT
