"""
List formatting rules.
"""

import re
from typing import TYPE_CHECKING

from ..core.models import RuleCategory
from .base import BaseRule

if TYPE_CHECKING:
    from ..core.models import RuleOptions


class ListMarkerStyleRule(BaseRule):
    """Unify unordered list markers to a specific style."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="list-marker-style",
            name="List Marker Style",
            description="Unify unordered list markers to -",
            category=RuleCategory.LIST,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Convert all unordered list markers to the configured style."""
        target_marker = options.list_marker

        # Pattern matches list markers at start of line (with optional indentation)
        # But not inside code blocks - we'll need to handle that
        lines = content.split("\n")
        result = []
        in_code_block = False
        code_fence = None

        for line in lines:
            # Check for code fence
            fence_match = re.match(r"^(```|~~~)", line)
            if fence_match:
                if not in_code_block:
                    in_code_block = True
                    code_fence = fence_match.group(1)
                elif code_fence == fence_match.group(1):
                    in_code_block = False
                    code_fence = None
                result.append(line)
                continue

            # Skip if inside code block
            if in_code_block:
                result.append(line)
                continue

            # Check for list marker
            # Match: optional indentation, then *, +, or -, then space
            match = re.match(r"^(\s*)([*+])(\s)", line)
            if match:
                indent = match.group(1)
                content_space = match.group(3)
                result.append(f"{indent}{target_marker}{content_space}{line[match.end():]}")
            else:
                result.append(line)

        return "\n".join(result)


class ListIndentRule(BaseRule):
    """Standardize list indentation."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="list-indent",
            name="List Indent",
            description="Standardize list indentation",
            category=RuleCategory.LIST,
            enabled=False,  # Disabled by default as it's more aggressive
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Standardize list indentation to the configured size."""
        indent_size = options.list_indent_size

        lines = content.split("\n")
        result = []
        in_code_block = False
        code_fence = None
        list_stack = []  # Track list nesting levels

        for line in lines:
            # Check for code fence
            fence_match = re.match(r"^(```|~~~)", line)
            if fence_match:
                if not in_code_block:
                    in_code_block = True
                    code_fence = fence_match.group(1)
                elif code_fence == fence_match.group(1):
                    in_code_block = False
                    code_fence = None
                    result.append(line)
                list_stack = []
                continue

            # Skip if inside code block
            if in_code_block:
                result.append(line)
                continue

            # Check if this is a list item
            list_match = re.match(r"^(\s*)([-*+])\s", line)
            if list_match:
                current_indent = len(list_match.group(1))
                marker = list_match.group(2)

                # Determine the nesting level
                while list_stack and list_stack[-1] > current_indent:
                    list_stack.pop()

                if not list_stack or list_stack[-1] < current_indent:
                    list_stack.append(current_indent)

                level = len(list_stack) - 1
                new_indent = " " * (level * indent_size)

                # Get the rest of the line after the marker
                rest = line[list_match.end():]
                result.append(f"{new_indent}{marker} {rest}")
            else:
                # Not a list item - check if it's a continuation line
                if line.strip() and not re.match(r"^#+\s", line):
                    # Keep relative indentation for continuation
                    result.append(line)
                else:
                    result.append(line)
                    # Reset stack on non-list, non-continuation line
                    if line.strip() == "" or re.match(r"^#+\s", line):
                        list_stack = []

        return "\n".join(result)


# Export list of rules
list_rules = [
    ListMarkerStyleRule(),
    ListIndentRule(),
]
