# Academic Writing

Complete guide to using markdown-formatter for academic papers.

## Overview

Academic writing requires strict formatting compliance. markdown-formatter provides preset configurations for major citation styles:

- **IEEE** - Engineering and computer science
- **ACM** - Computing research
- **APA** - Social sciences, education

## Quick Start

### Format a Paper

```bash
# IEEE paper
markdown-formatter format paper.md --preset ieee

# ACM paper
markdown-formatter format paper.md --preset acm

# APA paper
markdown-formatter format paper.md --preset apa
```

### Check Before Submission

```bash
# Check for issues
markdown-formatter format paper.md --check --preset ieee
```

## IEEE Format

### Paper Structure

```markdown
# Deep Learning for Natural Language Processing

## Abstract

This paper presents a novel approach to deep learning for NLP.

**Index Terms**—Machine learning, NLP, neural networks

## I. Introduction

Natural language processing has evolved rapidly...

### A. Background

Previous work...

## II. Methodology

### A. Architecture

**Figure 1:** System architecture showing the main components.

### B. Algorithm

## III. Results

**Table 1:** Performance comparison.

| Method | Accuracy |
|--------|----------|
| Ours   | 95%      |

## IV. Conclusion

## References

[1] G. E. Hinton, "Deep learning," _Nature_, vol. 521, pp. 436-444, 2015.

[2] Y. LeCun, Y. Bengio, and G. Hinton, "Deep learning," _Handbook of Cognitive Computing_, 2018.

## Keywords

Deep learning, NLP, neural networks, attention mechanism.
```

### IEEE Configuration

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

engine = FormatEngine()
register_all_rules(engine)

config = get_preset("ieee")
result = engine.format(paper_content, **config)
```

**Settings:**
- Citation style: IEEE (numbered `[1]`)
- Figure format: `Figure 1:`
- Table format: `Table 1:`
- Max heading depth: 4
- Max paragraph chars: 800

### Validation Rules

The IEEE preset checks:

1. **Heading Numbering**
   - H1: Roman numerals (I., II., III.)
   - H2: Arabic numbers (1., 2., 3.)
   - H3: Decimal notation (1.1, 1.2, 2.1)
   - Sequential numbering
   - Proper hierarchy

2. **Figure Captions**
   - Format: `Figure 1: Description`
   - Sequential numbering
   - Descriptive text present

3. **Table Captions**
   - Format: `Table 1: Description`
   - Sequential numbering
   - Descriptive text present

4. **Citations**
   - Bracketed numeric: `[1]`, `[1, 2]`
   - Consistent with reference list

5. **Reference List**
   - Bracketed entries: `[1] Author...`
   - Sequential numbering
   - IEEE format

6. **Figure References**
   - Defined before referenced
   - Consistent numbering

7. **Abstract Section**
   - Present and non-empty

8. **Keywords Section**
   - Present and formatted correctly

---

## ACM Format

### Paper Structure

Similar to IEEE but with different punctuation:

```markdown
# Paper Title

## Abstract

Paper abstract...

**CCS Concepts:** • Computing methodologies → Machine learning.

## Keywords

machine learning, natural language processing, neural networks

## 1. Introduction

## 2. Related Work

## 3. Methodology

**Figure 1.** System architecture.

## 4. Results

**Table 1.** Performance comparison.

## 5. Conclusion

## Acknowledgments

## References

[1] Hinton, G. E. 2015. Deep learning. _Nature_ 521, 436-444.

[2] LeCun, Y., Bengio, Y., and Hinton, G. 2018. Deep learning. In _Handbook of Cognitive Computing_.
```

### ACM Configuration

```python
config = get_preset("acm")
result = engine.format(paper_content, **config)
```

**Settings:**
- Citation style: ACM (numbered `[1]`)
- Figure format: `Figure 1.`
- Table format: `Table 1.`
- Same validation as IEEE

---

## APA Format

### Paper Structure

Different heading and citation style:

```markdown
# Title of the Paper

## Abstract

Paper abstract...

## Keywords

keyword1, keyword2, keyword3

## 1. Introduction

### 1.1. Background

## 2. Literature Review

### 2.1. Previous Work

## 3. Method

**Figure 1** System architecture showing components.

## 4. Results

**Table 1** Performance comparison of methods.

## 5. Discussion

## References

Hinton, G. E. (2015). Deep learning. _Nature_, 521, 436-444.

LeCun, Y., Bengio, Y., & Hinton, G. (2018). Deep learning. In J. Smith (Ed.), _Handbook of Cognitive Computing_.
```

### APA Configuration

```python
config = get_preset("apa")
result = engine.format(paper_content, **config)
```

**Settings:**
- Citation style: APA (author-year)
- Figure format: `Figure 1` (no colon)
- Table format: `Table 1` (no colon)
- Max paragraph chars: 600 (shorter)
- Same validation rules

### APA Citations

**In-text:**
- Single author: `(Smith, 2024)`
- Two authors: `(Smith & Jones, 2024)`
- Three+ authors: `(Smith et al., 2024)`
- Multiple: `(Smith, 2024; Jones, 2023)`

**Reference list:**
```markdown
Smith, J. (2024). _Article title_. _Journal Name_, _10_(2), 123-145.

Johnson, A., & Williams, B. (2023). _Book title_. Publisher.

Brown, C., Davis, D., & Miller, E. (2022). Paper title. _Conference Proceedings_.
```

---

## Common Issues

### Missing Abstract

```
⚠️ Abstract section is missing.
```

**Fix:** Add abstract section:

```markdown
## Abstract

Your abstract text here.
```

---

### Heading Numbering Issues

```
⚠️ Heading numbering is missing or malformed
⚠️ Heading number should be 1.2
```

**Fix:** Use proper numbering:

```markdown
# I. Introduction

## 1. Background

### A. History

### B. Current State

## 2. Methodology

### 2.1. Approach

### 2.2. Implementation
```

---

### Figure Caption Issues

```
⚠️ Figure caption label is inconsistent
⚠️ Figure numbering should continue with 2
⚠️ Figure caption should include descriptive text
```

**Fix:**

```markdown
![Diagram](diagram.png)

**Figure 1:** System architecture showing the main components.

![Graph](results.png)

**Figure 2:** Performance comparison of methods.
```

---

### Citation Format Issues

```
⚠️ Citations should use bracketed numeric style (e.g., [1]).
```

**Fix:**

```markdown
# Wrong
Recent studies (Smith, 2024) show...

# Correct (IEEE/ACM)
Recent studies [1] show...

# Correct (APA)
Recent studies (Smith, 2024) show...
```

---

## Python API

### Format with Validation

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

engine = FormatEngine()
register_all_rules(engine)

# Format with IEEE preset
config = get_preset("ieee")
result = engine.format(paper_content, **config)

# Check for issues
if result.lint_results:
    print("Issues found:")
    for issue in result.lint_results:
        print(f"Line {issue.line}: {issue.message}")
else:
    print("No issues found")

# Save formatted paper
with open("paper_formatted.md", "w") as f:
    f.write(result.formatted)
```

---

### Custom Academic Preset

```python
from markdown_formatter.presets.definitions import _create_preset

# Custom academic preset
custom_academic = _create_preset(
    enabled_rules=[
        "trailing-spaces",
        "heading-space",
        "heading-numbering",
        "figure-caption-format",
        "citation-format",
    ],
    figure_format="Figure 1:",
    table_format="Table 1:",
    citation_style="ieee",
    max_heading_depth=4,
    max_paragraph_chars=800,
)

# Use it
result = engine.format(paper_content, **custom_academic)
```

---

## Best Practices

### 1. Use Check Mode First

```bash
# Check before modifying
markdown-formatter format paper.md --check --preset ieee

# Review issues, then format
markdown-formatter format paper.md --preset ieee
```

---

### 2. Backup Original

```bash
# Create backup
cp paper.md paper.md.backup

# Format
markdown-formatter format paper.md --preset ieee
```

---

### 3. Validate Incrementally

```bash
# Check structure first
markdown-formatter format paper.md --check --preset ieee --enable heading-numbering

# Check citations
markdown-formatter format paper.md --check --preset ieee --enable citation-format
```

---

### 4. Use Version Control

```bash
# Format in git repository
git init
git add paper.md
git commit -m "Before formatting"

# Format
markdown-formatter format paper.md --preset ieee

# Review diff
git diff paper.md
```

---

## Integration Examples

### LaTeX Export

```bash
# Format, then convert to LaTeX
markdown-formatter format paper.md --preset ieee
pandoc paper.md -o paper.tex
```

---

### PDF Generation

```bash
# Format and generate PDF
markdown-formatter format paper.md --preset ieee
pandoc paper.md -o paper.pdf --pdf-engine=xelatex
```

---

### Word Export

```bash
# Format and export to Word
markdown-formatter format paper.md --preset apa
pandoc paper.md -o paper.docx
```

---

## See Also

- [CLI Reference](../api/cli.md) - Command-line usage
- [API Reference](../api/core.md) - Python API
- [Academic Rules](../rules/academic.md) - Academic rule details
- [IEEE Example](../../examples/academic/10_ieee_paper.md) - Complete example
