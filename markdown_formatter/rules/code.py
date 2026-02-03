"""
Code block formatting rules.
"""

import re
from typing import TYPE_CHECKING

from ..core.models import RuleCategory
from .base import BaseRule

if TYPE_CHECKING:
    from ..core.models import RuleOptions


class CodeFenceStyleRule(BaseRule):
    """Unify code fence style."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="code-fence-style",
            name="Code Fence Style",
            description="Unify code fence style",
            category=RuleCategory.CODE,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Convert all code fences to the configured style."""
        target_fence = options.code_fence_style
        other_fence = "~~~" if target_fence == "```" else "```"

        # Replace all instances of the other fence with target
        # Need to handle opening and closing separately
        lines = content.split("\n")
        result = []
        in_fence = False
        fence_char = None

        for line in lines:
            # Check if this is a fence line
            if re.match(r"^`{3,}", line):
                if not in_fence:
                    # Opening fence
                    in_fence = True
                    fence_char = "```"
                    # Get the language spec if any
                    lang = line[3:].strip()
                    if lang:
                        result.append(f"{target_fence} {lang}")
                    else:
                        result.append(target_fence)
                else:
                    # Closing fence
                    in_fence = False
                    result.append(target_fence)
            elif re.match(r"^~{3,}", line):
                if not in_fence:
                    # Opening fence
                    in_fence = True
                    fence_char = "~~~"
                    # Get the language spec if any
                    lang = line[3:].strip()
                    if lang:
                        result.append(f"{target_fence} {lang}")
                    else:
                        result.append(target_fence)
                else:
                    # Closing fence
                    in_fence = False
                    result.append(target_fence)
            else:
                result.append(line)

        return "\n".join(result)


class CodeFenceSpacingRule(BaseRule):
    """Add blank lines around code fences."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="code-fence-spacing",
            name="Code Fence Spacing",
            description="Add blank lines around code fences",
            category=RuleCategory.CODE,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Ensure blank lines before and after code fences."""
        lines = content.split("\n")
        result = []

        for i, line in enumerate(lines):
            # Check if this is a code fence line
            if re.match(r"^`{3,}|^~{3,}", line):
                # Add blank line before if not already present
                if i > 0 and result and result[-1].strip() != "":
                    result.append("")

                result.append(line)

                # Add blank line after if not already present
                if i < len(lines) - 1 and lines[i + 1].strip() != "":
                    result.append("")
            else:
                result.append(line)

        return "\n".join(result)


# Export list of rules
code_rules = [
    CodeFenceStyleRule(),
    CodeFenceSpacingRule(),
]
