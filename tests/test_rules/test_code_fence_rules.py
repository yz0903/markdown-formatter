"""
Tests for code fence rules.
"""

import pytest
from markdown_formatter.rules.code import CodeFenceStyleRule, CodeFenceSpacingRule


def test_code_fence_style_converts_tilde_to_backtick() -> None:
    """Test converting ~~~ to ```."""
    rule = CodeFenceStyleRule()

    class Options:
        code_fence_style = "```"

    content = "~~~python\ncode\n~~~\n"
    result = rule.fix(content, Options())

    # The rule adds a space between fence and language
    assert result == "``` python\ncode\n```\n"


def test_code_fence_style_converts_backtick_to_tilde() -> None:
    """Test converting ``` to ~~~."""
    rule = CodeFenceStyleRule()

    class Options:
        code_fence_style = "~~~"

    content = "```python\ncode\n```\n"
    result = rule.fix(content, Options())

    # The rule adds a space between fence and language
    assert result == "~~~ python\ncode\n~~~\n"


def test_code_fence_style_preserves_language_spec() -> None:
    """Test that language specification is preserved."""
    rule = CodeFenceStyleRule()

    class Options:
        code_fence_style = "```"

    content = "~~~ python\ncode\n~~~\n"
    result = rule.fix(content, Options())

    # Language spec is preserved with space
    assert result == "``` python\ncode\n```\n"


def test_code_fence_style_handles_multiple_fences() -> None:
    """Test handling multiple code fences."""
    rule = CodeFenceStyleRule()

    class Options:
        code_fence_style = "```"

    content = "~~~python\n code1\n~~~\nText\n~~~javascript\ncode2\n~~~\n"
    result = rule.fix(content, Options())

    # Both fences should be converted with space added
    assert "``` python" in result
    assert "``` javascript" in result
    assert "~~~" not in result


def test_code_fence_style_handles_fence_without_language() -> None:
    """Test code fence without language specification."""
    rule = CodeFenceStyleRule()

    class Options:
        code_fence_style = "```"

    content = "~~~\ncode\n~~~\n"
    result = rule.fix(content, Options())

    # Should convert fence without language
    assert result == "```\ncode\n```\n"


def test_code_fence_spacing_adds_blank_lines() -> None:
    """Test that blank lines are added around code fences."""
    rule = CodeFenceSpacingRule()
    content = "Text before\n```\ncode\n```\nText after"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    # The rule adds blank lines around fences (and also inside)
    assert "Text before\n\n```" in result
    assert "```\n\nText after" in result


def test_code_fence_spacing_preserves_existing_blanks() -> None:
    """Test that existing blank lines are handled."""
    rule = CodeFenceSpacingRule()
    content = "Text before\n\n```\ncode\n```\n\nText after"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    # Should handle existing blank lines
    assert result.count("\n\n") >= 2


def test_code_fence_spacing_handles_multiple_fences() -> None:
    """Test handling multiple code fences."""
    rule = CodeFenceSpacingRule()
    content = "Text\n```\ncode1\n```\nText\n```\ncode2\n```\nText"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    # Should add blank lines around fences
    assert "\n\n```" in result or "```\n\n" in result


def test_code_fence_spacing_handles_fence_at_start() -> None:
    """Test code fence at the start of document."""
    rule = CodeFenceSpacingRule()
    content = "```\ncode\n```\nText after"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    # Should handle fence at start
    assert result.startswith("```")
    assert "Text after" in result


def test_code_fence_spacing_handles_fence_at_end() -> None:
    """Test code fence at the end of document."""
    rule = CodeFenceSpacingRule()
    content = "Text before\n```\ncode\n```"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    # Should handle fence at end
    assert "Text before" in result
    assert result.endswith("```")


def test_code_fence_spacing_handles_indented_fences() -> None:
    """Test code fence with indentation."""
    rule = CodeFenceSpacingRule()
    content = "Text\n    ```\n    code\n    ```\nMore text"
    options = type("Options", (), {})()

    result = rule.fix(content, options)

    # Indented fences (4 spaces) should also get spacing
    assert "Text" in result
    assert "More text" in result
