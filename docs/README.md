# Markdown Formatter Documentation

Welcome to the official documentation for markdown-formatter, a comprehensive Python library for formatting and checking Markdown documents.

## Table of Contents

- [Quick Start](#quick-start)
- [Documentation Structure](#documentation-structure)
- [Installation](#installation)
- [Basic Usage](#basic-usage)
- [Presets](#presets)
- [Rules](#rules)
- [API Reference](#api-reference)
- [Contributing](#contributing)

## Quick Start

### Installation

```bash
pip install markdown-formatter
```

### Basic Usage

```bash
# Format a document
markdown-formatter format document.md --preset standard

# Check without modifying
markdown-formatter format document.md --check

# List available rules
markdown-formatter list-rules

# List available presets
markdown-formatter list-presets
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset

engine = FormatEngine()
engine.register_all()

with open("document.md", "r") as f:
    content = f.read()

result = engine.format(content, **get_preset("standard"))

print(result.formatted)
```

## Documentation Structure

```
docs/
├── README.md                    # This file
│
├── architecture/                # Architecture documentation
│   ├── overview.md              # System architecture overview
│   ├── engine.md                # FormatEngine design
│   ├── rule-system.md           # Rule system architecture
│   ├── preset-system.md         # Preset system design
│   └── data-flow.md             # Data flow and execution
│
├── rules/                       # Rules documentation
│   ├── overview.md              # Rules overview and summary
│   ├── whitespace.md            # Whitespace rules
│   ├── heading.md               # Heading rules
│   ├── list.md                  # List rules
│   ├── blockquote.md            # Blockquote rules
│   ├── code.md                  # Code rules
│   ├── writing.md               # Writing quality rules
│   └── academic.md              # Academic rules
│
├── development/                 # Development guide
│   ├── getting-started.md       # Development setup
│   ├── adding-rules.md          # How to add custom rules
│   ├── testing.md               # Testing guidelines
│   ├── code-style.md            # Code style conventions
│   └── contributing.md          # Contributing guidelines
│
├── api/                         # API reference
│   ├── core.md                  # Core classes
│   ├── rules.md                 # Rules API
│   ├── presets.md               # Presets API
│   ├── exporters.md             # Export functions
│   └── cli.md                   # CLI commands
│
├── use-cases/                   # Use case guides
│   ├── academic-writing.md      # Academic writing guide
│   ├── technical-docs.md        # Technical documentation
│   ├── blog-posts.md            # Blog post formatting
│   ├── ci-cd.md                 # CI/CD integration
│   └── batch-processing.md      # Batch processing
│
├── performance/                 # Performance documentation
│   ├── benchmarks.md            # Benchmarks and metrics
│   ├── optimization.md          # Performance optimization
│   └── large-files.md           # Handling large files
│
├── internals/                   # Internal implementation
│   ├── code-block-protector.md  # Code block protection
│   ├── heading-tree.md          # Heading tree construction
│   ├── diff-computation.md      # Diff computation
│   └── rule-registry.md         # Rule registry system
│
└── reference/                   # Reference manuals
    ├── rule-reference.md        # Complete rule reference
    ├── preset-reference.md      # Preset reference
    ├── option-reference.md      # Configuration options
    └── error-codes.md           # Error codes and messages
```

## Key Concepts

### FormatEngine

The core class that manages rules and performs formatting:

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
engine.register_all()
result = engine.format(content)
```

### Rules

Rules are modular units that perform specific formatting or checking:

```python
from markdown_formatter.rules.whitespace import TrailingSpacesRule

engine = FormatEngine()
engine.register(TrailingSpacesRule())
```

### Presets

Presets are pre-configured rule sets:

```python
from markdown_formatter.presets.definitions import get_preset

config = get_preset("standard")
result = engine.format(content, **config)
```

## Available Presets

| Preset | Description | Rules |
|--------|-------------|-------|
| standard | General purpose with TOC | 10 |
| documentation | Comprehensive technical docs | 12 |
| github | GitHub Flavored Markdown | 10 |
| quality | Quality checks only | 7 |
| writing | Minimal interference for prose | 3 |
| strict | All formatting rules | 11 |
| ieee | IEEE academic papers | 18 |
| acm | ACM academic papers | 18 |
| apa | APA academic papers | 18 |
| spellcheck | English + Chinese spelling | 7 |
| english-spell | English spelling only | 7 |

## Available Rules

### Auto-fix Rules (14)

1. **trailing-spaces** - Remove line trailing spaces
2. **eof-newline** - Ensure file ends with newline
3. **consecutive-blanks** - Limit consecutive blank lines
4. **heading-space** - Ensure space after #
5. **heading-blank-lines** - Add blank lines around headings
6. **heading-toc** - Generate table of contents
7. **list-marker-style** - Unify list markers
8. **list-indent** - Standardize list indentation
9. **blockquote-space** - Ensure space after >
10. **code-fence-style** - Unify code fence style
11. **code-fence-spacing** - Add blank lines around code

### Check Rules (9)

1. **heading-hierarchy** - Check heading level jumps
2. **heading-depth** - Check max heading depth
3. **long-paragraph** - Check paragraph length
4. **unwrapped-code** - Detect code needing blocks
5. **english-spelling** - Check English spelling
6. **chinese-spelling** - Check Chinese spelling
7. **heading-numbering** - Check academic numbering
8. **figure-caption-format** - Check figure captions
9. **table-caption-format** - Check table captions
10. **citation-format** - Check citation format
11. **reference-list-format** - Check reference list
12. **figure-reference** - Check figure references
13. **abstract-format** - Check abstract format
14. **keywords-format** - Check keywords format

## Learning Resources

### For Beginners

1. [Examples](../examples/) - Comprehensive example collection
2. [Quick Start Guide](development/getting-started.md) - Get started quickly
3. [Rules Overview](rules/overview.md) - Understand available rules
4. [API Reference](api/core.md) - Learn the API

### For Intermediate Users

1. [Architecture Overview](architecture/overview.md) - Understand the system
2. [Preset System](architecture/preset-system.md) - Use and customize presets
3. [Use Cases](use-cases/) - Real-world usage examples
4. [Custom Rules](development/adding-rules.md) - Create your own rules

### For Advanced Users

1. [Rule System](architecture/rule-system.md) - Deep dive into rules
2. [Performance](performance/) - Optimization techniques
3. [Internals](internals/) - Implementation details
4. [Contributing](development/contributing.md) - Contribute to the project

## Community

- **GitHub**: [https://github.com/your-org/markdown-formatter](https://github.com/your-org/markdown-formatter)
- **Issues**: [https://github.com/your-org/markdown-formatter/issues](https://github.com/your-org/markdown-formatter/issues)
- **Discussions**: [https://github.com/your-org/markdown-formatter/discussions](https://github.com/your-org/markdown-formatter/discussions)

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Navigation

- [← Back to Main README](../README.md)
- [Examples](../examples/)
- [API Reference](api/core.md)
- [Development Guide](development/getting-started.md)
