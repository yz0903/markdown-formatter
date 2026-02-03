"""
Rule registry for managing formatting rules.
"""

from typing import TYPE_CHECKING, Dict, List, Optional

if TYPE_CHECKING:
    from ..core.models import RuleCategory
    from ..rules.base import BaseRule


class RuleRegistry:
    """
    Registry for managing formatting rules.

    Provides methods to register, retrieve, and query rules.
    """

    def __init__(self) -> None:
        """Initialize an empty registry."""
        self._rules: Dict[str, "BaseRule"] = {}

    def register(self, rule: "BaseRule") -> None:
        """
        Register a rule.

        Args:
            rule: The rule to register

        Raises:
            ValueError: If a rule with the same ID is already registered
        """
        if rule.id in self._rules:
            raise ValueError(f"Rule {rule.id} is already registered")
        self._rules[rule.id] = rule

    def register_all(self, rules: List["BaseRule"]) -> None:
        """
        Register multiple rules.

        Args:
            rules: List of rules to register
        """
        for rule in rules:
            self.register(rule)

    def get(self, rule_id: str) -> Optional["BaseRule"]:
        """
        Get a rule by ID.

        Args:
            rule_id: The rule ID

        Returns:
            The rule if found, None otherwise
        """
        return self._rules.get(rule_id)

    def get_all(self) -> List["BaseRule"]:
        """
        Get all registered rules.

        Returns:
            List of all rules
        """
        return list(self._rules.values())

    def get_by_category(self, category: "RuleCategory") -> List["BaseRule"]:
        """
        Get rules by category.

        Args:
            category: The category to filter by

        Returns:
            List of rules in the category
        """
        return [rule for rule in self._rules.values() if rule.category == category]

    def get_enabled(self) -> List["BaseRule"]:
        """
        Get all enabled rules.

        Returns:
            List of enabled rules
        """
        return [rule for rule in self._rules.values() if rule.enabled]

    def get_ids(self) -> List[str]:
        """
        Get all rule IDs.

        Returns:
            List of rule IDs
        """
        return list(self._rules.keys())

    def __len__(self) -> int:
        """Get the number of registered rules."""
        return len(self._rules)

    def __contains__(self, rule_id: str) -> bool:
        """Check if a rule ID is registered."""
        return rule_id in self._rules

    def __repr__(self) -> str:
        return f"RuleRegistry(rules={len(self._rules)})"
