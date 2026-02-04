# CLI Reference

Command-line interface for markdown-formatter.

## Installation

```bash
pip install markdown-formatter
```

## Basic Usage

```bash
# Format a file
markdown-formatter format document.md

# Format with preset
markdown-formatter format paper.md --preset ieee

# Check without modifying
markdown-formatter format doc.md --check
```

## Commands

### format

Format markdown files.

```bash
markdown-formatter format [OPTIONS] FILES...
```

#### Arguments

- `FILES...` - One or more markdown files to format

#### Options

| Option | Short | Description |
|--------|-------|-------------|
| `--preset` | `-p` | Preset configuration to use |
| `--check` | `-c` | Check without modifying files |
| `--output` | `-o` | Output file path |
| `--format` | `-f` | Output format (markdown/json/sarif) |
| `--enable` | `-e` | Enable specific rules (overrides preset) |
| `--disable` | `-d` | Disable specific rules |
| `--toc-style` | | TOC style (simple/numbered) |
| `--toc-depth` | | Max TOC depth (default: 3) |
| `--no-toc` | | Disable TOC generation |

#### Presets

Available presets: `standard`, `documentation`, `github`, `quality`, `writing`, `strict`, `ieee`, `acm`, `apa`, `spellcheck`, `english-spell`

#### Examples

```bash
# Format with standard preset
markdown-formatter format README.md --preset standard

# Format with IEEE preset for academic papers
markdown-formatter format paper.md --preset ieee

# Check without modifying
markdown-formatter format doc.md --check

# Generate JSON report
markdown-formatter format doc.md --format json --output report.json

# Generate SARIF for CI/CD
markdown-formatter format doc.md --format sarif --output results.sarif

# Enable specific rules only
markdown-formatter format doc.md --enable trailing-spaces --enable heading-space

# Disable specific rules
markdown-formatter format doc.md --disable heading-toc

# Custom TOC settings
markdown-formatter format doc.md --toc-style numbered --toc-depth 4

# Disable TOC generation
markdown-formatter format doc.md --no-toc
```

---

### list-rules

List all available rules.

```bash
markdown-formatter list-rules
```

#### Output Example

```
Available Rules:

WHITESPACE:
  trailing-spaces       (enabled) - Remove trailing spaces from lines
  eof-newline           (enabled) - Ensure file ends with a single newline
  consecutive-blanks    (enabled) - Limit consecutive blank lines

HEADING:
  heading-space         (enabled) - Ensure space after # in headings
  heading-blank-lines   (enabled) - Standardize blank lines around headings
  heading-hierarchy     (disabled) - Validate heading level continuity
  heading-toc           (enabled) - Generate or validate table of contents

LIST:
  list-marker-style     (enabled) - Unify unordered list markers to -
  list-indent           (disabled) - Standardize list indentation

BLOCKQUOTE:
  blockquote-space      (enabled) - Ensure space after > in blockquotes

CODE:
  code-fence-style      (enabled) - Unify code fence style
  code-fence-spacing    (enabled) - Add blank lines around code fences
  unwrapped-code        (enabled) - Detect code needing blocks

WRITING:
  heading-depth         (disabled) - Check heading depth
  long-paragraph        (disabled) - Check paragraph length
  english-spelling      (disabled) - Check English spelling
  chinese-spelling      (disabled) - Check Chinese spelling

ACADEMIC:
  heading-numbering     (disabled) - Check heading numbering consistency
  figure-caption-format (disabled) - Check figure caption format
  table-caption-format  (disabled) - Check table caption format
  citation-format       (disabled) - Check citation format (IEEE/ACM/APA)
  reference-list-format (disabled) - Check reference list format
  figure-reference      (disabled) - Check figure reference order
  abstract-format       (disabled) - Check abstract section format
  keywords-format       (disabled) - Check keywords section format
```

---

### list-presets

List all available presets.

```bash
markdown-formatter list-presets
```

#### Output Example

```
Available Presets:

Standard    (standard)
  Description: Balanced rules for most use cases with TOC generation
  Rules: 10

Documentation (documentation)
  Description: Full documentation preset with hierarchy validation and TOC
  Rules: 12

GitHub      (github)
  Description: GitHub Flavored Markdown style
  Rules: 10

Quality     (quality)
  Description: Writing-quality checks with safe fixes
  Rules: 7

Writing     (writing)
  Description: Minimal rules for prose and articles
  Rules: 4

Strict      (strict)
  Description: All rules for technical docs
  Rules: 10

IEEE        (ieee)
  Description: Academic preset for IEEE submissions
  Rules: 18

ACM         (acm)
  Description: Academic preset for ACM submissions
  Rules: 18

APA         (apa)
  Description: Academic preset for APA style papers
  Rules: 18

Spell Check (spellcheck)
  Description: Enable both English and Chinese spelling checks
  Rules: 7

English Spell (english-spell)
  Description: Enable English spelling check only
  Rules: 7
```

---

### echo

Format content from command line and print result.

```bash
markdown-formatter echo [OPTIONS] CONTENT
```

#### Arguments

- `CONTENT` - Markdown content to format

#### Options

| Option | Short | Description |
|--------|-------|-------------|
| `--preset` | `-p` | Preset to use |

#### Examples

```bash
# Format a heading
markdown-formatter echo "#Title   " --preset standard
# Output: # Title

# Format a list
markdown-formatter echo "* Item one\n* Item two" --preset standard
# Output:
# - Item one
# - Item two
```

---

## Output Formats

### Markdown (default)

Human-readable report.

```bash
markdown-formatter format doc.md --format markdown
```

```
document.md: OK
```

Or with issues:

```
--- document.md ---

# Formatting Report

## Issues Found

### Warning: Heading depth exceeds maximum
- **Line:** 15
- **Message:** Heading depth 5 exceeds maximum of 4
```

---

### JSON

Machine-readable JSON.

```bash
markdown-formatter format doc.md --format json --output report.json
```

```json
{
  "has_changes": false,
  "changed_lines": [],
  "applied_rules": ["trailing-spaces"],
  "lint_results": []
}
```

---

### SARIF

Static Analysis Results Interchange Format for CI/CD.

```bash
markdown-formatter format doc.md --format sarif --output results.sarif
```

Useful for GitHub Actions, GitLab CI, etc.

---

## Use Cases

### Format README

```bash
# Basic formatting
markdown-formatter format README.md --preset standard

# GitHub style (no TOC)
markdown-formatter format README.md --preset github
```

---

### Check Before Commit

```bash
# Check without modifying
markdown-formatter format **/*.md --check --preset quality

# Exit code 1 if issues found
if markdown-formatter format doc.md --check; then
    echo "No issues"
else
    echo "Issues found"
fi
```

---

### Academic Paper

```bash
# Check IEEE paper
markdown-formatter format paper.md --check --preset ieee

# Format APA paper
markdown-formatter format paper.md --preset apa
```

---

### Generate Reports

```bash
# JSON report for processing
markdown-formatter format doc.md --format json --output report.json

# SARIF for CI/CD
markdown-formatter format doc.md --format sarif --output results.sarif
```

---

### Custom Rules

```bash
# Only specific rules
markdown-formatter format doc.md --enable trailing-spaces --enable heading-space

# Exclude specific rules
markdown-formatter format doc.md --disable heading-toc --disable list-indent
```

---

### Custom TOC

```bash
# Numbered TOC
markdown-formatter format doc.md --toc-style numbered

# Deeper TOC
markdown-formatter format doc.md --toc-depth 5

# No TOC
markdown-formatter format doc.md --no-toc
```

---

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success (no issues in check mode) |
| 1 | Issues found (check mode) or error occurred |

---

## Configuration File

### Create Config

Create `.markdown-formatter.json`:

```json
{
  "preset": "standard",
  "options": {
    "list_marker": "-",
    "max_consecutive_blank_lines": 1,
    "toc_style": "simple",
    "toc_max_depth": 3
  }
}
```

### Use Config

```bash
# Reads .markdown-formatter.json
markdown-formatter format doc.md
```

---

## Pre-commit Integration

### Install Pre-commit

```bash
pip install pre-commit
```

### .pre-commit-config.yaml

```yaml
repos:
  - repo: https://github.com/your-org/markdown-formatter
    rev: v0.1.0
    hooks:
      - id: markdown-formatter
        args: [--preset, standard]
      - id: markdown-formatter
        name: markdown-formatter-check
        args: [--check, --preset, quality]
```

### Install Hooks

```bash
pre-commit install
```

---

## CI/CD Integration

### GitHub Actions

```yaml
name: Lint Markdown

on: [push, pull_request]

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install markdown-formatter
        run: pip install markdown-formatter

      - name: Lint Markdown files
        run: |
          markdown-formatter format **/*.md --check --preset quality

      - name: Generate SARIF
        if: always()
        run: |
          markdown-formatter format **/*.md --format sarif --output results.sarif

      - name: Upload SARIF
        if: always()
        uses: github/codeql-action/upload-sarif@v2
        with:
          sarif_file: results.sarif
```

---

### GitLab CI

```yaml
lint:
  image: python:3.11
  script:
    - pip install markdown-formatter
    - markdown-formatter format **/*.md --check --preset quality
  allow_failure: true
```

---

## Performance

### Large Files

For large files, consider:

```bash
# Check only (faster)
markdown-formatter format large.md --check

# Use minimal preset
markdown-formatter format large.md --preset writing
```

### Batch Processing

```bash
# Format all Markdown files
find . -name "*.md" -exec markdown-formatter format {} \;

# Parallel processing (GNU parallel)
find . -name "*.md" | parallel markdown-formatter format {}
```

---

## See Also

- [Core API](./core.md) - Python API
- [Presets](./presets.md) - Preset configurations
- [Rules](./rules.md) - Rule reference
- [Examples](../../examples/) - Usage examples
