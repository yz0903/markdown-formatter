"""
Whitespace formatting rules.
"""

import re
from typing import TYPE_CHECKING

from ..core.models import RuleCategory
from .base import BaseRule

if TYPE_CHECKING:
    from ..core.models import LintResult, RuleOptions
    from ..utils.code_block import CodeBlockProtector


class TrailingSpacesRule(BaseRule):
    """Remove trailing spaces from lines."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="trailing-spaces",
            name="Trailing Spaces",
            description="Remove trailing spaces from lines",
            category=RuleCategory.WHITESPACE,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Remove trailing spaces while preserving code blocks."""
        from ..utils.code_block import CodeBlockProtector

        protector = CodeBlockProtector()
        processed = protector.extract(content)

        # Remove trailing spaces
        processed = re.sub(r"[ \t]+$", "", processed, flags=re.MULTILINE)

        return protector.restore(processed)


class EofNewlineRule(BaseRule):
    """Ensure file ends with a single newline."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="eof-newline",
            name="EOF Newline",
            description="Ensure file ends with a single newline",
            category=RuleCategory.WHITESPACE,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Ensure file ends with exactly one newline."""
        if not content:
            return "\n"
        return content.rstrip() + "\n"


class ConsecutiveBlanksRule(BaseRule):
    """Limit consecutive blank lines."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="consecutive-blanks",
            name="Consecutive Blank Lines",
            description="Limit consecutive blank lines",
            category=RuleCategory.WHITESPACE,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Limit consecutive blank lines while preserving code blocks."""
        from ..utils.code_block import CodeBlockProtector

        max_blanks = options.max_consecutive_blank_lines

        protector = CodeBlockProtector()
        processed = protector.extract(content)

        # Replace consecutive blank lines (2+ newlines with only whitespace)
        # with the allowed maximum
        # Pattern: \n followed by (max_blanks+1) or more blank lines
        pattern = r"\n([ \t]*\n){" + str(max_blanks + 1) + ",}"
        replacement = "\n" + "\n" * max_blanks
        processed = re.sub(pattern, replacement, processed)

        return protector.restore(processed)


# Export list of rules
whitespace_rules = [
    TrailingSpacesRule(),
    EofNewlineRule(),
    ConsecutiveBlanksRule(),
]
