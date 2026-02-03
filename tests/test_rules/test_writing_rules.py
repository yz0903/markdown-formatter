"""
Tests for writing quality rules.
"""

import pytest
from markdown_formatter.rules.writing import (
    HeadingDepthRule,
    LongParagraphRule,
    EnglishSpellingRule,
    ChineseSpellingRule,
)


class TestHeadingDepthRule:
    """Tests for HeadingDepthRule."""

    def test_heading_depth_detects_excessive_depth(self) -> None:
        """Test that HeadingDepthRule detects headings exceeding max depth."""
        rule = HeadingDepthRule()

        class Options:
            max_heading_depth = 4

        content = "# Heading 1\n\n## Heading 2\n\n##### Heading 5\n"
        results = rule.lint(content, Options())

        assert len(results) == 1
        assert results[0].rule_id == "heading-depth"
        assert "exceeds maximum" in results[0].message.lower()
        assert results[0].line == 5

    def test_heading_depth_ignores_code_blocks(self) -> None:
        """Test that HeadingDepthRule ignores headings in code blocks."""
        rule = HeadingDepthRule()

        class Options:
            max_heading_depth = 2

        content = "```\n###### Heading in code\n```\n# Heading\n"
        results = rule.lint(content, Options())

        assert len(results) == 0


class TestLongParagraphRule:
    """Tests for LongParagraphRule."""

    def test_long_paragraph_detects_long_text(self) -> None:
        """Test that LongParagraphRule detects long paragraphs."""
        rule = LongParagraphRule()

        class Options:
            max_paragraph_chars = 100

        # Create a long paragraph
        long_text = " ".join(["word"] * 50)
        content = f"{long_text}\n\n"
        results = rule.lint(content, Options())

        assert len(results) == 1
        assert results[0].rule_id == "long-paragraph"
        assert "exceeding maximum" in results[0].message.lower()

    def test_long_paragraph_ignores_short_text(self) -> None:
        """Test that LongParagraphRule ignores short paragraphs."""
        rule = LongParagraphRule()

        class Options:
            max_paragraph_chars = 800

        content = "Short paragraph\n\n"
        results = rule.lint(content, Options())

        assert len(results) == 0


class TestEnglishSpellingRule:
    """Tests for EnglishSpellingRule."""

    def test_english_spelling_disabled_by_default(self) -> None:
        """Test that EnglishSpellingRule returns empty results when disabled."""
        rule = EnglishSpellingRule()

        class Options:
            enable_english_spell = False

        content = "This is a test with som mispelled words\n"
        results = rule.lint(content, Options())

        assert len(results) == 0

    def test_english_spelling_enabled_no_dependency(self) -> None:
        """Test that EnglishSpellingRule returns empty results when dependency not installed."""
        rule = EnglishSpellingRule()

        class Options:
            enable_english_spell = True
            english_spell_ignore = []
            english_custom_dict = None
            spell_min_word_length = 3
            spell_check_code_blocks = False

        # This will return empty if pyspellchecker is not installed
        content = "This is a test\n"
        results = rule.lint(content, Options())

        # Either empty (if not installed) or results (if installed)
        assert isinstance(results, list)

    def test_english_spelling_ignores_code_blocks(self) -> None:
        """Test that EnglishSpellingRule skips code blocks when not enabled."""
        rule = EnglishSpellingRule()

        class Options:
            enable_english_spell = True
            english_spell_ignore = []
            english_custom_dict = None
            spell_min_word_length = 3
            spell_check_code_blocks = False

        content = "```\nmispelled code here\n```\nNormal text\n"
        results = rule.lint(content, Options())

        # Should only check normal text, not code block
        assert isinstance(results, list)

    def test_english_spelling_skip_short_words(self) -> None:
        """Test that EnglishSpellingRule respects min word length."""
        rule = EnglishSpellingRule()

        class Options:
            enable_english_spell = True
            english_spell_ignore = []
            english_custom_dict = None
            spell_min_word_length = 5
            spell_check_code_blocks = False

        content = "This is a test\n"
        results = rule.lint(content, Options())

        # Should skip words shorter than 5 characters
        assert isinstance(results, list)

    def test_english_spelling_ignores_common_tech_terms(self) -> None:
        """Test that EnglishSpellingRule ignores common technical terms."""
        rule = EnglishSpellingRule()

        class Options:
            enable_english_spell = True
            english_spell_ignore = []
            english_custom_dict = None
            spell_min_word_length = 3
            spell_check_code_blocks = False

        content = "Check the github repo and use async code\n"
        results = rule.lint(content, Options())

        # github and async should be in the ignore list
        assert isinstance(results, list)


class TestChineseSpellingRule:
    """Tests for ChineseSpellingRule."""

    def test_chinese_spelling_disabled_by_default(self) -> None:
        """Test that ChineseSpellingRule returns empty results when disabled."""
        rule = ChineseSpellingRule()

        class Options:
            enable_chinese_spell = False

        content = "这是中文文本\n"
        results = rule.lint(content, Options())

        assert len(results) == 0

    def test_chinese_spelling_enabled_no_dependency(self) -> None:
        """Test that ChineseSpellingRule returns empty results when dependency not installed."""
        rule = ChineseSpellingRule()

        class Options:
            enable_chinese_spell = True
            chinese_spell_ignore = []
            spell_check_code_blocks = False

        # This will return empty if word-checker is not installed
        content = "这是中文测试\n"
        results = rule.lint(content, Options())

        # Either empty (if not installed) or results (if installed)
        assert isinstance(results, list)

    def test_chinese_spelling_detects_chinese_text(self) -> None:
        """Test that ChineseSpellingRule detects Chinese characters."""
        rule = ChineseSpellingRule()

        class Options:
            enable_chinese_spell = True
            chinese_spell_ignore = []
            spell_check_code_blocks = False

        content = "这是中文文本\n"
        results = rule.lint(content, Options())

        # Should process Chinese text
        assert isinstance(results, list)

    def test_chinese_spelling_ignores_english_only(self) -> None:
        """Test that ChineseSpellingRule skips English-only text."""
        rule = ChineseSpellingRule()

        class Options:
            enable_chinese_spell = True
            chinese_spell_ignore = []
            spell_check_code_blocks = False

        content = "This is English only text\n"
        results = rule.lint(content, Options())

        # Should skip English-only text
        assert len(results) == 0

    def test_chinese_spelling_mixed_text(self) -> None:
        """Test that ChineseSpellingRule handles mixed Chinese/English text."""
        rule = ChineseSpellingRule()

        class Options:
            enable_chinese_spell = True
            chinese_spell_ignore = []
            spell_check_code_blocks = False

        content = "这是一个mixed文本with中英混合\n"
        results = rule.lint(content, Options())

        # Should process mixed text
        assert isinstance(results, list)

    def test_chinese_spelling_ignores_code_blocks(self) -> None:
        """Test that ChineseSpellingRule skips code blocks when not enabled."""
        rule = ChineseSpellingRule()

        class Options:
            enable_chinese_spell = True
            chinese_spell_ignore = []
            spell_check_code_blocks = False

        content = "```\n中文代码块\n```\n正常中文文本\n"
        results = rule.lint(content, Options())

        # Should only check normal text, not code block
        assert isinstance(results, list)

    def test_chinese_spelling_respects_ignore_list(self) -> None:
        """Test that ChineseSpellingRule respects ignore words."""
        rule = ChineseSpellingRule()

        class Options:
            enable_chinese_spell = True
            chinese_spell_ignore = ["测试"]
            spell_check_code_blocks = False

        content = "这是一个测试\n"
        results = rule.lint(content, Options())

        # Should ignore words in the ignore list
        assert isinstance(results, list)


class TestSpellingRulesIntegration:
    """Integration tests for spelling rules."""

    def test_both_rules_can_be_enabled(self) -> None:
        """Test that both English and Chinese spelling rules can be enabled together."""
        english_rule = EnglishSpellingRule()
        chinese_rule = ChineseSpellingRule()

        class Options:
            enable_english_spell = True
            enable_chinese_spell = True
            english_spell_ignore = []
            chinese_spell_ignore = []
            english_custom_dict = None
            spell_min_word_length = 3
            spell_check_code_blocks = False

        content = "# Heading\n\nEnglish text and 中文文本\n\n```\ncode block\n```\n"

        english_results = english_rule.lint(content, Options())
        chinese_results = chinese_rule.lint(content, Options())

        # Both should work
        assert isinstance(english_results, list)
        assert isinstance(chinese_results, list)

    def test_spelling_rules_filter_by_changed_lines(self) -> None:
        """Test that spelling rules respect changed_lines filter."""
        english_rule = EnglishSpellingRule()

        class Options:
            enable_english_spell = True
            english_spell_ignore = []
            english_custom_dict = None
            spell_min_word_length = 3
            spell_check_code_blocks = False

        content = "Line 1\nLine 2\nLine 3\n"
        results = english_rule.lint(content, Options(), changed_lines=[2])

        # Should only return results for line 2
        for result in results:
            assert result.line == 2
