"""
Blockquote formatting rules.
"""

import re
from typing import TYPE_CHECKING

from ..core.models import RuleCategory
from .base import BaseRule

if TYPE_CHECKING:
    from ..core.models import RuleOptions


class BlockquoteSpaceRule(BaseRule):
    """Ensure space after > in blockquotes."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="blockquote-space",
            name="Blockquote Space",
            description="Ensure space after > in blockquotes",
            category=RuleCategory.BLOCKQUOTE,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Add space after > if missing."""
        lines = content.split("\n")
        result = []

        for line in lines:
            # Check if this is a blockquote line
            match = re.match(r"^(\s*>,)([^\s])", line)
            if match:
                # Add space after >
                result.append(f"{match.group(1)} {match.group(2)}")
            else:
                result.append(line)

        return "\n".join(result)


# Export list of rules
blockquote_rules = [
    BlockquoteSpaceRule(),
]
