# Academic Rules

Academic rules validate research paper formatting for IEEE, ACM, and APA styles.

## Overview

| Rule ID | Name | Type | Default |
|---------|------|------|---------|
| `heading-numbering` | Heading Numbering | Check | ❌ Disabled |
| `figure-caption-format` | Figure Caption Format | Check | ❌ Disabled |
| `table-caption-format` | Table Caption Format | Check | ❌ Disabled |
| `citation-format` | Citation Format | Check | ❌ Disabled |
| `reference-list-format` | Reference List Format | Check | ❌ Disabled |
| `figure-reference` | Figure Reference | Check | ❌ Disabled |
| `abstract-format` | Abstract Format | Check | ❌ Disabled |
| `keywords-format` | Keywords Format | Check | ❌ Disabled |

All academic rules are **check-only** (lint) rules.

---

## Heading Numbering

**Rule ID:** `heading-numbering`

Check heading numbering consistency (I., 1., 1.1, etc.).

### What it Checks

- Numbering matches heading level
- Sequential numbering
- Proper hierarchy (no skipped levels)
- Consistent prefix across sections

### Example (IEEE Style)

**Correct:**
```markdown
# I. Introduction

## 1. Background

### 1.1. History

### 1.2. Current State

## 2. Methodology

## 3. Results

# II. Related Work
```

**Issues detected:**

```markdown
# I. Introduction

## Background  # ⚠️ Missing or malformed numbering

### 3. History  # ⚠️ Heading number should be 1.1

### A. Detail   # ⚠️ Numbering depth should match heading level
```

### Numbering Schemes

**IEEE/ACM (Roman + Arabic):**
- H1: I., II., III., ...
- H2: 1., 2., 3., ...
- H3: 1.1, 1.2, 2.1, ...
- H4: 1.1.1, 1.1.2, ...

**Numbered sections only:**
- H1: 1., 2., 3., ...
- H2: 1.1, 1.2, 2.1, ...
- H3: 1.1.1, 1.1.2, ...

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    enabled_rules=["heading-numbering"],
)
```

### Lint Results

```python
result = engine.format(content)

for issue in result.lint_results:
    if issue.rule_id == "heading-numbering":
        print(f"Line {issue.line}: {issue.message}")
        # "Heading numbering is missing or malformed"
        # "Heading numbering depth should match heading level"
        # "Heading number should be 1.2"
```

### Related

- [Heading Hierarchy](./heading.md#heading-hierarchy) - Structure validation
- [Example: `01_heading_numbering.md`](../../examples/academic/01_heading_numbering.md)

---

## Figure Caption Format

**Rule ID:** `figure-caption-format`

Check figure caption format and numbering.

### What it Checks

- Caption label consistency (Figure, Fig., etc.)
- Sequential numbering
- Proper punctuation
- Descriptive text present

### Example (IEEE Style)

**Correct:**
```markdown
![Diagram](diagram.png)

**Figure 1:** System architecture diagram showing the main components.

![Graph](graph.png)

**Figure 2:** Performance comparison of methods.
```

**Issues detected:**

```markdown
![Diagram](diagram.png)

**Fig. 1:** System architecture.  # ⚠️ Label inconsistent

![Graph](graph.png)

**Figure 3:** Results.  # ⚠️ Figure numbering should continue with 2

**Figure 4:**  # ⚠️ Caption should include descriptive text
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    figure_format="Figure 1:",  # Expected format
)
```

**Option:** `figure_format`
- **Type:** `str`
- **Default:** `"Figure 1:"`
- **Description:** Figure caption format template

### Format Variations

**IEEE:**
```python
figure_format="Figure 1:"
# Figure 1: Description
```

**ACM:**
```python
figure_format="Figure 1."
# Figure 1. Description
```

**Abbreviated:**
```python
figure_format="Fig. 1:"
# Fig. 1: Description
```

### Lint Results

```python
for issue in result.lint_results:
    if issue.rule_id == "figure-caption-format":
        print(f"Line {issue.line}: {issue.message}")
        # "Figure caption label is inconsistent"
        # "Figure caption should use the configured punctuation"
        # "Figure numbering should continue with 2"
        # "Figure caption should include descriptive text"
```

### Related

- [Figure Reference](#figure-reference) - Reference order
- [Table Caption Format](#table-caption-format) - Table captions
- [Example: `02_figure_caption.md`](../../examples/academic/02_figure_caption.md)

---

## Table Caption Format

**Rule ID:** `table-caption-format`

Check table caption format and numbering.

### What it Checks

- Caption label consistency (Table, Tab., etc.)
- Sequential numbering
- Proper punctuation
- Descriptive text present

### Example (IEEE Style)

**Correct:**
```markdown
| Method | Accuracy |
|--------|----------|
| A      | 95%      |
| B      | 97%      |

**Table 1:** Comparison of method accuracy.

| Method | Time    |
|--------|---------|
| A      | 10ms    |
| B      | 15ms    |

**Table 2:** Execution time comparison.
```

**Issues detected:**
- Label inconsistent
- Numbering not sequential
- Missing punctuation
- No descriptive text

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    table_format="Table 1:",  # Expected format
)
```

**Option:** `table_format`
- **Type:** `str`
- **Default:** `"Table 1:"`
- **Description:** Table caption format template

### Lint Results

```python
for issue in result.lint_results:
    if issue.rule_id == "table-caption-format":
        print(f"Line {issue.line}: {issue.message}")
        # "Table caption label is inconsistent"
        # "Table caption should use the configured punctuation"
        # "Table numbering should continue with 2"
```

### Related

- [Figure Caption Format](#figure-caption-format) - Figure captions
- [Example: `03_table_caption.md`](../../examples/academic/03_table_caption.md)

---

## Citation Format

**Rule ID:** `citation-format`

Check citation format consistency (IEEE/ACM/APA).

### What it Checks

- IEEE/ACM: Bracketed numeric citations `[1]`
- APA: Author-year citations `(Smith, 2024)`

### Example (IEEE Style)

**Correct:**
```markdown
Recent studies have shown this approach is effective [1], [2].
Previous work [3] demonstrated similar results.
```

**Incorrect (IEEE):**
```markdown
Recent studies (Smith, 2024) have shown this approach is effective.
⚠️ Citations should use bracketed numeric style (e.g., [1]).
```

### Example (APA Style)

**Correct:**
```markdown
Recent studies have shown this approach is effective (Smith, 2024; Jones, 2023).
Previous work (Johnson et al., 2022) demonstrated similar results.
```

**Incorrect (APA):**
```markdown
Recent studies [1] have shown this approach is effective.
⚠️ Citations should use APA author-year style (e.g., (Smith, 2024)).
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    citation_style="ieee",  # "ieee", "acm", or "apa"
)
```

**Option:** `citation_style`
- **Type:** `"ieee"` | `"acm"` | `"apa"`
- **Default:** `"ieee"`
- **Description:** Citation style to validate

### Citation Formats

**IEEE:**
```markdown
[1] - Single source
[1], [2] - Multiple sources
[1, pp. 45-50] - With page numbers
[1]-[3] - Range
```

**ACM (similar to IEEE):**
```markdown
[1] - Single source
[1, 2] - Multiple sources
```

**APA:**
```markdown
(Smith, 2024) - Single author
(Smith & Jones, 2024) - Two authors
(Smith et al., 2024) - Three+ authors
(Smith, 2024a) - Multiple same-year
```

### Lint Results

```python
for issue in result.lint_results:
    if issue.rule_id == "citation-format":
        print(f"Line {issue.line}: {issue.message}")
        # "Citations should use bracketed numeric style (e.g., [1])."
        # "Citations should use APA author-year style (e.g., (Smith, 2024))."
```

### Related

- [Reference List Format](#reference-list-format) - Bibliography format
- [Example: `04_citation_format_ieee.md`](../../examples/academic/04_citation_format_ieee.md)
- [Example: `05_citation_format_acm.md`](../../examples/academic/05_citation_format_acm.md)
- [Example: `06_citation_format_apa.md`](../../examples/academic/06_citation_format_apa.md)

---

## Reference List Format

**Rule ID:** `reference-list-format`

Check reference list format consistency.

### What it Checks

- IEEE/ACM: Bracketed numeric entries `[1]`
- APA: Author-year entries (Smith, J., 2024)
- Sequential numbering

### Example (IEEE Style)

**Correct:**
```markdown
## References

[1] G. E. Hinton, "Deep learning," _Nature_, vol. 521, pp. 436-444, 2015.

[2] Y. LeCun, Y. Bengio, and G. Hinton, "Deep learning," _Handbook of Cognitive Computing_, 2018.
```

**Issues detected:**

```markdown
## References

G. E. Hinton, "Deep learning," _Nature_, 2015.  # ⚠️ References should use bracketed numeric entries (e.g., [1]).

[1] G. E. Hinton, "Deep learning," _Nature_, 2015.

[3] Y. LeCun, "Deep learning," _Handbook_, 2018.  # ⚠️ Reference numbering should continue with [2].
```

### Example (APA Style)

**Correct:**
```markdown
## References

Hinton, G. E. (2015). Deep learning. _Nature_, 521, 436-444.

LeCun, Y., Bengio, Y., & Hinton, G. (2018). Deep learning. _Handbook of Cognitive Computing_.
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    citation_style="ieee",  # "ieee", "acm", or "apa"
)
```

**Option:** `citation_style`
- **Type:** `"ieee"` | `"acm"` | `"apa"`
- **Default:** `"ieee"`
- **Description:** Reference list style

### Lint Results

```python
for issue in result.lint_results:
    if issue.rule_id == "reference-list-format":
        print(f"Line {issue.line}: {issue.message}")
        # "References should use bracketed numeric entries (e.g., [1])."
        # "Reference numbering should continue with [2]."
        # "APA reference entries should not be bracket-numbered."
```

### Related

- [Citation Format](#citation-format) - In-text citations
- [Example: `07_reference_list.md`](../../examples/academic/07_reference_list.md)

---

## Figure Reference

**Rule ID:** `figure-reference`

Check that figures are referenced after they are defined.

### What it Checks

- Figures referenced before definition
- Consistent referencing

### Example

**Correct:**
```markdown
**Figure 1:** System architecture.

The system consists of three components as shown in Figure 1.
```

**Incorrect:**
```markdown
The system architecture is shown in Figure 1.
⚠️ Figure 1 should be defined before it is referenced.

**Figure 1:** System architecture.
```

### Lint Results

```python
for issue in result.lint_results:
    if issue.rule_id == "figure-reference":
        print(f"Line {issue.line}: {issue.message}")
        # "Figure 1 is referenced before it is defined."
        # "Figure 1 should be defined before it is referenced."
```

### Related

- [Figure Caption Format](#figure-caption-format) - Caption validation
- [Example: `08_figure_reference.md`](../../examples/academic/08_figure_reference.md)

---

## Abstract Format

**Rule ID:** `abstract-format`

Check that abstract section exists and has content.

### What it Checks

- Abstract section is present
- Abstract contains content
- Section heading format

### Example

**Correct:**
```markdown
# Paper Title

## Abstract

This paper presents a novel approach to...
```

**Missing:**
```markdown
# Paper Title

## Introduction
⚠️ Abstract section is missing.
```

**Empty:**
```markdown
# Paper Title

## Abstract

## Introduction
⚠️ Abstract section has no content.
```

### Supported Headings

- `Abstract`
- `摘要` (Chinese)

### Lint Results

```python
for issue in result.lint_results:
    if issue.rule_id == "abstract-format":
        print(f"Line {issue.line}: {issue.message}")
        # "Abstract section is missing."
        # "Abstract section has no content."
```

### Related

- [Keywords Format](#keywords-format) - Keywords section
- [Example: `09_abstract_keywords.md`](../../examples/academic/09_abstract_keywords.md)

---

## Keywords Format

**Rule ID:** `keywords-format`

Check that keywords section exists and has valid content.

### What it Checks

- Keywords section is present
- Keywords are properly formatted
- Keyword count is reasonable

### Example

**Correct:**
```markdown
## Keywords

Machine learning, natural language processing, deep learning.
```

**Missing:**
```markdown
## Abstract

Content here.

## Introduction
⚠️ Keywords section is missing.
```

**Empty:**
```markdown
## Keywords

## Introduction
⚠️ Keywords section has no content.
```

**Too many:**
```markdown
## Keywords

Machine learning, AI, deep learning, NLP, computer vision, robotics, data science, neural networks, transformers, attention, GPT, BERT, optimization.
⚠️ Too many keywords; keep the list concise.
```

### Supported Headings

- `Keywords`
- `关键词` (Chinese)

### Separators

All of these are accepted:
- Commas: `one, two, three`
- Semicolons: `one; two; three`
- Chinese separators: `one， two； three`

### Recommended Count

3-8 keywords are typical for academic papers.

### Lint Results

```python
for issue in result.lint_results:
    if issue.rule_id == "keywords-format":
        print(f"Line {issue.line}: {issue.message}")
        # "Keywords section is missing."
        # "Keywords section has no content."
        # "Keywords should be a comma- or semicolon-separated list."
        # "Too many keywords; keep the list concise."
```

### Related

- [Abstract Format](#abstract-format) - Abstract section
- [Example: `09_abstract_keywords.md`](../../examples/academic/09_abstract_keywords.md)

---

## Preset Usage

### IEEE Preset

```bash
markdown-formatter format paper.md --check --preset ieee
```

Includes all academic rules with IEEE settings:
- ✅ `heading-numbering`
- ✅ `figure-caption-format` (Figure 1:)
- ✅ `table-caption-format` (Table 1:)
- ✅ `citation-format` (IEEE style)
- ✅ `reference-list-format` (IEEE style)
- ✅ `figure-reference`
- ✅ `abstract-format`
- ✅ `keywords-format`

### ACM Preset

```bash
markdown-formatter format paper.md --check --preset acm
```

Similar to IEEE but with ACM citation style.

### APA Preset

```bash
markdown-formatter format paper.md --check --preset apa
```

Includes with APA citation style:
- ✅ `citation-format` (APA style)
- ✅ `reference-list-format` (APA style)

---

## Python API Usage

```python
from markdown_formatter import FormatEngine
from markdown_formatter.rules.academic import academic_rules

engine = FormatEngine()

# Register all academic rules
engine.register_all(academic_rules)

# Format with IEEE style
result = engine.format(
    content,
    citation_style="ieee",
    figure_format="Figure 1:",
    table_format="Table 1:",
)

# Check for issues
for issue in result.lint_results:
    print(f"Line {issue.line}: [{issue.severity}] {issue.message}")
```

---

## Complete Paper Example

### IEEE Paper Template

```markdown
# Deep Learning for NLP

## Abstract

This paper presents a novel approach...

**Index Terms**—Machine learning, NLP, neural networks

## I. Introduction

Natural language processing has evolved rapidly...

### 1. Background

Previous approaches include...

## II. Methodology

### 2.1. Architecture

**Figure 1:** System architecture showing the main components.

The system consists of...

## III. Results

Our method achieves 95% accuracy.

**Table 1:** Performance comparison.

| Method | Accuracy |
|--------|----------|
| Ours   | 95%      |
| Baseline | 90%   |

As shown in Table 1, our method...

## IV. Conclusion

We presented a novel approach...

## References

[1] G. E. Hinton, "Deep learning," _Nature_, vol. 521, 2015.
[2] Y. LeCun, "Deep learning," _Handbook_, 2018.

## Keywords

Deep learning, NLP, neural networks, attention mechanism.
```

See: [Example: `10_ieee_paper.md`](../../examples/academic/10_ieee_paper.md)

---

## Implementation Details

### Caption Parsing

```python
def parse_caption_format(format_str: str) -> Tuple[str, str]:
    """Parse format to extract label and punctuation."""
    normalized = (format_str or "").strip()
    match = re.match(r"^([A-Za-z.]+)\s+1\s*([.:])?", normalized)
    if match:
        return match.group(1), (match.group(2) or ":")
    return "Figure", ":"
```

### Citation Detection

```python
# IEEE/ACM style
has_bracket = bool(re.search(r"\[\d+(?:\s*,\s*\d+|\s*-\s*\d+)?\]", line))

# APA style
has_apa = bool(re.search(r"\([A-Z][A-Za-z.\s]+?,\s*\d{4}[a-z]?\)", line))
```

### Reference List Detection

```python
# Find References heading
ref_heading_match = re.match(
    r"^(#+)\s+(References|参考文献|Bibliography)",
    line,
    re.IGNORECASE
)

# Check entries until next heading
```

### Execution Order

Academic rules execute in lint phase:

1. `heading-numbering` - Validate structure
2. `abstract-format` - Check abstract
3. `keywords-format` - Check keywords
4. `figure-caption-format` - Check figures
5. `table-caption-format` - Check tables
6. `citation-format` - Check citations
7. `reference-list-format` - Check references
8. `figure-reference` - Check figure order

---

## Testing

```bash
# Test academic rules
pytest tests/test_rules/test_academic.py -v

# Test specific rule
pytest tests/test_rules/test_academic.py::test_heading_numbering -v

# Test citation styles
pytest tests/test_rules/test_academic.py::test_citation_format_ieee -v
pytest tests/test_rules/test_academic.py::test_citation_format_apa -v
```

---

## See Also

- [Rules Overview](./overview.md) - All rules
- [Heading Rules](./heading.md) - Heading formatting
- [IEEE Paper Example](../../examples/academic/10_ieee_paper.md) - Complete example
- [ACM Paper Example](../../examples/academic/11_acm_paper.md) - Complete example
- [APA Paper Example](../../examples/academic/12_apa_paper.md) - Complete example
