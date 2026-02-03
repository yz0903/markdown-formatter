"""
Tests for heading tree utility functions.
"""

import pytest

from markdown_formatter.utils.heading_tree import (
    HeadingNode,
    _generate_anchor,
    _is_in_code_fence,
    count_all_headings,
    extract_heading_tree,
    flatten_headings,
    _has_unclosed_fence,
)


class TestGenerateAnchor:
    """Tests for _generate_anchor function."""

    def test_simple_text(self):
        """Test generating anchor from simple text."""
        assert _generate_anchor("Hello World") == "hello-world"

    def test_with_special_chars(self):
        """Test generating anchor with special characters."""
        assert _generate_anchor("Hello, World!") == "hello-world"

    def test_with_underscores(self):
        """Test generating anchor with underscores."""
        assert _generate_anchor("hello_world_test") == "hello-world-test"

    def test_with_multiple_spaces(self):
        """Test generating anchor with multiple spaces."""
        assert _generate_anchor("hello  world  test") == "hello-world-test"

    def test_with_existing_hyphens(self):
        """Test generating anchor with existing hyphens."""
        assert _generate_anchor("hello-world") == "hello-world"

    def test_leading_trailing_hyphens(self):
        """Test generating anchor with leading/trailing special chars."""
        assert _generate_anchor("---hello---") == "hello"


class TestIsInCodeFence:
    """Tests for _is_in_code_fence function."""

    def test_not_in_fence(self):
        """Test line outside code fence."""
        state = {"inFence": False, "fence": None}
        assert not _is_in_code_fence("regular line", state)

    def test_enter_fence(self):
        """Test entering a code fence."""
        state = {"inFence": False, "fence": None}
        _is_in_code_fence("```python", state)
        assert state["inFence"] is True
        assert state["fence"] == "```"

    def test_inside_fence(self):
        """Test line inside code fence."""
        state = {"inFence": True, "fence": "```"}
        assert _is_in_code_fence("code line", state)
        assert _is_in_code_fence("# Not a heading", state)

    def test_exit_fence(self):
        """Test exiting a code fence."""
        state = {"inFence": True, "fence": "```"}
        _is_in_code_fence("```", state)
        assert state["inFence"] is False
        assert state["fence"] is None

    def test_tilde_fence(self):
        """Test tilde code fence."""
        state = {"inFence": False, "fence": None}
        _is_in_code_fence("~~~python", state)
        assert state["inFence"] is True
        assert state["fence"] == "~~~"

    def test_mismatched_fence(self):
        """Test mismatched fence markers."""
        state = {"inFence": True, "fence": "```"}
        _is_in_code_fence("~~~", state)
        # Should not exit with different fence marker
        assert state["inFence"] is True


class TestExtractHeadingTree:
    """Tests for extract_heading_tree function."""

    def test_no_headings(self):
        """Test content with no headings."""
        content = "Just some regular text.\nNo headings here."
        headings = extract_heading_tree(content)
        assert headings == []

    def test_single_heading(self):
        """Test content with a single heading."""
        content = "# Heading 1"
        headings = extract_heading_tree(content)
        assert len(headings) == 1
        assert headings[0].level == 1
        assert headings[0].text == "Heading 1"
        assert headings[0].line == 1

    def test_flat_headings(self):
        """Test content with multiple headings at same level."""
        content = """# Heading 1
Some content.

# Heading 2
More content."""
        headings = extract_heading_tree(content)
        assert len(headings) == 2
        assert headings[0].text == "Heading 1"
        assert headings[1].text == "Heading 2"

    def test_nested_headings(self):
        """Test content with nested headings."""
        content = """# H1
## H2
### H3"""
        headings = extract_heading_tree(content)
        assert len(headings) == 1
        assert headings[0].level == 1
        assert len(headings[0].children) == 1
        assert headings[0].children[0].level == 2
        assert len(headings[0].children[0].children) == 1
        assert headings[0].children[0].children[0].level == 3

    def test_parent_relationships(self):
        """Test parent-child relationships."""
        content = """# H1
## H2
### H3
## H2-2"""
        headings = extract_heading_tree(content)
        h1 = headings[0]
        h2_1 = h1.children[0]
        h3 = h2_1.children[0]
        h2_2 = h1.children[1]

        assert h1.parent is None
        assert h2_1.parent is h1
        assert h3.parent is h2_1
        assert h2_2.parent is h1

    def test_headings_in_code_block(self):
        """Test that headings in code blocks are ignored."""
        content = """# Real Heading

```
# Not a Heading
## Also Not a Heading
```

# Another Real Heading"""
        headings = extract_heading_tree(content)
        assert len(headings) == 2
        assert headings[0].text == "Real Heading"
        assert headings[1].text == "Another Real Heading"

    def test_heading_with_anchor(self):
        """Test anchor generation for headings."""
        content = "# Hello World!"
        headings = extract_heading_tree(content)
        assert headings[0].anchor == "hello-world"

    def test_complex_nesting(self):
        """Test complex heading structure."""
        content = """# H1
## H2-1
### H3-1
## H2-2
### H3-2
#### H4
# H1-2"""
        headings = extract_heading_tree(content)
        assert len(headings) == 2
        assert len(headings[0].children) == 2
        assert len(headings[0].children[0].children) == 1
        assert len(headings[0].children[1].children) == 1
        assert len(headings[0].children[1].children[0].children) == 1


class TestCountAllHeadings:
    """Tests for count_all_headings function."""

    def test_empty_list(self):
        """Test counting with empty list."""
        assert count_all_headings([]) == 0

    def test_flat_list(self):
        """Test counting flat heading list."""
        nodes = [
            HeadingNode(level=1, text="H1", line=1, anchor="h1"),
            HeadingNode(level=1, text="H2", line=2, anchor="h2"),
        ]
        assert count_all_headings(nodes) == 2

    def test_nested_list(self):
        """Test counting nested headings."""
        nodes = [
            HeadingNode(level=1, text="H1", line=1, anchor="h1", children=[
                HeadingNode(level=2, text="H2", line=2, anchor="h2", children=[
                    HeadingNode(level=3, text="H3", line=3, anchor="h3"),
                ]),
            ]),
        ]
        assert count_all_headings(nodes) == 3


class TestFlattenHeadings:
    """Tests for flatten_headings function."""

    def test_empty_list(self):
        """Test flattening empty list."""
        assert flatten_headings([]) == []

    def test_flat_list(self):
        """Test flattening flat heading list."""
        nodes = [
            HeadingNode(level=1, text="H1", line=1, anchor="h1"),
            HeadingNode(level=1, text="H2", line=2, anchor="h2"),
        ]
        result = flatten_headings(nodes)
        assert len(result) == 2
        assert result[0].text == "H1"
        assert result[1].text == "H2"

    def test_nested_list(self):
        """Test flattening nested headings."""
        nodes = [
            HeadingNode(level=1, text="H1", line=1, anchor="h1", children=[
                HeadingNode(level=2, text="H2", line=2, anchor="h2", children=[
                    HeadingNode(level=3, text="H3", line=3, anchor="h3"),
                ]),
            ]),
        ]
        result = flatten_headings(nodes)
        assert len(result) == 3
        assert [n.text for n in result] == ["H1", "H2", "H3"]


class TestIsInCodeFenceEnhanced:
    """增强的代码围栏检测测试"""

    def test_incomplete_fence_auto_reset(self):
        """测试不完整围栏时遇到标题自动重置状态"""
        content = """# H1
```python
# Some code here
x = 1
## H2
"""
        headings = extract_heading_tree(content)
        # H2 应该被检测到（因为代码块内已有非标题内容，假设围栏未关闭）
        assert len(headings) == 1
        assert headings[0].text == "H1"
        assert len(headings[0].children) == 1
        assert headings[0].children[0].text == "H2"

    def test_fence_without_leading_spaces_only(self):
        """测试只支持行首的代码围栏"""
        state = {"inFence": False, "fence": None}
        # 标准围栏应该被识别
        assert _is_in_code_fence("```python", state) is True
        assert state["inFence"] is True

        # 重置状态
        state = {"inFence": False, "fence": None}
        # 带空格的围栏不应该被识别（不支持非标准 Markdown）
        assert _is_in_code_fence("  ```python", state) is False
        assert state["inFence"] is False

    def test_yaml_frontmatter_skipped(self):
        """测试 YAML frontmatter 被正确跳过"""
        content = """---
title: Test
description: Test document
---

# H1
## H2
"""
        headings = extract_heading_tree(content)
        assert len(headings) == 1
        assert headings[0].text == "H1"
        assert headings[0].line == 6  # 前5行是 frontmatter
        assert len(headings[0].children) == 1
        assert headings[0].children[0].text == "H2"

    def test_nested_fences(self):
        """测试嵌套代码围栏"""
        content = """# H1
```
```python
nested
```
```
## H2
"""
        headings = extract_heading_tree(content)
        # H2 应该被识别（第一个 ``` 结束了外层围栏）
        assert len([h for h in flatten_headings(headings) if h.text == "H2"]) == 1

    def test_incomplete_fence_multiple_headings(self):
        """测试不完整围栏后的多个标题都能被识别"""
        content = """# H1
```python
code here
## H2
### H3
# H4
"""
        headings = extract_heading_tree(content)
        flattened = flatten_headings(headings)
        assert len(flattened) == 4
        assert [h.text for h in flattened] == ["H1", "H2", "H3", "H4"]

    def test_complete_fence_still_works(self):
        """测试完整的代码围栏仍然正常工作"""
        content = """# H1
```
## Not a heading
```
## H2
"""
        headings = extract_heading_tree(content)
        flattened = flatten_headings(headings)
        assert len(flattened) == 2
        assert [h.text for h in flattened] == ["H1", "H2"]


class TestHasUnclosedFence:
    """Tests for _has_unclosed_fence function."""

    def test_closed_fence(self):
        """Test document with properly closed fence."""
        content = """```python
code
```"""
        assert not _has_unclosed_fence(content)

    def test_unclosed_fence(self):
        """Test document with unclosed fence."""
        content = """```python
code
without closing"""
        assert _has_unclosed_fence(content)

    def test_multiple_closed_fences(self):
        """Test document with multiple closed fences."""
        content = """```python
code1
```
text
```python
code2
```"""
        assert not _has_unclosed_fence(content)

    def test_no_fences(self):
        """Test document with no fences."""
        content = "# Heading\n\nJust text"
        assert not _has_unclosed_fence(content)

    def test_tilde_fence(self):
        """Test with tilde fences."""
        content = """~~~python
code
~~~"""
        assert not _has_unclosed_fence(content)

    def test_mixed_fence_types(self):
        """Test with mixed fence types."""
        content = """```python
code
```
~~~ruby
code
~~~"""
        assert not _has_unclosed_fence(content)
