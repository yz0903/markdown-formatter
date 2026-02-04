---
rule: reference-list-format
category: academic
type: check
difficulty: advanced
description: 参考文献列表格式验证
tags: [academic, reference, check, ieee, acm, apa]
---

# Reference List Format 规则示例

## 规则说明

`reference-list-format` 规则验证参考文献列表的格式是否符合规范。

## 不同格式的参考文献列表

### IEEE 格式

```markdown
## References

[1] G. E. Hinton, S. Osindero, and Y. W. Teh, "A fast learning algorithm
    for deep belief nets," _Neural Computation_, vol. 18, no. 7,
    pp. 1527-1554, Jul. 2006.

[2] A. Krizhevsky, I. Sutskever, and G. E. Hinton, "ImageNet classification
    with deep convolutional neural networks," in _Proc. Advances in Neural
    Information Processing Systems_, 2012, pp. 1097-1105.

[3] I. Goodfellow, Y. Bengio, and A. Courville, _Deep Learning_,
    MIT Press, 2016.
```

**特点：**
- 方括号编号 `[1]`
- 按出现顺序编号
- 作者缩写：G. E. Hinton
- 期刊名斜体
- 卷期信息：vol. 18, no. 7
- 页码：pp. 1527-1554

### ACM 格式

```markdown
## References

Hinton GE, Osindero S, and Teh YW. 2006. A fast learning algorithm for
    deep belief nets. _Neural Computation_ 18, 7 (2006), 1527-1554. DOI:
    https://doi.org/10.1162/neco.2006.18.7.1527

Krizhevsky A, Sutskever I, and Hinton GE. 2012. ImageNet classification
    with deep convolutional neural networks. In _Proceedings of Advances
    in Neural Information Processing Systems_, 1097-1105.

Goodfellow I, Bengio Y, and Courville A. 2016. _Deep Learning_. MIT Press.
```

**特点：**
- 无编号
- 按第一作者字母排序
- 作者：姓在前，缩写名在后
- 期刊名斜体
- DOI 格式：DOI: https://doi.org/xxx

### APA 格式

```markdown
## References

Brown, T., Mann, B., Ryder, N., & Brody, T. (2020). Language models are
    few-shot learners. _Nature_, _587_(3), 45-50. https://doi.org/10.1038/s41586

Devlin, J., Chang, M., Lee, K., & Toutanova, K. (2018). BERT: Pre-training
    of deep bidirectional transformers for language understanding. arXiv
    preprint arXiv:1810.04805.

Goodfellow, I., Bengio, Y., & Courville, A. (2016). _Deep learning_. MIT Press.
```

**特点：**
- 无编号
- 按第一作者字母排序
- 作者：姓, 缩写名.
- 年份在作者后
- 期刊/书名斜体
- DOI/URL 完整格式

## 使用方法

### CLI

```bash
# IEEE 格式
markdown-formatter format paper.md --preset ieee

# ACM 格式
markdown-formatter format paper.md --preset acm

# APA 格式
markdown-formatter format paper.md --preset apa
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset

engine = FormatEngine()
engine.register_all()

result = engine.format(content, **get_preset("ieee"))
```

## 检查内容

| 检查项 | IEEE | ACM | APA |
|--------|------|-----|-----|
| 编号连续 | ✅ | - | - |
| 按字母排序 | - | ✅ | ✅ |
| 作者格式 | ✅ | ✅ | ✅ |
| 期刊斜体 | ✅ | ✅ | ✅ |
| 包含 DOI | 推荐 | 推荐 | ✅ |
| 标题格式 | ✅ | ✅ | ✅ |

## 预设配置

| 预设 | reference-list-format |
|------|---------------------|
| ieee | ✅ IEEE 格式 |
| acm | ✅ ACM 格式 |
| apa | ✅ APA 格式 |

## 相关规则

- [citation-format](../academic/04_citation_format_ieee.md) - 引用格式检查
- [figure-reference](../academic/08_figure_reference.md) - 图表引用检查

## 注意事项

- **仅检查，不修改**: 这是一个检查规则
- **格式一致性**: 所有条目使用相同格式
- **完整信息**: 检查必要信息是否完整
- **DOI 格式**: DOI 链接格式是否正确

## 技术细节

- **规则ID**: `reference-list-format`
- **类别**: `RuleCategory.ACADEMIC`
- **默认启用**: 是（在学术预设中）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.ERROR`

## 完整示例对比

### 同一组文献的不同格式

#### IEEE

```markdown
[1] Y. LeCun, Y. Bengio, and G. Hinton, "Deep learning," _Nature_, vol. 521,
    no. 7553, pp. 436-444, May 2015.

[2] A. Vaswani et al., "Attention is all you need," in _Proc. Advances in
    Neural Information Processing Systems_, 2017, pp. 5998-6008.
```

#### ACM

```markdown
LeCun Y, Bengio Y, and Hinton G. 2015. Deep learning. _Nature_ 521, 7553
    (2015), 436-444. DOI:https://doi.org/10.1038/nature14539

Vaswani A, Shazeer N, Parmar N, et al. 2017. Attention is all you need.
    In _Proceedings of Advances in Neural Information Processing Systems_,
    5998-6008.
```

#### APA

```markdown
LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. _Nature_, _521_(7553),
    436-444. https://doi.org/10.1038/nature14539

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N.,
    Kaiser, Ł., & Polosukhin, I. (2017). Attention is all you need. In
    _Proceedings of Advances in Neural Information Processing Systems_
    (pp. 5998-6008).
```

## 常见错误

### 错误 1: 编号不连续（IEEE）

```markdown
# ❌ 错误
[1] First paper
[3] Third paper    # 跳过了 [2]

# ✅ 正确
[1] First paper
[2] Second paper
[3] Third paper
```

### 错误 2: 排序错误（ACM/APA）

```markdown
# ❌ 错误 - 未按字母排序
Smith J. 2020. ...
Lee A. 2019. ...      # Smith 应在 Lee 后面
Wang B. 2021. ...

# ✅ 正确
Lee A. 2019. ...
Smith J. 2020. ...
Wang B. 2021. ...
```

### 错误 3: 作者格式不一致

```markdown
# ❌ 混合格式
[1] Smith, J. (2020). ...
[2] J. Smith et al. ...     # 格式不一致

# ✅ 一致格式
[1] J. Smith, A. Johnson, and B. Lee, ...
[2] J. Smith, C. Chen, and D. Wang, ...
```

## 验证检查表

### IEEE 格式

- [ ] 编号从 [1] 开始
- [ ] 编号连续无跳跃
- [ ] 作者缩写：G. E. Hinton
- [ ] 期刊名斜体
- [ ] 包含卷期页码

### ACM 格式

- [ ] 按第一作者字母排序
- [ ] 作者：姓缩写名
- [ ] 期刊名斜体
- [ ] DOI 格式正确

### APA 格式

- [ ] 按第一作者字母排序
- [ ] 作者：姓, 缩写名.
- [ ] 年份在作者后
- [ ] 期刊/书名斜体
- [ ] DOI/URL 完整

## 最佳实践

1. **使用文献管理软件**: EndNote, Zotero, Mendeley
2. **保持格式一致**: 所有条目使用相同格式
3. **完整信息**: 包含所有必要的引用信息
4. **检查 DOI**: 确保 DOI 链接有效
5. **定期更新**: 添加新文献时检查格式

## 工作流程

```bash
# 1. 检查参考文献列表
markdown-formatter format paper.md --check --preset ieee

# 2. 查看详细报告
markdown-formatter format paper.md --check --format markdown

# 3. 修复格式问题（手动）

# 4. 验证正文引用匹配
markdown-formatter format paper.md --check --enable figure-reference

# 5. 最终检查
markdown-formatter format paper.md --check --preset ieee
```
