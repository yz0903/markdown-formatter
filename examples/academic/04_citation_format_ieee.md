---
rule: citation-format
category: academic
type: check
difficulty: advanced
description: IEEE 引用格式验证
tags: [academic, citation, check, ieee]
---

# Citation Format (IEEE) 规则示例

## 规则说明

`citation-format` 规则验证 IEEE 格式的引用是否符合规范。

## IEEE 引用格式

### 正文引用格式

```markdown
单作者：
[1] 或 (Smith, 2020)

多作者：
[1, 2] 或 [1]-[3]

直接引用：
As shown in [1], the method...

多个引用：
Previous studies [1]-[3] have shown...
```

### 参考文献列表格式

```markdown
## References

[1] A. B. Smith, "Title of the paper," _Journal Name_, vol. 10, no. 2,
    pp. 123-145, Jan. 2020, doi: 10.1109/xxx.

[2] J. Doe and R. Johnson, "Book title," Publisher, City, 2nd ed., 2019.

[3] K. Lee, "Article title," _Conf. Proc. Name_, pp. 100-105, Mar. 2018.
```

## 输入示例

```markdown
# Research Paper

## Introduction

Deep learning has revolutionized many fields [1]. Convolutional neural
networks (CNNs) have shown remarkable performance in computer vision [2], [3].

Recent work [4]-[6] has demonstrated that...

## Related Work

Smith et al. [7] proposed a novel approach. However, this method has
limitations [8].

Our work builds on these ideas [9], [10].
```

## 检查结果

```
✅ Line 5: Valid IEEE citation: [1]
✅ Line 6: Valid IEEE citation: [2], [3]
✅ Line 8: Valid IEEE citation: [4]-[6]
✅ Line 11: Valid IEEE citation: [7]
✅ Line 12: Valid IEEE citation: [8]
✅ Line 14: Valid IEEE citation: [9], [10]
```

## 使用方法

### CLI

```bash
# IEEE 格式检查
markdown-formatter format paper.md --preset ieee

# 仅检查引用格式
markdown-formatter format paper.md --check --enable citation-format \
  --citation-style ieee
```

### Python API

```python
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset

engine = FormatEngine()
engine.register_all()

# 使用 IEEE 预设
result = engine.format(content, **get_preset("ieee"))

# 检查引用
for issue in result.lint_results:
    if issue.rule_id == "citation-format":
        print(f"Line {issue.line}: {issue.message}")
```

## IEEE 引用格式规范

### 单个引用

```markdown
# ✅ 正确
This method was proposed in [1].
As discussed in [2], the approach...

# ❌ 错误
This method was proposed in (1).     # 应该用方括号
As discussed in [2], the approach...  # 正确
```

### 多个引用

```markdown
# ✅ 正确 - 逗号分隔
Previous studies [1, 2, 3] have shown...

# ✅ 正确 - 范围表示
Related work [1]-[5] covers various aspects...

# ✅ 正确 - 混合
Recent advances [1], [3]-[5] suggest...
```

### 引用位置

```markdown
# ✅ 句尾引用（推荐）
The method was effective [1].

# ✅ 句中引用
Smith [1] proposed a new method.

# ✅ 多引用
Several studies [1]-[3] confirm this.
```

## 参考文献列表格式

### 期刊论文

```markdown
[1] G. E. Hinton, S. Osindero, and Y. W. Teh, "A fast learning algorithm
    for deep belief nets," _Neural Computation_, vol. 18, no. 7,
    pp. 1527-1554, Jul. 2006.
```

**格式：** 作者缩写, "标题", _期刊名_, 卷号, 期号, 页码, 月份 年份.

### 会议论文

```markdown
[2] A. Krizhevsky, I. Sutskever, and G. E. Hinton, "ImageNet classification
    with deep convolutional neural networks," in _Proc. Advances in Neural
    Information Processing Systems_, 2012, pp. 1097-1105.
```

**格式：** 作者, "标题", in _会议论文集_, 年份, 页码.

### 书籍

```markdown
[3] I. Goodfellow, Y. Bengio, and A. Courville, _Deep Learning_,
    MIT Press, 2016.
```

**格式：** 作者, _书名_, 出版社, 年份.

### 预印本

```markdown
[4] J. Devlin et al., "BERT: Pre-training of deep bidirectional transformers
    for language understanding," arXiv preprint arXiv:1810.04805, 2018.
```

## 预设配置

| 预设 | citation_style | 说明 |
|------|---------------|------|
| **ieee** | **ieee** | IEEE 引用格式 |
| acm | acm | ACM 引用格式 |
| apa | apa | APA 引用格式 |

## 相关规则

- [reference-list-format](../academic/07_reference_list.md) - 参考文献列表格式
- [figure-reference](../academic/08_figure_reference.md) - 图表引用检查
- [ieee-paper](../academic/10_ieee_paper.md) - IEEE 完整示例

## 注意事项

- **仅检查，不修改**: 这是一个检查规则
- **编号连续**: 引用编号应按出现顺序
- **括号匹配**: 检查方括号是否正确配对
- **格式一致性**: 所有引用应使用相同格式

## 技术细节

- **规则ID**: `citation-format`
- **类别**: `RuleCategory.ACADEMIC`
- **默认启用**: 是（在 ieee/acm/apa 预设中）
- **自动修复**: 否
- **检查报告**: 是
- **严重程度**: `LintSeverity.WARNING`
- **配置选项**: `citation_style`

## 常见错误

### 错误 1: 括号不匹配

```markdown
# ❌ 错误
As shown in [1, the method...    # 缺少闭合括号
Previous studies [2-3] show...   # 范围缺少方括号

# ✅ 正确
As shown in [1], the method...
Previous studies [2]-[3] show...
```

### 错误 2: 编号格式错误

```markdown
# ❌ 错误
As discussed in (1), the method...
The results are shown in [Ref. 1]...

# ✅ 正确
As discussed in [1], the method...
The results are shown in [1]...
```

### 错误 3: 空格问题

```markdown
# ❌ 不推荐
Previous work[1] shows...        # 缺少空格
Research by Smith[2] demonstrated...

# ✅ 推荐
Previous work [1] shows...
Research by Smith [2] demonstrated...
```

## 完整示例

### 正文引用

```markdown
## Introduction

Deep learning has revolutionized many fields [1]. In particular,
convolutional neural networks (CNNs) have achieved remarkable success
in computer vision tasks [2], [3].

Recurrent neural networks (RNNs) [4]-[6] have been widely used for
sequence modeling. More recently, transformer architectures [7], [8]
have shown superior performance.

## Related Work

Early approaches [9], [10] focused on hand-crafted features.
Learning-based methods [11]-[15] have since become dominant.

Specifically, Smith et al. [16] proposed a novel framework.
This approach was later extended by Johnson [17] and Lee [18].

## Methodology

Our method builds on the work of [19]-[21]. We incorporate
several improvements [22], [23] that address the limitations
of previous approaches [24].
```

### 参考文献列表

```markdown
## References

[1] Y. LeCun, Y. Bengio, and G. Hinton, "Deep learning," _Nature_,
    vol. 521, no. 7553, pp. 436-444, May 2015.

[2] A. Krizhevsky, I. Sutskever, and G. E. Hinton, "ImageNet
    classification with deep convolutional neural networks," in _Proc.
    Advances in Neural Information Processing Systems_, 2012,
    pp. 1097-1105.

[3] K. Simonyan and A. Zisserman, "Very deep convolutional networks
    for large-scale image recognition," arXiv preprint arXiv:1409.1556, 2014.

[4] S. Hochreiter and J. Schmidhuber, "Long short-term memory,"
    _Neural Computation_, vol. 9, no. 8, pp. 1735-1780, Nov. 1997.

[5] J. Chung et al., "Empirical evaluation of gated recurrent neural
    networks on sequence modeling," arXiv preprint arXiv:1412.3555, 2014.

[6] I. Sutskever, O. Vinyals, and Q. V. Le, "Sequence to sequence
    learning with neural networks," in _Proc. Advances in Neural
    Information Processing Systems_, 2014, pp. 3104-3112.

[7] A. Vaswani et al., "Attention is all you need," in _Proc. Advances
    in Neural Information Processing Systems_, 2017, pp. 5998-6008.

[8] J. Devlin et al., "BERT: Pre-training of deep bidirectional
    transformers for language understanding," arXiv preprint
    arXiv:1810.04805, 2018.
```

## 验证检查表

### 正文引用

- [ ] 使用方括号 `[1]` 而非圆括号
- [ ] 引用编号按出现顺序递增
- [ ] 多个引用用逗号 `[1, 2]` 或范围 `[1]-[3]` 分隔
- [ ] 引用前有空格 `work [1] shows`
- [ ] 括号正确配对

### 参考文献列表

- [ ] 编号连续，从 [1] 开始
- [ ] 格式符合 IEEE 规范
- [ ] 作者使用缩写
- [ ] 期刊名用斜体
- [ ] 包含 DOI（如有）

## 最佳实践

1. **顺序引用**: 按首次出现顺序编号
2. **一致格式**: 所有引用使用相同格式
3. **完整信息**: 参考文献包含所有必要信息
4. **DOI**: 包含 DOI 链接（如有）
5. **更新引用**: 删除文献时重新编号

## 工作流程

```bash
# 1. 检查引用格式
markdown-formatter format paper.md --check --preset ieee

# 2. 查看详细报告
markdown-formatter format paper.md --check --format markdown

# 3. 修复引用问题（手动）

# 4. 验证引用编号
markdown-formatter format paper.md --check --enable figure-reference

# 5. 最终检查
markdown-formatter format paper.md --check --preset ieee
```
