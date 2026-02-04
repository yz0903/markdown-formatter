---
rule: citation-format
category: academic
type: check
difficulty: advanced
description: APA 引用格式验证
tags: [academic, citation, check, apa]
---

# Citation Format (APA) 规则示例

## 规则说明

`citation-format` 规则验证 APA (American Psychological Association) 格式的引用。

## APA 引用格式

### 正文引用格式

```markdown
括号内引用：
(Smith, 2020)

作者在叙述中：
Smith (2020) proposed...

多作者：
(Smith & Johnson, 2019)
(Smith, Johnson, & Lee, 2018) 或 (Smith et al., 2018)

多个引用：
(Lee, 2019; Wang, 2020)
```

### 参考文献列表格式

```markdown
## References

Brown, T., Mann, B., Ryder, N., & Brody, T. (2020). Language models are
    few-shot learners. _Nature_, _587_(3), 45-50. https://doi.org/10.1038/s41586

Smith, J. A. (2019). _Title of the book_ (2nd ed.). Publisher. https://doi.org/xxx

Wang, H., Chen, L., & Zhang, M. (2018). Article title. _Journal Name_, _10_(2),
    123-145. https://doi.org/10.1037/0000000
```

## 输入示例

```markdown
# Research Paper

## Introduction

Deep learning has revolutionized many fields (LeCun, Bengio, & Hinton, 2015).
Convolutional neural networks have shown remarkable performance
(Krizhevsky, Sutskever, & Hinton, 2012; Simonyan & Zisserman, 2014).

Recent work (Vaswani et al., 2017; Devlin et al., 2018) has demonstrated
that transformers achieve state-of-the-art results.

## Related Work

Smith et al. (2019) proposed a novel approach. However, this method
has limitations (Johnson, 2020).

Our work builds on these ideas (Lee et al., 2021; Wang, 2022).
```

## 使用方法

```bash
markdown-formatter format paper.md --preset apa
markdown-formatter format paper.md --check --citation-style apa
```

## APA 格式规范

### 单作者

```markdown
# ✅ 正确
Smith (2020) proposed a new method.
The method was effective (Smith, 2020).

# ❌ 错误
[1] proposed a new method.        # 不应该用方括号
(Smith 2020)                      # 缺少逗号
```

### 双作者

```markdown
# ✅ 正确 - 叙述中
Smith and Johnson (2019) proposed...

# ✅ 正确 - 括号内
(Smith & Johnson, 2019) show...

# ❌ 错误
(Smith and Johnson, 2019)         # 括号内应该用 &
Smith & Johnson (2019) proposed   # 叙述中应该用 and
```

### 三个或更多作者

```markdown
# ✅ 正文 - 使用 et al.
(Smith et al., 2020) show...
Smith et al. (2020) proposed...

# ✅ 参考文献 - 首次引用列出所有作者
Brown, T., Mann, B., Ryder, N., & Brody, T. (2020).

# ✅ 参考文献 - 后续引用
Brown et al. (2020).

# ❌ 错误
(Smith, Johnson, & Lee, 2020)      # 正文应该用 et al.
```

### 多个引用

```markdown
# ✅ 正确 - 按字母排序，分号分隔
(Lee, 2019; Wang, 2020; Chen, 2021)

# ✅ 同一作者多篇文章
(Smith, 2019, 2020) 或 (Smith, 2019a, 2019b)

# ❌ 错误
(Wang, 2020; Lee, 2019)            # 应按字母顺序
(Smith 2019; Johnson 2020)         # 缺少逗号
```

## 与 IEEE/ACM 的区别

| 特性 | IEEE | ACM | APA |
|------|------|-----|-----|
| 正文引用 | `[1]` | `(Smith 2020)` | `(Smith, 2020)` |
| 双作者 | `[1], [2]` | `(Smith and Johnson 2020)` | `(Smith & Johnson, 2020)` |
| 多作者 | `[1]-[3]` | `(Smith et al. 2020)` | `(Smith et al., 2020)` |
| 叙述中 | `Smith [1]` | `Smith (2020)` | `Smith (2020)` |

## 参考文献格式

### 期刊文章

```
Author, A. A., & Author, B. B. (Year). Title of the article.
_Title of Periodical, _xx_(x), pp-pp. https://doi.org/xxxx
```

### 书籍

```
Author, A. A. (Year). _Title of work_ (xx ed.). Publisher. DOI
```

### 会议论文

```
Author, A. A., & Author, B. B. (Year, Month). Title of the paper.
In _Proceedings of the Conference Name_ (pp. xxx-xxx). Publisher. DOI
```

## 预设配置

| 预设 | citation_style | max_paragraph_chars |
|------|---------------|---------------------|
| ieee | ieee | 800 |
| acm | acm | 800 |
| **apa** | **apa** | **600** |

## 验证检查表

### 正文引用

- [ ] 单作者：`(Smith, 2020)`
- [ ] 双作者括号内：`(Smith & Johnson, 2020)`
- [ ] 双作者叙述中：`Smith and Johnson (2020)`
- [ ] 三作者以上：`(Smith et al., 2020)`
- [ ] 多引用按字母排序：`(Lee, 2019; Wang, 2020)`
- [ ] 同作者同年：`(Smith, 2020a, 2020b)`

### 参考文献列表

- [ ] 按第一作者姓氏字母排序
- [ ] 作者格式：姓, 名缩写.
- [ ] 期刊/书名斜体
- [ ] 包含 DOI/URL
- [ ] 悬挂缩进
