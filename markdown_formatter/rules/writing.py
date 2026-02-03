"""
Writing quality lint rules.
"""

import re
from typing import TYPE_CHECKING, List, Optional, Set, Tuple

from ..core.models import LintResult, LintSeverity, RuleCategory
from .base import BaseRule

if TYPE_CHECKING:
    from ..core.models import RuleOptions


class HeadingDepthRule(BaseRule):
    """Check heading depth."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="heading-depth",
            name="Heading Depth",
            description="Check heading depth",
            category=RuleCategory.WRITING,
            enabled=False,  # Lint-only rule
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check for headings that exceed max depth."""
        max_depth = options.max_heading_depth
        results: List[LintResult] = []

        lines = content.split("\n")
        in_code_block = False
        code_fence = None

        for i, line in enumerate(lines):
            # Check for code fence
            fence_match = re.match(r"^(```|~~~)", line)
            if fence_match:
                if not in_code_block:
                    in_code_block = True
                    code_fence = fence_match.group(1)
                elif code_fence == fence_match.group(1):
                    in_code_block = False
                    code_fence = None
                continue

            # Skip if inside code block
            if in_code_block:
                continue

            # Check for heading
            heading_match = re.match(r"^(#+)\s", line)
            if heading_match:
                depth = len(heading_match.group(1))
                if depth > max_depth:
                    results.append(
                        LintResult(
                            id=f"heading-depth-{i + 1}",
                            rule_id=self.id,
                            severity=LintSeverity.WARNING,
                            message=f"Heading depth {depth} exceeds maximum of {max_depth}",
                            line=i + 1,
                        )
                    )

        # Filter by changed lines if specified
        if changed_lines:
            results = [r for r in results if r.line in changed_lines]

        return results


class LongParagraphRule(BaseRule):
    """Check paragraph length."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="long-paragraph",
            name="Long Paragraph",
            description="Check paragraph length",
            category=RuleCategory.WRITING,
            enabled=False,  # Lint-only rule
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check for paragraphs that exceed max length."""
        max_chars = options.max_paragraph_chars
        results: List[LintResult] = []

        lines = content.split("\n")
        paragraph_start = 0
        paragraph_content = []

        for i, line in enumerate(lines):
            # Skip code blocks
            if re.match(r"^(```|~~~)", line):
                paragraph_content = []
                continue

            # Check for heading or empty line (paragraph boundary)
            if re.match(r"^#+\s", line) or (not line.strip() and paragraph_content):
                # Check paragraph length
                full_text = " ".join(paragraph_content)
                if len(full_text) > max_chars:
                    results.append(
                        LintResult(
                            id=f"long-paragraph-{paragraph_start + 1}",
                            rule_id=self.id,
                            severity=LintSeverity.WARNING,
                            message=f"Paragraph is {len(full_text)} characters, exceeding maximum of {max_chars}",
                            line=paragraph_start + 1,
                        )
                    )
                paragraph_content = []
                continue

            # Accumulate paragraph content
            if line.strip():
                if not paragraph_content:
                    paragraph_start = i
                paragraph_content.append(line.strip())

        # Check last paragraph
        if paragraph_content:
            full_text = " ".join(paragraph_content)
            if len(full_text) > max_chars:
                results.append(
                    LintResult(
                        id=f"long-paragraph-{paragraph_start + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message=f"Paragraph is {len(full_text)} characters, exceeding maximum of {max_chars}",
                        line=paragraph_start + 1,
                    )
                )

        # Filter by changed lines if specified
        if changed_lines:
            results = [r for r in results if r.line in changed_lines]

        return results


class EnglishSpellingRule(BaseRule):
    """Check English spelling using pyspellchecker."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="english-spelling",
            name="English Spelling",
            description="Check English spelling",
            category=RuleCategory.WRITING,
            enabled=False,  # Lint-only rule, disabled by default
        )
        self._spell_checker = None

    def _get_spell_checker(self, options: "RuleOptions"):
        """Lazy-load spell checker."""
        if self._spell_checker is None:
            try:
                from spellchecker import SpellChecker

                self._spell_checker = SpellChecker(language="en", distance=1)

                # Load custom dictionary if specified
                custom_dict = options.english_custom_dict
                if custom_dict:
                    try:
                        self._spell_checker.word_frequency.load_text_file(custom_dict)
                    except Exception:
                        # If custom dict fails, continue with default
                        pass

            except ImportError:
                # Dependency not installed, return None
                self._spell_checker = "not_installed"
        return self._spell_checker if self._spell_checker != "not_installed" else None

    def _extract_text_regions(
        self, content: str, check_code_blocks: bool
    ) -> List[Tuple[int, str]]:
        """
        Extract text regions from markdown, skipping code blocks, links, etc.

        Returns:
            List of (line_number, text) tuples
        """
        lines = content.split("\n")
        regions: List[Tuple[int, str]] = []
        in_code_block = False
        code_fence = None

        for i, line in enumerate(lines):
            # Check for code fence
            fence_match = re.match(r"^(```|~~~)(.*?)$", line)
            if fence_match:
                if not in_code_block:
                    in_code_block = True
                    code_fence = fence_match.group(1)
                elif code_fence == fence_match.group(1):
                    in_code_block = False
                    code_fence = None
                continue

            # Skip code blocks if not enabled
            if in_code_block and not check_code_blocks:
                continue

            # Remove inline code
            line = re.sub(r"`[^`]+`", "", line)

            # Remove links and images
            line = re.sub(r"!\[([^\]]*)\]\([^)]+\)", "", line)
            line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)

            # Remove HTML tags
            line = re.sub(r"<[^>]+>", "", line)

            # Keep heading text (remove # symbols)
            heading_match = re.match(r"^(#+)\s+(.+)$", line)
            if heading_match:
                line = heading_match.group(2)

            regions.append((i + 1, line))

        return regions

    def _extract_words(
        self, text: str, ignore_words: Set[str], min_length: int
    ) -> List[str]:
        """Extract English words from text, filtering ignored words and short words."""
        # Find words (alphabetic characters with optional apostrophes/hyphens)
        words = re.findall(r"\b[a-zA-Z][a-zA-Z'-]*[a-zA-Z]\b|\b[a-zA-Z]\b", text)

        # Filter
        filtered = []
        for word in words:
            word_lower = word.lower()
            if (
                len(word) >= min_length
                and word_lower not in ignore_words
                and not word.isdigit()
                and word_lower not in {"a", "an", "the"}  # Common words to skip
            ):
                filtered.append(word_lower)

        return filtered

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check for English spelling errors."""
        results: List[LintResult] = []

        # Check if spell checking is enabled
        if not getattr(options, "enable_english_spell", False):
            return results

        # Get spell checker (may be None if not installed)
        checker = self._get_spell_checker(options)
        if checker is None:
            return results

        # Get ignore words
        ignore_words = set(getattr(options, "english_spell_ignore", []))
        ignore_words.update(
            {
                "markdown",
                "github",
                "git",
                "http",
                "https",
                "url",
                "api",
                "json",
                "xml",
                "html",
                "css",
                "js",
                "ts",
                "pytest",
                "async",
                "sync",
                "regex",
                "regexp",
                "cli",
                "ui",
                "stdin",
                "stdout",
                "stderr",
            }
        )

        min_length = getattr(options, "spell_min_word_length", 3)
        check_code_blocks = getattr(options, "spell_check_code_blocks", False)

        # Extract text regions
        regions = self._extract_text_regions(content, check_code_blocks)

        # Check each region
        for line_num, text in regions:
            words = self._extract_words(text, ignore_words, min_length)

            if not words:
                continue

            # Find misspelled words
            misspelled = checker.unknown(words)

            for word in sorted(set(misspelled)):
                results.append(
                    LintResult(
                        id=f"english-spelling-{line_num}-{word}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message=f"Possible spelling error: '{word}'",
                        line=line_num,
                    )
                )

        # Filter by changed lines if specified
        if changed_lines:
            results = [r for r in results if r.line in changed_lines]

        return results


class ChineseSpellingRule(BaseRule):
    """Check Chinese spelling using word-checker."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="chinese-spelling",
            name="Chinese Spelling",
            description="Check Chinese spelling (错别字检测)",
            category=RuleCategory.WRITING,
            enabled=False,  # Lint-only rule, disabled by default
        )
        self._checker = None

    def _get_checker(self, options: "RuleOptions"):
        """Lazy-load Chinese word checker."""
        if self._checker is None:
            try:
                from word_checker import WordChecker

                self._checker = WordChecker()
            except ImportError:
                # Dependency not installed
                self._checker = "not_installed"
        return self._checker if self._checker != "not_installed" else None

    def _extract_text_regions(
        self, content: str, check_code_blocks: bool
    ) -> List[Tuple[int, str]]:
        """
        Extract text regions from markdown, skipping code blocks, links, etc.

        Returns:
            List of (line_number, text) tuples
        """
        lines = content.split("\n")
        regions: List[Tuple[int, str]] = []
        in_code_block = False
        code_fence = None

        for i, line in enumerate(lines):
            # Check for code fence
            fence_match = re.match(r"^(```|~~~)(.*?)$", line)
            if fence_match:
                if not in_code_block:
                    in_code_block = True
                    code_fence = fence_match.group(1)
                elif code_fence == fence_match.group(1):
                    in_code_block = False
                    code_fence = None
                continue

            # Skip code blocks if not enabled
            if in_code_block and not check_code_blocks:
                continue

            # Remove inline code
            line = re.sub(r"`[^`]+`", "", line)

            # Remove links and images
            line = re.sub(r"!\[([^\]]*)\]\([^)]+\)", "", line)
            line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)

            # Remove HTML tags
            line = re.sub(r"<[^>]+>", "", line)

            # Keep heading text (remove # symbols)
            heading_match = re.match(r"^(#+)\s+(.+)$", line)
            if heading_match:
                line = heading_match.group(2)

            regions.append((i + 1, line))

        return regions

    def _has_chinese(self, text: str) -> bool:
        """Check if text contains Chinese characters."""
        return bool(re.search(r"[\u4e00-\u9fff]", text))

    def _separate_chinese_english(self, text: str) -> Tuple[str, str]:
        """
        Separate Chinese and English text.

        Returns:
            Tuple of (chinese_text, english_text)
        """
        # Chinese characters (including punctuation)
        chinese_pattern = r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]+"
        chinese_matches = re.findall(chinese_pattern, text)
        chinese_text = "".join(chinese_matches)

        # English words (for skipping)
        english_pattern = r"[a-zA-Z]+"
        english_matches = re.findall(english_pattern, text)
        english_text = " ".join(english_matches)

        return chinese_text, english_text

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check for Chinese spelling errors."""
        results: List[LintResult] = []

        # Check if spell checking is enabled
        if not getattr(options, "enable_chinese_spell", False):
            return results

        # Get checker (may be None if not installed)
        checker = self._get_checker(options)
        if checker is None:
            return results

        # Get ignore words
        ignore_words = set(getattr(options, "chinese_spell_ignore", []))

        check_code_blocks = getattr(options, "spell_check_code_blocks", False)

        # Extract text regions
        regions = self._extract_text_regions(content, check_code_blocks)

        # Check each region
        for line_num, text in regions:
            if not self._has_chinese(text):
                continue

            # Separate Chinese and English text
            chinese_text, _ = self._separate_chinese_english(text)

            if not chinese_text.strip():
                continue

            # Check each Chinese sentence/segment
            # Split by common delimiters
            segments = re.split(r"[，。；：！？、\n]", chinese_text)

            for segment in segments:
                segment = segment.strip()
                if len(segment) < 2 or segment in ignore_words:
                    continue

                # Use isCorrect to check
                try:
                    is_correct = checker.isCorrect(segment)
                    if not is_correct:
                        results.append(
                            LintResult(
                                id=f"chinese-spelling-{line_num}-{segment[:5]}",
                                rule_id=self.id,
                                severity=LintSeverity.WARNING,
                                message=f"Possible错别字: '{segment}'",
                                line=line_num,
                            )
                        )
                except Exception:
                    # Gracefully handle any errors from word-checker
                    pass

        # Filter by changed lines if specified
        if changed_lines:
            results = [r for r in results if r.line in changed_lines]

        return results


# Export list of rules
writing_rules = [
    HeadingDepthRule(),
    LongParagraphRule(),
    EnglishSpellingRule(),
    ChineseSpellingRule(),
]
