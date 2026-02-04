---
preset: ieee
description: Academic preset for IEEE submissions
rules: 18
difficulty: advanced
tags: [preset, academic, ieee]
---

# IEEE Preset Example

## Preset Description

The `ieee` preset is designed for IEEE-format academic papers. It includes all formatting rules plus IEEE-specific citation and heading numbering validation.

## Enabled Rules

### Basic Formatting (11 rules)

| Rule ID | Description |
|---------|-------------|
| trailing-spaces | Remove trailing spaces |
| eof-newline | Ensure file ends with newline |
| consecutive-blanks | Limit blank lines to 1 |
| heading-space | Ensure space after # |
| heading-blank-lines | Standardize blank lines around headings |
| list-marker-style | Unify list markers to `-` |
| list-indent | Standardize list indentation |
| blockquote-space | Ensure space after > |
| code-fence-style | Unify code fence style |
| code-fence-spacing | Add blank lines around code blocks |
| heading-depth | Check max heading depth (4) |

### Academic Rules (7 rules)

| Rule ID | Description |
|---------|-------------|
| **heading-numbering** | **Validate IEEE heading numbering (I., II., A., 1)** |
| **figure-caption-format** | **Check figure captions (Figure 1:)** |
| **table-caption-format** | **Check table captions (Table 1:)** |
| **citation-format** | **Validate IEEE citations ([1], [1]-[3])** |
| **reference-list-format** | **Check IEEE reference list format** |
| **figure-reference** | **Validate figure references** |
| **abstract-format** | **Check abstract section** |
| **keywords-format** | **Check Index Terms** |

## IEEE-Specific Configuration

```python
{
    "enabled_rules": [
        # ... basic rules ...
        "heading-depth",
        "heading-numbering",
        "figure-caption-format",
        "table-caption-format",
        "citation-format",
        "reference-list-format",
        "figure-reference",
        "abstract-format",
        "keywords-format"
    ],
    "citation_style": "ieee",
    "figure_format": "Figure 1:",
    "table_format": "Table 1:",
    "max_heading_depth": 4,
    "max_paragraph_chars": 800
}
```

## Document Structure

```markdown
# Paper Title

## Abstract

Abstract content...

**Index Terms**—Machine learning, neural networks.

## I. Introduction

### A. Background

Content...

### B. Related Work

Content...

## II. Methodology

## III. Experiments

## IV. Results

## V. Conclusion

## References

[1] A. Author, "Paper title," _Journal_, vol. 10, no. 2, 2020.
```

## Citation Format

### In-Text

```markdown
Single reference:
As shown in [1], the method...

Multiple references:
Previous work [1]-[3] demonstrates...

Multiple specific:
Studies [1], [3], [5] agree...
```

### Reference List

```markdown
[1] G. E. Hinton, "Deep learning," _Nature_, vol. 521, no. 7553,
    pp. 436-444, May 2015.

[2] A. Krizhevsky, I. Sutskever, and G. E. Hinton, "ImageNet
    classification with deep convolutional neural networks," in
    _Proc. NIPS_, 2012, pp. 1097-1105.
```

## Heading Numbering

```markdown
# Title (no number)

## I. First Level
### A. Second Level
#### 1) Third Level
##### a) Fourth Level

## II. First Level
### B. Second Level
```

## Figure and Table Captions

```markdown
![Figure description](image.png)

Figure 1: This is the figure caption with colon.

| Header | Header |
|--------|--------|
| Data   | Data   |

Table 1: This is the table caption with colon.
```

## Complete Example

See [examples/academic/10_ieee_paper.md](../academic/10_ieee_paper.md) for a complete IEEE paper example.

## Use Cases

- IEEE conference papers
- IEEE journal submissions
- IEEE-style technical reports
- Academic writing in CS/EE fields

## When to Use

- Submitting to IEEE venues
- IEEE-format academic papers
- Technical reports using IEEE style
- CS/EE research papers

## Related Presets

- [acm](./08_acm.md) - ACM format
- [apa](./09_apa.md) - APA format
- [quality](./04_quality.md) - Quality checks without academic rules
