"""
Tests for the core formatting engine.
"""

import pytest
from markdown_formatter import FormatEngine, RuleOptions
from markdown_formatter.presets.definitions import get_preset, register_all_rules


def test_engine_initialization(engine: FormatEngine) -> None:
    """Test engine initializes correctly."""
    assert len(engine.get_rules()) > 0


def test_standard_preset(engine: FormatEngine) -> None:
    """Test standard preset configuration."""
    preset = get_preset("standard")
    result = engine.format("# Test\n\nContent.", **preset)

    assert isinstance(result, object)
    assert hasattr(result, "formatted")


def test_format_no_changes(engine: FormatEngine) -> None:
    """Test formatting already-formatted content."""
    content = "# Test\n\nContent.\n"
    result = engine.format(content, enabled_rules=[])

    assert not result.has_changes
    assert result.formatted == content


def test_trailing_spaces(engine: FormatEngine) -> None:
    """Test trailing spaces are removed."""
    content = "# Test  \n\nContent.  \n"
    result = engine.format(content, enabled_rules=["trailing-spaces"])

    assert result.has_changes
    assert result.formatted == "# Test\n\nContent.\n"


def test_eof_newline(engine: FormatEngine) -> None:
    """Test EOF newline is added."""
    content = "# Test"
    result = engine.format(content, enabled_rules=["eof-newline"])

    assert result.has_changes
    assert result.formatted == "# Test\n"


def test_heading_space(engine: FormatEngine) -> None:
    """Test space after heading # is added."""
    content = "#Test\n\n##Heading 2\n"
    result = engine.format(content, enabled_rules=["heading-space"])

    assert result.has_changes
    assert result.formatted == "# Test\n\n## Heading 2\n"


def test_list_marker_style(engine: FormatEngine) -> None:
    """Test list markers are unified."""
    content = "- Item 1\n* Item 2\n+ Item 3\n"
    result = engine.format(content, enabled_rules=["list-marker-style"])

    assert result.has_changes
    assert result.formatted == "- Item 1\n- Item 2\n- Item 3\n"


def test_consecutive_blanks(engine: FormatEngine) -> None:
    """Test consecutive blank lines are reduced."""
    content = "Para 1\n\n\n\nPara 2\n"
    result = engine.format(
        content, enabled_rules=["consecutive-blanks"], max_consecutive_blank_lines=1
    )

    assert result.has_changes
    assert result.formatted == "Para 1\n\nPara 2\n"


def test_ieee_preset(engine: FormatEngine) -> None:
    """Test IEEE preset loads correctly."""
    preset = get_preset("ieee")
    assert "citation_style" in preset
    assert preset["citation_style"] == "ieee"


def test_invalid_preset() -> None:
    """Test invalid preset raises error."""
    with pytest.raises(KeyError):
        get_preset("invalid")


def test_list_rules(engine: FormatEngine) -> None:
    """Test listing all rules."""
    rules = engine.get_rules()
    assert len(rules) > 0

    # Check for expected rule IDs
    rule_ids = {rule.id for rule in rules}
    assert "trailing-spaces" in rule_ids
    assert "eof-newline" in rule_ids
    assert "heading-space" in rule_ids
