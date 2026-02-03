"""
Tests for academic lint rules.
"""

import pytest
from markdown_formatter.rules.academic import (
    AbstractFormatRule,
    CitationFormatRule,
    HeadingNumberingRule,
)


def test_heading_numbering_detects_missing() -> None:
    """Test HeadingNumberingRule detects missing numbering."""
    rule = HeadingNumberingRule()
    content = "# 1. Section\n\n# Subsection\n"
    options = type("Options", (), {})()

    results = rule.lint(content, options)

    # Should detect missing numbering on second heading
    assert len(results) > 0
    assert any("missing" in r.message.lower() for r in results)


def test_heading_numbering_detects_sequence() -> None:
    """Test HeadingNumberingRule detects sequence issues."""
    rule = HeadingNumberingRule()
    content = "# 1. Section\n\n# 3. Section\n"
    options = type("Options", (), {})()

    results = rule.lint(content, options)

    # Should detect wrong sequence
    assert len(results) > 0


def test_citation_format_detects_wrong_style() -> None:
    """Test CitationFormatRule detects wrong citation style."""
    rule = CitationFormatRule()

    class Options:
        citation_style = "ieee"

    content = "According to (Smith, 2024)...\n"
    results = rule.lint(content, Options())

    # Should detect APA style when IEEE is expected
    assert len(results) > 0


def test_abstract_format_detects_missing() -> None:
    """Test AbstractFormatRule detects missing abstract."""
    rule = AbstractFormatRule()
    content = "# Introduction\n\nContent.\n"
    options = type("Options", (), {})()

    results = rule.lint(content, options)

    # Should detect missing abstract
    assert len(results) > 0
    assert any("missing" in r.message.lower() for r in results)


def test_abstract_format_passes_with_abstract() -> None:
    """Test AbstractFormatRule passes with abstract present."""
    rule = AbstractFormatRule()
    content = "# Abstract\n\nThis is the abstract.\n\n# Introduction\n"
    options = type("Options", (), {})()

    results = rule.lint(content, options)

    # Should not detect missing abstract
    assert not any("missing" in r.message.lower() for r in results)
