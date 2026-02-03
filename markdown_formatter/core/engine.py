"""
Core formatting engine.
"""

from typing import TYPE_CHECKING, Dict, List, Optional, Set

if TYPE_CHECKING:
    from ..core.models import (
        FormatResult,
        LintResult,
        LintSeverity,
        RuleCategory,
        RuleOptions,
    )
    from ..rules.base import BaseRule
    from ..utils.diff import compute_changed_lines
    from .registry import RuleRegistry

from .models import (
    FormatResult,
    LintResult,
    LintSeverity,
    RuleCategory,
    RuleOptions,
)
from .registry import RuleRegistry
from ..utils.diff import compute_changed_lines


# Map rule categories to default lint severity
RULE_SEVERITY_MAP: Dict[RuleCategory, LintSeverity] = {
    RuleCategory.WHITESPACE: LintSeverity.INFO,
    RuleCategory.HEADING: LintSeverity.WARNING,
    RuleCategory.LIST: LintSeverity.WARNING,
    RuleCategory.BLOCKQUOTE: LintSeverity.INFO,
    RuleCategory.CODE: LintSeverity.WARNING,
    RuleCategory.WRITING: LintSeverity.WARNING,
    RuleCategory.ACADEMIC: LintSeverity.WARNING,
}


def get_rule_severity(category: RuleCategory) -> LintSeverity:
    """Get the default severity for a rule category."""
    return RULE_SEVERITY_MAP.get(category, LintSeverity.WARNING)


class FormatEngine:
    """
    Main formatting engine.

    Manages rules and executes formatting in the correct order.
    """

    # Fixed order for executing fix rules to avoid conflicts
    RULE_ORDER: List[str] = [
        # 1. Process code blocks first (protect content from other rules)
        "code-fence-style",
        "code-fence-spacing",
        # 2. Process line-level whitespace
        "trailing-spaces",
        # 3. Process headings
        "heading-space",
        "heading-blank-lines",
        "heading-toc",  # Generate TOC after heading formatting
        # 4. Process lists
        "list-marker-style",
        "list-indent",
        # 5. Process blockquotes
        "blockquote-space",
        # 6. Process paragraph-level whitespace (last to avoid conflicts)
        "consecutive-blanks",
        "eof-newline",
    ]

    def __init__(self) -> None:
        """Initialize the engine with default options."""
        self.registry = RuleRegistry()
        self._default_options = RuleOptions()

    def register(self, rule: "BaseRule") -> None:
        """Register a rule."""
        self.registry.register(rule)

    def register_all(self, rules: List["BaseRule"]) -> None:
        """Register multiple rules."""
        self.registry.register_all(rules)

    def get_rules(self) -> List["BaseRule"]:
        """Get all registered rules."""
        return self.registry.get_all()

    def get_rule(self, rule_id: str) -> Optional["BaseRule"]:
        """Get a rule by ID."""
        return self.registry.get(rule_id)

    def get_rules_by_category(self, category: RuleCategory) -> List["BaseRule"]:
        """Get rules by category."""
        return self.registry.get_by_category(category)

    def format(
        self,
        content: str,
        enabled_rules: Optional[List[str]] = None,
        disabled_rules: Optional[List[str]] = None,
        **options,
    ) -> FormatResult:
        """
        Format markdown content.

        Args:
            content: The markdown content to format
            enabled_rules: List of rule IDs to enable (None = use default)
            disabled_rules: List of rule IDs to disable
            **options: Rule options to override defaults

        Returns:
            FormatResult with formatted content and lint results
        """
        # Merge options
        merged_options = RuleOptions(**{**self._get_default_options_dict(), **options})

        # Get enabled rules
        enabled_set = self._get_enabled_rules(enabled_rules, disabled_rules)

        # Execute fix rules in order
        applied_rules: List[str] = []
        result = content

        for rule_id in self.RULE_ORDER:
            if rule_id not in enabled_set:
                continue

            rule = self.registry.get(rule_id)
            if not rule or not hasattr(rule, "fix"):
                continue

            before = result
            result = rule.fix(result, merged_options)

            if before != result:
                applied_rules.append(rule_id)

        # Compute changed lines
        changed_lines = compute_changed_lines(content, result)

        # Execute lint rules
        lint_results: List[LintResult] = []
        for rule_id in enabled_set:
            rule = self.registry.get(rule_id)
            if not rule or not hasattr(rule, "lint"):
                continue

            results = rule.lint(result, merged_options, changed_lines)

            # Filter by changed lines if specified
            if changed_lines:
                results = [
                    r
                    for r in results
                    if r.line is None or r.line in changed_lines
                ]

            # Add metadata
            for lint_result in results:
                lint_result.rule_id = lint_result.rule_id or rule_id
                lint_result.severity = lint_result.severity or get_rule_severity(
                    rule.category
                )
                if lint_result.id is None:
                    lint_result.id = f"{rule_id}-{len(lint_results)}"
                if lint_result.lines is None and lint_result.line is not None:
                    lint_result.lines = [lint_result.line]

                lint_results.append(lint_result)

        return FormatResult(
            original=content,
            formatted=result,
            applied_rules=applied_rules,
            lint_results=lint_results,
            changed_lines=changed_lines,
            has_changes=content != result,
        )

    def _get_enabled_rules(
        self,
        enabled_rules: Optional[List[str]],
        disabled_rules: Optional[List[str]],
    ) -> Set[str]:
        """Get the set of enabled rule IDs."""
        if enabled_rules is not None:
            enabled = set(enabled_rules)
        else:
            enabled = {rule.id for rule in self.registry.get_enabled()}

        if disabled_rules:
            enabled -= set(disabled_rules)

        return enabled

    def _get_default_options_dict(self) -> dict:
        """Get default options as a dict."""
        return {
            "max_consecutive_blank_lines": self._default_options.max_consecutive_blank_lines,
            "list_indent_size": self._default_options.list_indent_size,
            "list_marker": self._default_options.list_marker,
            "heading_blank_lines_before": self._default_options.heading_blank_lines_before,
            "heading_blank_lines_after": self._default_options.heading_blank_lines_after,
            "code_fence_style": self._default_options.code_fence_style,
            "max_heading_depth": self._default_options.max_heading_depth,
            "max_paragraph_chars": self._default_options.max_paragraph_chars,
            "figure_format": self._default_options.figure_format,
            "table_format": self._default_options.table_format,
            "citation_style": self._default_options.citation_style,
            "enable_english_spell": self._default_options.enable_english_spell,
            "enable_chinese_spell": self._default_options.enable_chinese_spell,
            "english_spell_ignore": self._default_options.english_spell_ignore,
            "chinese_spell_ignore": self._default_options.chinese_spell_ignore,
            "english_custom_dict": self._default_options.english_custom_dict,
            "chinese_custom_dict": self._default_options.chinese_custom_dict,
            "spell_check_code_blocks": self._default_options.spell_check_code_blocks,
            "spell_min_word_length": self._default_options.spell_min_word_length,
            "toc_min_headings": self._default_options.toc_min_headings,
            "toc_max_depth": self._default_options.toc_max_depth,
            "toc_style": self._default_options.toc_style,
            "toc_include_links": self._default_options.toc_include_links,
            "toc_title": self._default_options.toc_title,
            "toc_position": self._default_options.toc_position,
            "hierarchy_strict": self._default_options.hierarchy_strict,
        }

    def set_default_options(self, **options) -> None:
        """Set default options."""
        for key, value in options.items():
            if hasattr(self._default_options, key):
                setattr(self._default_options, key, value)

    def get_default_options(self) -> RuleOptions:
        """Get default options."""
        return self._default_options
