"""
Tests for whitespace rules.
"""

import pytest
from markdown_formatter.rules.whitespace import (
    ConsecutiveBlanksRule,
    EofNewlineRule,
    TrailingSpacesRule,
)


def test_trailing_spaces_removes_spaces() -> None:
    """Test TrailingSpacesRule removes trailing spaces."""
    rule = TrailingSpacesRule()
    content = "Line 1  \nLine 2\t\nLine 3\n"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    assert result == "Line 1\nLine 2\nLine 3\n"


def test_trailing_spaces_preserves_code_blocks() -> None:
    """Test TrailingSpacesRule preserves code blocks."""
    rule = TrailingSpacesRule()
    content = "Text  \n```\ncode  \n```\nMore  \n"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    # Trailing spaces in code block should be preserved
    assert "code  " in result
    assert result.endswith("More\n")


def test_eof_newline_adds_newline() -> None:
    """Test EofNewlineRule adds newline at EOF."""
    rule = EofNewlineRule()
    content = "Content"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    assert result == "Content\n"


def test_eof_newline_handles_existing_newlines() -> None:
    """Test EofNewlineRule handles existing newlines."""
    rule = EofNewlineRule()
    content = "Content\n\n\n"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    assert result == "Content\n"


def test_consecutive_blanks_reduces_blanks() -> None:
    """Test ConsecutiveBlanksRule reduces blank lines."""
    rule = ConsecutiveBlanksRule()

    class Options:
        max_consecutive_blank_lines = 1

    content = "Para 1\n\n\n\nPara 2\n"
    result = rule.fix(content, Options())

    assert result == "Para 1\n\nPara 2\n"


def test_consecutive_blanks_preserves_code_blocks() -> None:
    """Test ConsecutiveBlanksRule preserves code block content."""
    rule = ConsecutiveBlanksRule()

    class Options:
        max_consecutive_blank_lines = 1

    content = "Text\n\n```\ncode\n\n\nblock\n```\n\n\nMore\n"
    result = rule.fix(content, Options())

    # Blank lines inside code block should be preserved
    assert "code\n\n\nblock" in result
