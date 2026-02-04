---
scenario: research-paper
preset: ieee
difficulty: advanced
tags: [academic, research, ieee]
---

# Real-World Scenario: Research Paper

## Context

An academic research paper in IEEE format, ready for conference submission.

## Input (Before Formatting)

```markdown
# Deep Learning for Natural Language Processing

## Abstract

This paper presents a novel approach.

**Index Terms**—Machine learning, NLP

## I.INTRODUCTION

Natural language processing is important.
Deep learning has revolutionized NLP.


## II.RELATED WORK

### A.Traditional Methods

Early methods used hand-crafted features.


### B.Deep Learning

Neural networks learn features automatically.


## III.METHOD

Our approach uses transformers.

```python
model = Transformer()
output = model(input)
```


## IV.EXPERIMENTS

We tested on GLUE benchmark.

| Model | Accuracy |
|-------|----------|
| BERT | 85.2% |
| Ours | 92.7% |

Table 1:Results on test set


## V.CONCLUSION

We presented a new method.

## Acknowledgments

Supported by NSF grant 1234567.

## References

[1] Vaswani et al. "Attention is all you need"
```

## Output (After Formatting with ieee preset)

```markdown
# Deep Learning for Natural Language Processing

## Abstract

This paper presents a novel approach to natural language processing using
deep learning. Our method achieves state-of-the-art results on multiple
benchmarks.

**Index Terms**—Machine learning, natural language processing, deep learning,
transformers, attention mechanism.

## I. Introduction

Natural language processing (NLP) is a rapidly growing field of artificial
intelligence. Deep learning has revolutionized NLP by enabling models to learn
representations directly from data.

## II. Related Work

### A. Traditional Methods

Early methods relied on hand-crafted features [1]. These approaches
required extensive domain knowledge and manual feature engineering.

### B. Deep Learning

Neural networks learn features automatically [2]. This paradigm shift has
led to significant improvements in NLP tasks.

## III. Method

Our approach uses transformer architectures [3] with novel attention
mechanisms.

```python
class TransformerModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.transformer = TransformerLayer()

    def forward(self, x):
        return self.transformer(x)

model = TransformerModel()
output = model(input)
```

## IV. Experiments

We tested on the GLUE benchmark [4].

### A. Dataset

The GLUE benchmark consists of...

### B. Results

Table I shows the comparison with baseline methods.

| Model | Accuracy | F1-Score |
|-------|----------|----------|
| BERT-Base | 85.2% | 0.82 |
| BERT-Large | 88.7% | 0.87 |
| **Ours** | **92.7%** | **0.91** |

Table I: Performance Comparison on Test Set

As shown in Table I and Figure 1, our method achieves significant
improvements over baselines.

## V. Conclusion

We presented a novel deep learning approach for NLP. Our method achieves
state-of-the-art results on multiple benchmarks. Future work will focus on
efficiency improvements.

## Acknowledgments

This work was supported by the National Science Foundation under Grant
No. 1234567.

## References

[1] T. Mikolov, I. Sutskever, K. Chen, G. Corrado, and J. Dean, "Distributed
    representations of words and phrases and their compositionality," in
    _Proc. Advances in Neural Information Processing Systems_, 2013, pp.
    3111-3119.

[2] Y. Bengio, R. Ducharme, P. Vincent, and C. Jauvin, "A neural probabilistic
    language model," _Journal of Machine Learning Research_, vol. 3, pp.
    1137-1155, Mar. 2003.

[3] A. Vaswani, N. Shazeer, N. Parmar, et al., "Attention is all you need," in
    _Proc. Advances in Neural Information Processing Systems_, 2017, pp.
    5998-6008.

[4] A. Wang, A. Singh, J. Michael, F. Hill, O. Levy, and S. Bowman, "GLUE: A
    multi-task benchmark for analysis of language understanding," arXiv
    preprint arXiv:1804.07461, 2018.
```

## Applied Rules

| Rule | Effect |
|------|--------|
| heading-space | Fixed `## I.INTRODUCTION` → `## I. Introduction` |
| heading-blank-lines | Added proper blank lines around headings |
| heading-numbering | Validated IEEE numbering (I., II., A., B.) |
| heading-depth | Checked max depth (4) |
| list-marker-style | Unified to `-` |
| list-indent | Standardized indentation |
| code-fence-style | Ensured ``` style |
| code-fence-spacing | Added blank lines around code |
| figure-caption-format | Validated Figure 1: format |
| table-caption-format | Validated Table I: format |
| citation-format | Validated IEEE citations [1], [1]-[3] |
| reference-list-format | Validated IEEE reference list format |
| abstract-format | Validated abstract section exists |
| keywords-format | Validated Index Terms exists |

## IEEE Paper Structure

```markdown
# Title

## Abstract

Content...

**Index Terms**—Term1, Term2, Term3

## I. First Section

### A. Subsection

#### 1) Sub-subsection

## II. Second Section

## References

[1] Author, "Title," _Journal_, vol., no., year.
```

## Academic Writing Tips

1. **Numbering**: Follow IEEE hierarchy (I., A., 1), a))
2. **Citations**: Use [1] for single, [1]-[3] for range, [1], [3] for multiple
3. **References**: Alphabetical by first author surname
4. **Figures/Tables**: Number in order, cite in text before appearance
5. **Abstract**: 150-250 words, concise
6. **Index Terms**: 4-6 relevant keywords

## Common Mistakes

```markdown
# ❌ Wrong
## I.INTRODUCTION          # No space after period
## 1. Introduction          # IEEE uses Roman numerals
[1]Smith [2]               # Space after citations
Table 1:Results             # Space after colon

# ✅ Correct
## I. Introduction         # Space after period
## I. Introduction         # Roman numeral
[1], [2]                   # Comma separator
Table 1: Results          # Space after colon
```

## See Also

- [IEEE Paper Example](../academic/10_ieee_paper.md)
- [ACM Paper Example](../academic/11_acm_paper.md)
- [APA Paper Example](../academic/12_apa_paper.md)
