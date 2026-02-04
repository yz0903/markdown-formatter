---
preset: apa
description: Academic preset for APA style papers
rules: 18
difficulty: advanced
tags: [preset, academic, apa]
---

# APA Preset Example

## Preset Description

The `apa` preset is designed for APA (American Psychological Association) style papers. It includes all formatting rules plus APA-specific citation and heading validation.

## Key Differences from IEEE/ACM

| Feature | IEEE | ACM | APA |
|---------|------|-----|-----|
| Heading numbers | I., II., A., 1) | 1., 1.1., 1.1.1. | 1., 1.1 (no period) |
| Citations | [1] | (Smith 2020) | (Smith, 2020) |
| Dual author | [1], [2] | (Smith and Jones) | (Smith & Jones) |
| Three+ authors | [1] | (Smith et al.) | (Smith et al., 2020) |
| References | Numbered | Alphabetical | Alphabetical |
| Paragraph limit | 800 | 800 | **600** |

## Configuration

```python
{
    "enabled_rules": [
        # ... basic rules + academic rules ...
    ],
    "citation_style": "apa",
    "figure_format": "Figure 1",
    "table_format": "Table 1",
    "max_heading_depth": 4,
    "max_paragraph_chars": 600  # APA requires shorter paragraphs
}
```

## Document Structure

```markdown
# Paper Title

## Abstract

Abstract content. This should be 150-250 words...

**Keywords:** word1, word2, word3


## Introduction

Open with a strong thesis statement...

### Background

Provide context...

### Purpose

State the paper's purpose...

## Method

### Participants

### Materials

### Procedure

## Results

### Descriptive Statistics

### Inferential Statistics

## Discussion

### Interpretation

### Limitations

### Future Directions

## Conclusion

## References

Author, A. A. (2020). _Title of work_. Publisher. https://doi.org/xxx
```

## Citation Format

### In-Text

```markdown
Parenthetical:
(Smith, 2020)
(Smith and Jones, 2019)
(Smith et al., 2018)
(Lee, 2019; Wang, 2020)

Narrative:
Smith (2020) argued that...
Smith and Jones (2019) found...
```

### Reference List

```markdown
Brown, T., Mann, B., Ryder, N., & Brody, T. (2020). Language models
    are few-shot learners. _Nature_, _587_(3), 45-50.
    https://doi.org/10.1038/s41586

Devlin, J., Chang, M., Lee, K., & Toutanova, K. (2018). BERT: Pre-training
    of deep bidirectional transformers. arXiv preprint arXiv:1810.04805.
```

## Figure and Table Captions

```markdown
![Description](image.png)

Figure 1
*Descriptive title in italics.*

Note. Explanatory notes below figure.

| Header | Header |
|--------|--------|
| Data   | Data   |

Table 1
*Descriptive Title in Italics*

Note. Table notes go here.
```

## Heading Format

```markdown
# Title (centered, bold)

## Method (centered, bold)

### Participants (left-aligned, bold)

#### Test condition (left-aligned, bold, italic)
```

## Complete Example

See [examples/academic/12_apa_paper.md](../academic/12_apa_paper.md) for a complete APA paper example.

## Use Cases

- APA journal submissions
- Social sciences papers
- Education research
- Psychology papers
- Business academic writing

## Related Presets

- [ieee](./07_ieee.md) - IEEE format
- [acm](./08_acm.md) - ACM format
