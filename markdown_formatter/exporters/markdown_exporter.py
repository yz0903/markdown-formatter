"""
Markdown exporter for formatter results.
"""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..core.models import FormatResult


def export_markdown(result: "FormatResult") -> str:
    """
    Export format result as a Markdown report.

    Args:
        result: The format result to export

    Returns:
        Markdown string
    """
    lines = []

    if result.has_changes:
        lines.append(f"## Format Summary\n")
        lines.append(f"- **Applied Rules**: {', '.join(result.applied_rules)}")
        lines.append(f"- **Changed Lines**: {len(result.changed_lines)}")
    else:
        lines.append("## Format Summary\n")
        lines.append("No changes were made.")

    if result.lint_results:
        lines.append(f"\n## Lint Results\n")
        lines.append(f"Found {len(result.lint_results)} issue(s):\n")

        for lint in result.lint_results:
            location = f"Line {lint.line}" if lint.line else "Unknown location"
            lines.append(f"### [{lint.severity.upper()}] {lint.rule_id}")
            lines.append(f"**Location**: {location}")
            lines.append(f"**Message**: {lint.message}")
            lines.append("")
    else:
        lines.append(f"\n## Lint Results\n")
        lines.append("No issues found.")

    return "\n".join(lines)
