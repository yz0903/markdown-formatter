"""
Tests for academic caption and reference rules.
"""

import pytest
from markdown_formatter.rules.academic import (
    FigureCaptionFormatRule,
    TableCaptionFormatRule,
    FigureReferenceRule,
    ReferenceListFormatRule,
    KeywordsFormatRule,
)


def test_figure_caption_format_detects_correct_format() -> None:
    """Test figure caption format detection."""
    rule = FigureCaptionFormatRule()

    class Options:
        figure_format = "Figure 1."

    content = "Figure 1. This is a caption\n"
    options = Options()

    result = rule.lint(content, options)

    # Should not have warnings for correct format
    assert len(result) == 0


def test_figure_caption_format_detects_incorrect_label() -> None:
    """Test figure caption format detection for incorrect label."""
    rule = FigureCaptionFormatRule()

    class Options:
        figure_format = "Figure 1."

    content = "Fig 1. This is wrong\n"
    options = Options()

    result = rule.lint(content, options)

    # Should have warning for incorrect format
    assert len(result) > 0
    assert any("label" in r.message.lower() for r in result)


def test_figure_caption_format_detects_wrong_punctuation() -> None:
    """Test figure caption format detection for wrong punctuation."""
    rule = FigureCaptionFormatRule()

    class Options:
        figure_format = "Figure 1:"

    content = "Figure 1. Wrong punctuation\n"
    options = Options()

    result = rule.lint(content, options)

    # Should have warning for wrong punctuation
    assert len(result) > 0
    assert any("punctuation" in r.message.lower() for r in result)


def test_figure_caption_format_detects_sequence_error() -> None:
    """Test figure caption format detection for sequence errors."""
    rule = FigureCaptionFormatRule()

    class Options:
        figure_format = "Figure 1."

    content = "Figure 1. First\nFigure 3. Third\n"
    options = Options()

    result = rule.lint(content, options)

    # Should detect sequence error
    assert len(result) > 0
    assert any("sequence" in r.message.lower() or "continue" in r.message.lower() for r in result)


def test_table_caption_format_detects_correct_format() -> None:
    """Test table caption format detection."""
    rule = TableCaptionFormatRule()

    class Options:
        table_format = "Table 1:"

    content = "Table 1: This is a caption\n"
    options = Options()

    result = rule.lint(content, options)

    assert len(result) == 0


def test_table_caption_format_detects_incorrect_label() -> None:
    """Test table caption format detection for incorrect label."""
    rule = TableCaptionFormatRule()

    class Options:
        table_format = "Table 1:"

    content = "Tab 1: Wrong label\n"
    options = Options()

    result = rule.lint(content, options)

    assert len(result) > 0
    assert any("label" in r.message.lower() for r in result)


def test_table_caption_format_detects_wrong_punctuation() -> None:
    """Test table caption format detection for wrong punctuation."""
    rule = TableCaptionFormatRule()

    class Options:
        table_format = "Table 1."

    content = "Table 1: Wrong punctuation\n"
    options = Options()

    result = rule.lint(content, options)

    assert len(result) > 0
    assert any("punctuation" in r.message.lower() for r in result)


def test_table_caption_format_detects_sequence_error() -> None:
    """Test table caption format detection for sequence errors."""
    rule = TableCaptionFormatRule()

    class Options:
        table_format = "Table 1:"

    content = "Table 1: First\nTable 3: Third\n"
    options = Options()

    result = rule.lint(content, options)

    assert len(result) > 0
    assert any("sequence" in r.message.lower() or "continue" in r.message.lower() for r in result)


def test_figure_reference_detects_valid_references() -> None:
    """Test figure reference validation."""
    rule = FigureReferenceRule()

    class Options:
        figure_format = "Figure 1"

    content = "Figure 1. Caption\n\nAs shown in Figure 1\n"
    options = Options()

    result = rule.lint(content, options)

    assert len(result) == 0


def test_figure_reference_detects_early_reference() -> None:
    """Test figure reference validation for early reference."""
    rule = FigureReferenceRule()

    class Options:
        figure_format = "Figure 1"

    content = "As shown in Figure 1\n\nFigure 1. Caption\n"
    options = Options()

    result = rule.lint(content, options)

    # Should detect reference before definition
    assert len(result) > 0
    assert any("before" in r.message.lower() or "defined" in r.message.lower() for r in result)


def test_figure_reference_detects_missing_definition() -> None:
    """Test figure reference validation for missing definition."""
    rule = FigureReferenceRule()

    class Options:
        figure_format = "Figure 1"

    content = "As shown in Figure 5\n"
    options = Options()

    result = rule.lint(content, options)

    # Should detect missing definition
    assert len(result) > 0
    assert any("missing" in r.message.lower() or "referenced" in r.message.lower() for r in result)


def test_reference_list_format_ieee_correct() -> None:
    """Test reference list format for IEEE style."""
    rule = ReferenceListFormatRule()

    class Options:
        citation_style = "ieee"

    content = "# References\n\n[1] Author. Title.\n\n[2] Another. Title.\n"
    options = Options()

    result = rule.lint(content, options)

    assert len(result) == 0


def test_reference_list_format_ieee_wrong_style() -> None:
    """Test reference list format for wrong IEEE style."""
    rule = ReferenceListFormatRule()

    class Options:
        citation_style = "ieee"

    content = "# References\n\nAuthor. Title.\n\nAnother Author. Title.\n"
    options = Options()

    result = rule.lint(content, options)

    # Should detect missing bracket numbers
    assert len(result) > 0
    assert any("bracketed" in r.message.lower() for r in result)


def test_reference_list_format_ieee_wrong_sequence() -> None:
    """Test reference list format for wrong IEEE sequence."""
    rule = ReferenceListFormatRule()

    class Options:
        citation_style = "ieee"

    content = "# References\n\n[1] Author. Title.\n\n[3] Another. Title.\n"
    options = Options()

    result = rule.lint(content, options)

    # Should detect sequence error
    assert len(result) > 0
    assert any("should continue" in r.message.lower() or "numbering" in r.message.lower() for r in result)


def test_reference_list_format_apa_correct() -> None:
    """Test reference list format for APA style."""
    rule = ReferenceListFormatRule()

    class Options:
        citation_style = "apa"

    content = "# References\n\nSmith, J. (2024). Title.\n\nDoe, J. (2023). Another.\n"
    options = Options()

    result = rule.lint(content, options)

    assert len(result) == 0


def test_reference_list_format_apa_wrong_bracket() -> None:
    """Test reference list format for APA with brackets."""
    rule = ReferenceListFormatRule()

    class Options:
        citation_style = "apa"

    content = "# References\n\n[1] Author. Title.\n"
    options = Options()

    result = rule.lint(content, options)

    # Should detect bracketed entries
    assert len(result) > 0
    assert any("bracket" in r.message.lower() for r in result)


def test_keywords_format_detects_missing() -> None:
    """Test keywords format detection for missing section."""
    rule = KeywordsFormatRule()
    content = "# Introduction\n\nContent.\n"
    options = type("Options", (), {})()

    results = rule.lint(content, options)

    # Should detect missing keywords
    assert len(results) > 0
    assert any("missing" in r.message.lower() for r in results)


def test_keywords_format_detects_empty() -> None:
    """Test keywords format detection for empty section."""
    rule = KeywordsFormatRule()
    content = "# Keywords\n\n\n# Introduction\n"
    options = type("Options", (), {})()

    results = rule.lint(content, options)

    # Should detect empty keywords
    assert len(results) > 0
    assert any("empty" in r.message.lower() or "no content" in r.message.lower() for r in results)


def test_keywords_format_passes_with_valid() -> None:
    """Test keywords format passes with valid keywords."""
    rule = KeywordsFormatRule()
    content = "# Keywords\n\nmachine learning, artificial intelligence, data science\n"
    options = type("Options", (), {})()

    results = rule.lint(content, options)

    # Should not detect issues
    assert len(results) == 0


def test_keywords_format_detects_too_many() -> None:
    """Test keywords format detection for too many keywords."""
    rule = KeywordsFormatRule()
    content = "# Keywords\n\none, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve, thirteen\n"
    options = type("Options", (), {})()

    results = rule.lint(content, options)

    # Should detect too many keywords
    assert len(results) > 0
    assert any("too many" in r.message.lower() or "concise" in r.message.lower() for r in results)
