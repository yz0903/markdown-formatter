"""
Tests for list rules.
"""

import pytest
from markdown_formatter.rules.list import ListIndentRule, ListMarkerStyleRule


def test_list_marker_style_converts_to_minus() -> None:
    """Test ListMarkerStyleRule converts markers to -."""
    rule = ListMarkerStyleRule()

    class Options:
        list_marker = "-"

    content = "* Item 1\n+ Item 2\n"
    result = rule.fix(content, Options())

    assert result == "- Item 1\n- Item 2\n"


def test_list_marker_style_preserves_code_blocks() -> None:
    """Test ListMarkerStyleRule preserves code blocks."""
    rule = ListMarkerStyleRule()

    class Options:
        list_marker = "-"

    content = "* Item\n```\n* code\n```\n"
    result = rule.fix(content, Options())

    # Code blocks should be protected, content outside code blocks should be converted
    assert "- Item\n```\n* code\n```\n" == result


def test_list_indent_standardizes() -> None:
    """Test ListIndentRule standardizes indentation."""
    rule = ListIndentRule()

    class Options:
        list_indent_size = 2

    content = "- Item 1\n  - Sub 1\n    - Sub 2\n"
    result = rule.fix(content, Options())

    # Should standardize to 2-space increments
    assert result == "- Item 1\n  - Sub 1\n    - Sub 2\n"
