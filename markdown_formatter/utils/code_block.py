"""
Code block protection utility.

Protects code blocks from being modified by other rules.
"""

import re
from typing import List, Tuple


class CodeBlockProtector:
    """
    Protects code blocks during formatting.

    Extracts code blocks and replaces them with placeholders,
    then restores them after processing.
    """

    PLACEHOLDER_PREFIX = "__CODE_BLOCK_"
    PLACEHOLDER_SUFFIX = "__"

    def __init__(self) -> None:
        """Initialize the protector."""
        self._blocks: List[str] = []
        self._pattern = re.compile(
            r"(```[\s\S]*?```|~~~[\s\S]*?~~~)", re.MULTILINE
        )

    def extract(self, content: str) -> str:
        """
        Extract code blocks and replace with placeholders.

        Args:
            content: The markdown content

        Returns:
            Content with code blocks replaced by placeholders
        """
        self._blocks = []

        def replace_block(match: re.Match) -> str:
            """Replace a code block with a placeholder."""
            self._blocks.append(match.group(0))
            index = len(self._blocks) - 1
            return f"{self.PLACEHOLDER_PREFIX}{index}{self.PLACEHOLDER_SUFFIX}"

        return self._pattern.sub(replace_block, content)

    def restore(self, content: str) -> str:
        """
        Restore code blocks from placeholders.

        Args:
            content: Content with placeholders

        Returns:
            Content with code blocks restored
        """
        for i, block in enumerate(self._blocks):
            placeholder = f"{self.PLACEHOLDER_PREFIX}{i}{self.PLACEHOLDER_SUFFIX}"
            content = content.replace(placeholder, block)
        return content

    def is_in_code_fence(
        self, line: str, fence_state: dict[str, bool | str | None]
    ) -> bool:
        """
        Check if a line is inside a code fence.

        Args:
            line: The line to check
            fence_state: Dict with 'inFence' and 'fence' keys

        Returns:
            True if inside a code fence
        """
        match = re.match(r"^(```|~~~)", line)
        if match:
            in_fence = fence_state.get("inFence", False)
            fence = fence_state.get("fence")

            if not in_fence:
                fence_state["inFence"] = True
                fence_state["fence"] = match.group(1)
            elif fence == match.group(1):
                fence_state["inFence"] = False
                fence_state["fence"] = None

        return fence_state.get("inFence", False)
