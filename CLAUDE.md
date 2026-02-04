# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

### Installation
```bash
uv sync                             # Install all dependencies
uv sync --extra dev                 # With development dependencies (pytest, pytest-cov)
uv sync --extra spell               # With spell checking support (pyspellchecker)
```

### Testing
```bash
uv run pytest                       # Run all tests
uv run pytest tests/test_engine.py -v  # Run specific test file
uv run pytest --cov=markdown_formatter  # With coverage report
```

### Running the Formatter
```bash
# CLI entry point
uv run markdown-formatter format doc.md

# Python module entry point
uv run python -m markdown_formatter format doc.md

# With preset
uv run python -m markdown_formatter format doc.md --preset ieee

# Check without modifying (exits non-zero on issues)
uv run python -m markdown_formatter format doc.md --check
```

## Architecture

This is a **rule-based Markdown formatter** with a pluggable architecture. The core design separates orchestration (engine), business logic (rules), and configuration (presets).

### Key Components

**FormatEngine** (`markdown_formatter/core/engine.py`)
- Central orchestrator that manages rule execution
- Executes fix rules in a **strict predefined order** to avoid conflicts
- Executes lint rules after fixes (they detect but don't modify)
- Maintains a `RuleRegistry` for rule lookup and management

**Rule System** (`markdown_formatter/rules/`)
- All rules extend `BaseRule` from `rules/base.py`
- Each rule implements `fix(content, options) -> str` and/or `lint(content, options) -> List[LintResult]`
- Rules are categorized: WHITESPACE, HEADING, LIST, BLOCKQUOTE, CODE, WRITING, ACADEMIC
- Each rule has an ID, name, description, category, and enabled flag

**Critical Execution Order** (engine.py:54-73)
Fix rules execute in this order to prevent conflicts:
1. **Code blocks first** (`code-fence-style`, `code-fence-spacing`) - protect content
2. **Line-level whitespace** (`trailing-spaces`)
3. **Headings** (`heading-space`, `heading-blank-lines`, `heading-toc`)
4. **Lists** (`list-marker-style`, `list-indent`)
5. **Blockquotes** (`blockquote-space`)
6. **Paragraph-level** (`consecutive-blanks`, `eof-newline`) - last to avoid conflicts

**Code Block Protection** (`markdown_formatter/utils/code_block.py`)
- `CodeBlockProtector` extracts code blocks, replaces with placeholders, processes, then restores
- Prevents rules from modifying code content during formatting
- Used by rules that need to process content line-by-line

**Presets** (`markdown_formatter/presets/definitions.py`)
- Pre-configured rule sets and options for different use cases
- 11 presets: standard, documentation, github, quality, writing, strict, ieee, acm, apa, spellcheck, english-spell
- Each preset defines enabled rules and all rule options (list markers, heading styles, citation styles, etc.)
- Use `get_preset(name)` to get preset configuration

### Entry Points

- **CLI**: `markdown_formatter/cli.py` - Click-based interface
- **Module**: `markdown_formatter/__main__.py` - Entry for `python -m markdown_formatter`
- **Public API**: `markdown_formatter/__init__.py` exports `FormatEngine` and models

### Rule Categories

| Category | File | Example Rules |
|----------|------|---------------|
| WHITESPACE | `whitespace.py` | trailing-spaces, eof-newline, consecutive-blanks |
| HEADING | `heading.py` | heading-space, heading-blank-lines, heading-toc, heading-hierarchy |
| LIST | `list.py` | list-marker-style, list-indent |
| BLOCKQUOTE | `blockquote.py` | blockquote-space |
| CODE | `code.py` | code-fence-style, code-fence-spacing, unwrapped-code |
| WRITING | `writing.py` | heading-depth, long-paragraph, english-spelling, chinese-spelling |
| ACADEMIC | `academic.py` | heading-numbering, figure-caption-format, citation-format, abstract-format |

### Adding a New Rule

1. Create rule class in appropriate `rules/*.py` file:
```python
from .base import BaseRule
from ..core.models import RuleCategory

class MyRule(BaseRule):
    def __init__(self):
        super().__init__(
            rule_id="my-rule",
            name="My Rule",
            description="What it does",
            category=RuleCategory.WHITESPACE,
            enabled=True,  # Default enabled state
        )

    def fix(self, content: str, options) -> str:
        # Return modified content
        return content

    def lint(self, content: str, options, changed_lines=None) -> List[LintResult]:
        # Return list of LintResult
        return []
```

2. Export it in the category's `rules/__init__.py`

3. Add to `register_all_rules()` in `presets/definitions.py`

4. Add to `RULE_ORDER` in `core/engine.py` if it has a `fix()` method

5. Add to appropriate presets in `presets/definitions.py`

### Models (`markdown_formatter/core/models.py`)

- `FormatResult`: Contains original/formatted content, applied rules, lint results, changed lines
- `LintResult`: Represents a single lint issue (line, message, severity, rule_id)
- `RuleOptions`: All configurable options for rules (thresholds, styles, flags)
- `RuleCategory`: Enum of rule categories

### Exporters (`markdown_formatter/exporters/`)

Results can be exported in multiple formats:
- `markdown_exporter.py`: Human-readable diff format
- `json_exporter.py`: Structured JSON
- `sarif_exporter.py`: SARIF format for CI/CD integration

## Key Implementation Notes

- **Spell checking** requires optional `pyspellchecker` dependency - install with `. [spell]`
- **Academic presets** (ieee, acm, apa) include citation format validation and figure/table caption checking
- **TOC generation** via `heading-toc` rule - generates table of contents after heading formatting
- **Heading hierarchy validation** via `heading-hierarchy` rule - ensures proper heading depth progression
- **Changed lines tracking** via `utils/diff.py` - enables focused linting on modified content
