"""
Tests for heading rules.
"""

import pytest
from markdown_formatter.rules.heading import HeadingBlankLinesRule, HeadingSpaceRule


def test_heading_space_adds_space() -> None:
    """Test HeadingSpaceRule adds space after #."""
    rule = HeadingSpaceRule()
    content = "#Heading\n##Sub  \n"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    assert result == "# Heading\n## Sub  \n"


def test_heading_space_preserves_existing_space() -> None:
    """Test HeadingSpaceRule doesn't double-add spaces."""
    rule = HeadingSpaceRule()
    content = "# Heading\n## Sub\n"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    assert result == "# Heading\n## Sub\n"


def test_heading_blank_lines_adds_blanks() -> None:
    """Test HeadingBlankLinesRule adds blank lines."""
    rule = HeadingBlankLinesRule()

    class Options:
        heading_blank_lines_before = 1
        heading_blank_lines_after = 1

    content = "Text\n# Heading\nMore text\n"
    result = rule.fix(content, Options())

    assert result == "Text\n\n# Heading\n\nMore text\n"


def test_heading_blank_lines_respects_config() -> None:
    """Test HeadingBlankLinesRule respects configuration."""
    rule = HeadingBlankLinesRule()

    class Options:
        heading_blank_lines_before = 2
        heading_blank_lines_after = 0

    content = "Text\n# Heading\nMore text\n"
    result = rule.fix(content, Options())

    assert result == "Text\n\n\n# Heading\nMore text\n"
