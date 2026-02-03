"""
Diff utilities for computing changes.
"""

from typing import List


def compute_changed_lines(before: str, after: str) -> List[int]:
    """
    Compute which lines changed between two versions.

    Args:
        before: Original content
        after: Modified content

    Returns:
        List of line numbers (1-based) that changed in the new content
    """
    before_lines = before.split("\n")
    after_lines = after.split("\n")

    changed: List[int] = []
    before_idx = 0
    after_idx = 0

    while before_idx < len(before_lines) or after_idx < len(after_lines):
        if before_idx < len(before_lines) and after_idx < len(after_lines):
            if before_lines[before_idx] == after_lines[after_idx]:
                # Lines match, advance both
                before_idx += 1
                after_idx += 1
            else:
                # Lines differ, this is a change
                changed.append(after_idx + 1)
                after_idx += 1
        elif after_idx < len(after_lines):
            # New line added
            changed.append(after_idx + 1)
            after_idx += 1
        else:
            # Line removed (doesn't exist in new content)
            before_idx += 1

    return changed
