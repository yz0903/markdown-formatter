"""
JSON exporter for formatter results.
"""

import json
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..core.models import FormatResult


def export_json(result: "FormatResult") -> str:
    """
    Export format result as JSON.

    Args:
        result: The format result to export

    Returns:
        JSON string
    """
    data = {
        "has_changes": result.has_changes,
        "applied_rules": result.applied_rules,
        "changed_lines": result.changed_lines,
        "lint_results": [
            {
                "id": r.id,
                "rule_id": r.rule_id,
                "severity": r.severity,
                "message": r.message,
                "line": r.line,
                "lines": r.lines,
            }
            for r in result.lint_results
        ],
    }

    return json.dumps(data, indent=2)
