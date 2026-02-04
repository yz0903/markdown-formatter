# Markdown Formatter Examples

This directory contains comprehensive examples demonstrating all rules, presets, and use cases for the markdown-formatter library.

## Directory Structure

```
examples/
├── README.md              # This file
├── sample.md              # Basic sample document
├── academic_sample.md     # Academic paper sample
│
├── basic/                 # Basic rule examples (4 files)
│   ├── 01_trailing_spaces.md
│   ├── 02_eof_newline.md
│   ├── 03_consecutive_blanks.md
│   └── 04_whitespace_combined.md
│
├── heading/               # Heading rule examples (6 files)
│   ├── 01_heading_space.md
│   ├── 02_heading_blank_lines.md
│   ├── 03_heading_hierarchy.md
│   ├── 04_heading_toc_simple.md
│   ├── 05_heading_toc_numbered.md
│   └── 06_heading_combined.md
│
├── list/                  # List rule examples (4 files)
│   ├── 01_list_marker_style.md
│   ├── 02_list_indent.md
│   ├── 03_nested_lists.md
│   └── 04_mixed_lists.md
│
├── blockquote/            # Blockquote examples (1 file)
│   └── 01_blockquote_space.md
│
├── code/                  # Code rule examples (4 files)
│   ├── 01_code_fence_style.md
│   ├── 02_code_fence_spacing.md
│   ├── 03_unwrapped_code.md
│   └── 04_code_combined.md
│
├── writing/               # Writing quality examples (5 files)
│   ├── 01_heading_depth.md
│   ├── 02_long_paragraph.md
│   ├── 03_english_spelling.md
│   ├── 04_chinese_spelling.md
│   └── 05_writing_combined.md
│
├── academic/              # Academic rule examples (12 files)
│   ├── 01_heading_numbering.md
│   ├── 02_figure_caption.md
│   ├── 03_table_caption.md
│   ├── 04_citation_format_ieee.md
│   ├── 05_citation_format_acm.md
│   ├── 06_citation_format_apa.md
│   ├── 07_reference_list.md
│   ├── 08_figure_reference.md
│   ├── 09_abstract_keywords.md
│   ├── 10_ieee_paper.md
│   ├── 11_acm_paper.md
│   └── 12_apa_paper.md
│
├── presets/               # Preset examples (11 files)
│   ├── 01_standard.md
│   ├── 02_documentation.md
│   ├── 03_github.md
│   ├── 04_quality.md
│   ├── 05_writing.md
│   ├── 06_strict.md
│   ├── 07_ieee.md
│   ├── 08_acm.md
│   ├── 09_apa.md
│   ├── 10_spellcheck.md
│   └── 11_english_spell.md
│
├── real-world/            # Real-world scenarios (5 files)
│   ├── 01_technical_blog_post.md
│   ├── 02_api_documentation.md
│   ├── 03_readme_file.md
│   ├── 04_research_paper.md
│   └── 05_course_notes.md
│
└── advanced/              # Advanced usage (4 files)
    ├── 01_custom_rules.md
    ├── 02_python_api_usage.md
    ├── 03_ci_integration.md
    └── 04_batch_processing.md
```

## Quick Start

### Try a Basic Example

```bash
# Format with standard preset
markdown-formatter format examples/sample.md --preset standard

# Check a heading example
markdown-formatter format examples/heading/01_heading_space.md --check

# Try an academic preset
markdown-formatter format examples/academic/10_ieee_paper.md --preset ieee
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset

engine = FormatEngine()
engine.register_all()

# Read an example
with open("examples/sample.md", "r") as f:
    content = f.read()

# Format it
result = engine.format(content, **get_preset("standard"))

print(result.formatted)
```

## Examples by Category

### Basic Rules (24 files)

Learn the fundamentals:

- [Whitespace Rules](basic/) - Clean up spaces and blank lines
- [Heading Rules](heading/) - Format headings and generate TOC
- [List Rules](list/) - Standardize lists and indentation
- [Blockquote Rules](blockquote/) - Format blockquotes
- [Code Rules](code/) - Handle code blocks
- [Writing Rules](writing/) - Check writing quality

### Academic Rules (12 files)

Academic writing essentials:

- [Heading Numbering](academic/01_heading_numbering.md) - IEEE/ACM/APA numbering
- [Figure & Table Captions](academic/02_figure_caption.md) - Format captions
- [Citation Formats](academic/04_citation_format_ieee.md) - IEEE/ACM/APA citations
- [Complete Papers](academic/10_ieee_paper.md) - Full paper examples

### Presets (11 files)

Ready-to-use configurations:

- [standard](presets/01_standard.md) - Balanced, with TOC
- [documentation](presets/02_documentation.md) - Comprehensive docs
- [github](presets/03_github.md) - GitHub Flavored Markdown
- [quality](presets/04_quality.md) - Quality checks
- [ieee/acm/apa](presets/07_ieee.md) - Academic formats

### Real-World Scenarios (5 files)

Practical examples:

- [Technical Blog](real-world/01_technical_blog_post.md)
- [API Documentation](real-world/02_api_documentation.md)
- [README File](real-world/03_readme_file.md)
- [Research Paper](real-world/04_research_paper.md)
- [Course Notes](real-world/05_course_notes.md)

### Advanced Usage (4 files)

Power user features:

- [Custom Rules](advanced/01_custom_rules.md) - Create your own rules
- [Python API](advanced/02_python_api_usage.md) - Programmatic usage
- [CI Integration](advanced/03_ci_integration.md) - GitHub Actions, etc.
- [Batch Processing](advanced/04_batch_processing.md) - Process multiple files

## Rule Reference

### Auto-fix Rules (14 rules)

These rules automatically fix issues:

| Rule | Description | Category |
|------|-------------|----------|
| trailing-spaces | Remove line trailing spaces | whitespace |
| eof-newline | Ensure file ends with newline | whitespace |
| consecutive-blanks | Limit blank lines to 1 | whitespace |
| heading-space | Ensure space after # | heading |
| heading-blank-lines | Add blank lines around headings | heading |
| heading-toc | Generate table of contents | heading |
| list-marker-style | Unify list markers | list |
| list-indent | Standardize list indentation | list |
| blockquote-space | Ensure space after > | blockquote |
| code-fence-style | Unify code fence style | code |
| code-fence-spacing | Add blank lines around code | code |

### Check-only Rules (9 rules)

These rules detect issues but don't auto-fix:

| Rule | Description | Category |
|------|-------------|----------|
| heading-hierarchy | Check heading level jumps | heading |
| heading-depth | Check max heading depth | writing |
| long-paragraph | Check paragraph length | writing |
| unwrapped-code | Detect code needing blocks | code |
| english-spelling | Check English spelling | writing |
| chinese-spelling | Check Chinese spelling | writing |
| heading-numbering | Check academic numbering | academic |
| figure-caption-format | Check figure captions | academic |
| table-caption-format | Check table captions | academic |
| citation-format | Check citation format | academic |
| reference-list-format | Check reference list | academic |
| figure-reference | Check figure references | academic |
| abstract-format | Check abstract format | academic |
| keywords-format | Check keywords format | academic |

## Presets Summary

| Preset | Rules | Use Case |
|--------|-------|----------|
| standard | 10 | General purpose with TOC |
| documentation | 12 | Technical documentation |
| github | 10 | GitHub/GitLab Markdown |
| quality | 7 | Quality checks only |
| writing | 3 | Minimal interference |
| strict | 11 | All formatting rules |
| ieee | 18 | IEEE academic papers |
| acm | 18 | ACM academic papers |
| apa | 18 | APA academic papers |
| spellcheck | 7 | English + Chinese spell check |
| english-spell | 7 | English spell check only |

## Learning Path

### Beginner

1. Start with [basic/01_trailing_spaces.md](basic/01_trailing_spaces.md)
2. Try [basic/04_whitespace_combined.md](basic/04_whitespace_combined.md)
3. Explore [presets/01_standard.md](presets/01_standard.md)

### Intermediate

1. Learn [heading/](heading/) rules
2. Study [list/](list/) formatting
3. Try [code/](code/) rules
4. Use [presets/02_documentation.md](presets/02_documentation.md)

### Advanced

1. Master [academic/](academic/) rules
2. Create [real-world/](real-world/) examples
3. Build [advanced/](advanced/) solutions
4. Customize presets

## Contributing

Found an issue or want to add an example?

1. Check existing examples first
2. Follow the example template
3. Include input/output comparison
4. Add usage instructions
5. Submit a pull request

## License

These examples are part of the markdown-formatter project.
See the main LICENSE file for details.
