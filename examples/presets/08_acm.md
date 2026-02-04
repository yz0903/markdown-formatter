---
preset: acm
description: Academic preset for ACM submissions
rules: 18
difficulty: advanced
tags: [preset, academic, acm]
---

# ACM Preset Example

## Preset Description

The `acm` preset is designed for ACM-format academic papers. It includes all formatting rules plus ACM-specific citation and heading numbering validation.

## Key Differences from IEEE

| Feature | IEEE | ACM |
|---------|------|-----|
| Heading numbers | I., II., A., 1) | 1., 1.1., 1.1.1. |
| Citations | [1], [1]-[3] | (Smith 2020), (Smith et al. 2020) |
| Figure captions | Figure 1: | Figure 1. |
| Table captions | Table 1: | Table 1. |
| Reference order | By appearance | Alphabetical |
| Author format | A. B. Smith | Smith A. B. |

## Configuration

```python
{
    "enabled_rules": [
        # ... basic rules + academic rules ...
    ],
    "citation_style": "acm",
    "figure_format": "Figure 1.",
    "table_format": "Table 1.",
    "max_heading_depth": 4
}
```

## Document Structure

```markdown
# Paper Title

## ABSTRACT

Abstract content...

**CCS Concepts** • Computing methodologies → Artificial intelligence.

**Keywords** deep learning, neural networks.

## 1. Introduction

### 1.1. Background

Content...

### 1.2. Related Work

Content...

## 2. Methodology

## 3. Experiments

## 4. Results

## 5. Conclusion

## References

Hinton G. 2015. Deep learning. _Nature_ 521, 7553 (2015), 436-444.
```

## Citation Format

### In-Text

```markdown
Single author:
(Smith 2020)

Two authors:
(Smith and Johnson 2019)

Three+ authors:
(Smith et al. 2018)

Multiple:
(Lee 2019; Wang 2020; Chen 2021)
```

### Reference List

```markdown
Hinton G. 2015. Deep learning. _Nature_ 521, 7553 (2015), 436-444.
DOI:https://doi.org/10.1038/nature14539

Vaswani A, Shazeer N, Parmar N, et al. 2017. Attention is all you
    need. In _Proceedings of NeurIPS_ (NeurIPS '17), 5998-6008.
```

## Heading Numbering

```markdown
# Title (no number)

## 1. First Level
### 1.1. Second Level
#### 1.1.1. Third Level

## 2. First Level
### 2.1. Second Level
```

## Complete Example

See [examples/academic/11_acm_paper.md](../academic/11_acm_paper.md) for a complete ACM paper example.

## Use Cases

- ACM conference papers
- ACM journal submissions
- ACM-style technical reports
- Computer science research papers

## Related Presets

- [ieee](./07_ieee.md) - IEEE format
- [apa](./09_apa.md) - APA format
