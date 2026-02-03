"""
Base class for formatting rules.
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from ..core.models import LintResult, LintSeverity, RuleCategory, RuleOptions


class BaseRule(ABC):
    """
    Abstract base class for all formatting rules.

    Each rule has an ID, name, category, and can implement:
    - fix(): Modify content to fix issues
    - lint(): Check content for issues without modifying
    """

    def __init__(
        self,
        rule_id: str,
        name: str,
        description: str,
        category: "RuleCategory",
        enabled: bool = True,
    ):
        """
        Initialize a rule.

        Args:
            rule_id: Unique identifier for the rule
            name: Human-readable name
            description: What the rule does
            category: Rule category
            enabled: Whether the rule is enabled by default
        """
        self.id = rule_id
        self.name = name
        self.description = description
        self.category = category
        self.enabled = enabled

    def fix(self, content: str, options: "RuleOptions") -> str:
        """
        Fix issues in the content.

        Args:
            content: The markdown content to fix
            options: Rule options

        Returns:
            The fixed content
        """
        return content

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List["LintResult"]:
        """
        Check for issues in the content.

        Args:
            content: The markdown content to check
            options: Rule options
            changed_lines: Lines that were changed (for focused linting)

        Returns:
            List of lint results
        """
        return []

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(id={self.id}, category={self.category})"
