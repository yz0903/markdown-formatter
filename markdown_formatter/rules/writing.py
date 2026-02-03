"""
Writing quality lint rules.
"""

import re
from typing import TYPE_CHECKING, List, Optional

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


# Export list of rules
writing_rules = [
    HeadingDepthRule(),
    LongParagraphRule(),
]
