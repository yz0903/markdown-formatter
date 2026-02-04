---
rule: citation-format
category: academic
type: check
difficulty: advanced
description: ACM 引用格式验证
tags: [academic, citation, check, acm]
---

# Citation Format (ACM) 规则示例

## 规则说明

`citation-format` 规则验证 ACM 格式的引用是否符合规范。

## ACM 引用格式

### 正文引用格式

```markdown
作者名（年份）：
(Smith 2020)

多作者：
(Smith and Johnson 2019)
(Smith et al. 2018)

多个引用：
(Lee 2019; Wang 2020; Chen 2021)
```

### 参考文献列表格式

```markdown
## References

Smith J. 2020. Title of the Paper. _Journal Name_ 10, 2 (2020), 123-145.

Johnson R. and Lee A. 2019. Book Title. Publisher, City.

Wang H., Chen L., and Zhang M. 2018. Article title. In _Proceedings of
    the Conference on Name_, 123-130.
```

## 输入示例

```markdown
# Research Paper

## Introduction

Deep learning has revolutionized many fields (LeCun et al. 2015).
Convolutional neural networks have shown remarkable performance
(Krizhevsky et al. 2012; Simonyan and Zisserman 2014).

Recent work (Vaswani et al. 2017; Devlin et al. 2018) has demonstrated
that transformers achieve state-of-the-art results.

## Related Work

Smith et al. (2019) proposed a novel approach. However, this method
has limitations (Johnson 2020).

Our work builds on these ideas (Lee et al. 2021; Wang 2022).
```

## 检查结果

```
✅ Line 5: Valid ACM citation: (LeCun et al. 2015)
✅ Line 7: Valid ACM citation: (Krizhevsky et al. 2012; Simonyan and Zisserman 2014)
✅ Line 10: Valid ACM citation: (Vaswani et al. 2017; Devlin et al. 2018)
✅ Line 13: Valid ACM citation: Smith et al. (2019)
✅ Line 14: Valid ACM citation: (Johnson 2020)
✅ Line 16: Valid ACM citation: (Lee et al. 2021; Wang 2022)
```

## 使用方法

### CLI

```bash
# ACM 格式检查
markdown-formatter format paper.md --preset acm

# 仅检查引用格式
markdown-formatter format paper.md --check --enable citation-format \
  --citation-style acm
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset

engine = FormatEngine()
engine.register_all()

# 使用 ACM 预设
result = engine.format(content, **get_preset("acm"))
```

## ACM 引用格式规范

### 单作者

```markdown
# ✅ 正确
Smith (2020) proposed a new method.
The method was effective (Smith 2020).

# ❌ 错误
[1] proposed a new method.      # 应该用作者名+年份
(Smith, 2020)                    # 不应该有逗号
```

### 双作者

```markdown
# ✅ 正确
Smith and Johnson (2019) proposed...
Recent studies (Smith and Johnson 2019) show...

# ❌ 错误
Smith & Johnson (2019)          # 应该用 and
(Smith & Johnson 2019)          # 应该用 and
```

### 三个或更多作者

```markdown
# ✅ 正确
Smith et al. (2018) proposed...
Recent work (Smith et al. 2018)...

# ✅ 文献列表中列出所有作者
Smith J., Johnson A., and Lee B. 2018. Title...

# ❌ 错误
Smith, Johnson, and Lee (2018)   # 正文应使用 et al.
```

### 多个引用

```markdown
# ✅ 正确 - 分号分隔
Previous studies (Lee 2019; Wang 2020; Chen 2021) show...

# ✅ 正确 - 不同格式混合
(Smith 2019; Smith and Johnson 2020; Lee et al. 2021)
```

## 参考文献列表格式

### 期刊论文

```markdown
Lee S. and Wang H. 2020. Title of the paper. _Journal Name_ 10, 2
    (2020), 123-145. DOI:https://doi.org/10.1145/1234567
```

**格式：** 作者. 年份. 标题. _期刊名_ 卷, 期 (年份), 页码. DOI.

### 会议论文

```markdown
Chen L., Zhang M., and Liu X. 2019. Paper title. In _Proceedings of the
    ACM Conference on Name_ (Conference '19), 123-130.
```

**格式：** 作者. 年份. 标题. In _会议论文集_ (缩写 '年份), 页码.

### 书籍

```markdown
Goodfellow I., Bengio Y., and Courville A. 2016. _Deep Learning_.
    MIT Press, Cambridge, MA.
```

**格式：** 作者. 年份. _书名_. 出版社, 城市.

### 预印本

```markdown
Devlin J., Chang M., Lee K., and Toutanova K. 2018. BERT: Pre-training
    of deep bidirectional transformers for language understanding.
    arXiv preprint arXiv:1810.04805.
```

## 预设配置

| 预设 | citation_style | 说明 |
|------|---------------|------|
| ieee | ieee | IEEE 引用格式 |
| **acm** | **acm** | ACM 引用格式 |
| apa | apa | APA 引用格式 |

## 相关规则

- [reference-list-format](../academic/07_reference_list.md) - 参考文献列表格式
- [acm-paper](../academic/11_acm_paper.md) - ACM 完整示例

## 注意事项

- **仅检查，不修改**: 这是一个检查规则
- **作者一致性**: 正文和文献列表的作者名应一致
- **et al. 使用**: 超过 3 个作者使用 et al.
- **年份位置**: 年份在作者后或括号内

## 技术细节

- **规则ID**: `citation-format`
- **类别**: `RuleCategory.ACADEMIC`
- **默认启用**: 是（在学术预设中）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.WARNING`
- **配置选项**: `citation_style`

## 常见错误

### 错误 1: 分隔符错误

```markdown
# ❌ 错误
(Smith, 2020)              # 不应该有逗号
(Smith & Johnson 2019)     # 应该用 and
Smith et al. (2018)        # 文献中列出所有作者

# ✅ 正确
(Smith 2020)
(Smith and Johnson 2019)
Smith et al. (2018)  # 文献: Smith J., Johnson A., and Lee B. 2018.
```

### 错误 2: 多引用格式

```markdown
# ❌ 错误
(Smith 2019, Johnson 2020)      # 应该用分号
(Lee 2019; Wang 2020; Chen)     # 缺少年份

# ✅ 正确
(Smith 2019; Johnson 2020)
(Lee 2019; Wang 2020; Chen 2021)
```

### 错误 3: 作者姓名格式

```markdown
# ❌ 正文引用错误
John Smith (2020)          # 应该用姓氏
(Smith, John 2020)         # 格式错误

# ✅ 正确
Smith (2020)
(Smith 2020)
```

## 完整示例

### 正文引用

```markdown
## Introduction

Deep learning has revolutionized many fields (LeCun et al. 2015). In
particular, convolutional neural networks have achieved remarkable
success in computer vision (Krizhevsky et al. 2012; Simonyan and
Zisserman 2014).

Recurrent neural networks (Hochreiter and Schmidhuber 1997; Cho
et al. 2014) have been widely used for sequence modeling. More
recently, transformer architectures (Vaswani et al. 2017; Devlin
et al. 2018) have shown superior performance.

## Related Work

Early approaches (Russell and Norvig 2009; Bishop 2006) focused on
hand-crafted features. Learning-based methods (LeCun et al. 2015;
Goodfellow et al. 2016) have since become dominant.

Specifically, Smith et al. (2019) proposed a novel framework. This
approach was later extended by Johnson (2020) and Lee et al. (2021).

## Methodology

Our method builds on the work of Brown et al. (2020) and Chen et al.
(2021). We incorporate several improvements (Lewis et al. 2020;
Liu et al. 2021) that address the limitations of previous approaches
(He et al. 2022).
```

### 参考文献列表

```markdown
## References

Bishop C. 2006. _Pattern Recognition and Machine Learning_. Springer,
    New York, NY.

Brown T., Mann B., Ryder N., et al. 2020. Language models are few-shot
    learners. In _Proceedings of Advances in Neural Information Processing
    Systems_ (NeurIPS '20), 1877-1901.

Chen L., Zhang M., and Wang H. 2021. Improved transformer training.
    _Journal of Machine Learning Research_ 22, 1 (2021), 123-145.

Cho K., Van Merriënboer B., Gulcehre C., et al. 2014. Learning phrase
    representations using RNN encoder-decoder for statistical machine
    translation. In _Proceedings of the Conference on Empirical Methods
    in Natural Language Processing_ (EMNLP '14), 1724-1734.

Devlin J., Chang M., Lee K., and Toutanova K. 2018. BERT: Pre-training
    of deep bidirectional transformers for language understanding.
    arXiv preprint arXiv:1810.04805.

Goodfellow I., Bengio Y., and Courville A. 2016. _Deep Learning_. MIT
    Press, Cambridge, MA.

He K., Zhang X., and Ren S. 2022. Deep residual learning for image
    recognition. _IEEE Transactions on Pattern Analysis and Machine
    Intelligence_ 44, 1 (2022), 123-145.

Hochreiter S. and Schmidhuber J. 1997. Long short-term memory. _Neural
    Computation_ 9, 8 (1997), 1735-1780.

Krizhevsky A., Sutskever I., and Hinton G. 2012. ImageNet classification
    with deep convolutional neural networks. In _Proceedings of Advances
    in Neural Information Processing Systems_ (NIPS '12), 1097-1105.

LeCun Y., Bengio Y., and Hinton G. 2015. Deep learning. _Nature_ 521, 7553
    (2015), 436-444.

Lee S., Wang H., and Chen L. 2021. Novel attention mechanisms. _ACM
    Transactions on Intelligent Systems and Technology_ 12, 3 (2021),
    Article 23, 23 pages.

Lewis M., Liu Y., et al. 2020. BART: Denoising sequence-to-sequence
    pre-training for natural language generation. In _Proceedings of
    the International Conference on Machine Learning_ (ICML '20), 1234.

Liu Y., Zhang M., Chen L., and Wang H. 2021. Understanding transformers.
    In _Proceedings of the ACM Conference on Learning Theory_ (COLT '21),
    567-580.

Russell S. and Norvig P. 2009. _Artificial Intelligence: A Modern
    Approach_ (3rd ed.). Prentice Hall, Upper Saddle River, NJ.

Simonyan K. and Zisserman A. 2014. Very deep convolutional networks for
    large-scale image recognition. arXiv preprint arXiv:1409.1556.

Smith J., Johnson A., and Lee B. 2019. A novel framework for deep learning.
    _ACM Transactions on Machine Learning_ 1, 1 (2019), Article 45.

Vaswani A., Shazeer N., Parmar N., et al. 2017. Attention is all you need.
    In _Proceedings of Advances in Neural Information Processing Systems_
    (NeurIPS '17), 5998-6008.
```

## 验证检查表

### 正文引用

- [ ] 单作者：`(Smith 2020)`
- [ ] 双作者：`(Smith and Johnson 2020)`
- [ ] 三作者以上：`(Smith et al. 2020)`
- [ ] 多引用用分号：`(Smith 2020; Johnson 2021)`
- [ ] 括号正确配对
- [ ] 年份正确

### 参考文献列表

- [ ] 按第一作者姓氏字母排序
- [ ] 作者格式：姓缩写. 名
- [ ] 包含年份
- [ ] 期刊/会议名完整
- [ ] 包含 DOI/URL

## 与 IEEE 的主要区别

| 特性 | IEEE | ACM |
|------|------|-----|
| 正文引用 | `[1]` | `(Smith 2020)` |
| 作者姓名 | 缩写 | 全名 |
| 排序 | 按出现顺序 | 按字母顺序 |
| 多作者 | 方括号范围 `[1]-[3]` | 分号分隔 `(A 2020; B 2021)` |

## 最佳实践

1. **字母排序**: 参考文献按第一作者字母排序
2. **作者一致**: 正文和文献列表使用相同作者名
3. **完整信息**: 包含所有必要的引用信息
4. **DOI**: 包含 DOI 链接（如有）
5. **缩写一致**: 使用标准期刊/会议名缩写

## 工作流程

```bash
# 1. 检查 ACM 格式
markdown-formatter format paper.md --check --preset acm

# 2. 查看详细报告
markdown-formatter format paper.md --check --format markdown

# 3. 修复引用问题（手动）

# 4. 验证参考文献列表
markdown-formatter format paper.md --check --enable reference-list-format

# 5. 最终检查
markdown-formatter format paper.md --check --preset acm
```
