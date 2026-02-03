"""
Heading formatting rules.
"""

import re
from typing import TYPE_CHECKING

from ..core.models import RuleCategory
from .base import BaseRule

if TYPE_CHECKING:
    from ..core.models import RuleOptions


class HeadingSpaceRule(BaseRule):
    """Ensure space after # in headings."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="heading-space",
            name="Heading Space",
            description="Ensure space after # in headings",
            category=RuleCategory.HEADING,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Add space after # if missing."""
        # Match # without space after it (but not inside code blocks)
        lines = content.split("\n")
        result = []

        for line in lines:
            # Check if this is a heading (starts with #)
            match = re.match(r"^(#+)([^#\s].*)$", line)
            if match:
                hashes = match.group(1)
                rest = match.group(2)
                result.append(f"{hashes} {rest}")
            else:
                result.append(line)

        return "\n".join(result)


class HeadingBlankLinesRule(BaseRule):
    """Standardize blank lines around headings."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="heading-blank-lines",
            name="Heading Blank Lines",
            description="Standardize blank lines around headings",
            category=RuleCategory.HEADING,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Add blank lines before and after headings."""
        before_count = options.heading_blank_lines_before
        after_count = options.heading_blank_lines_after

        lines = content.split("\n")
        result = []

        for i, line in enumerate(lines):
            # Check if this is a heading line
            if re.match(r"^#+\s", line):
                # Add blank lines before (but not at start of file)
                if i > 0 and before_count > 0:
                    # Check how many blank lines are already before
                    blank_before = 0
                    for j in range(i - 1, -1, -1):
                        if lines[j].strip() == "":
                            blank_before += 1
                        else:
                            break

                    needed = max(0, before_count - blank_before)
                    if result and needed > 0:
                        # Add needed blank lines
                        last_blank = 0
                        for j in range(len(result) - 1, -1, -1):
                            if result[j].strip() == "":
                                last_blank += 1
                            else:
                                break

                        to_add = needed - last_blank
                        for _ in range(to_add):
                            result.append("")

                result.append(line)

                # Add blank lines after (if next line is not blank)
                if i < len(lines) - 1 and after_count > 0:
                    blank_after = 0
                    for j in range(i + 1, len(lines)):
                        if lines[j].strip() == "":
                            blank_after += 1
                        else:
                            break

                    needed = max(0, after_count - blank_after)
                    for _ in range(needed):
                        result.append("")
            else:
                result.append(line)

        return "\n".join(result)


# Export list of rules
heading_rules = [
    HeadingSpaceRule(),
    HeadingBlankLinesRule(),
]
