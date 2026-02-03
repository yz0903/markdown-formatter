"""
SARIF exporter for formatter results.

Static Analysis Results Interchange Format (SARIF) is a standard format
for the output of static analysis tools.
"""

import json
from datetime import datetime, timezone
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..core.models import FormatResult


def export_sarif(
    result: "FormatResult",
    tool_name: str = "markdown-formatter",
    tool_version: str = "0.1.0",
) -> str:
    """
    Export format result as SARIF v2.1.0.

    Args:
        result: The format result to export
        tool_name: Name of the tool
        tool_version: Version of the tool

    Returns:
        SARIF JSON string
    """
    # Convert lint results to SARIF results
    sarif_results = []
    for lint in result.lint_results:
        sarif_result = {
            "ruleId": lint.rule_id,
            "level": _severity_to_level(lint.severity),
            "message": {
                "text": lint.message,
            },
        }

        # Add location if available
        if lint.line is not None:
            sarif_result["locations"] = [
                {
                    "physicalLocation": {
                        "artifactLocation": {
                            "uri": "<stdin>",
                        },
                        "region": {
                            "startLine": lint.line,
                        },
                    }
                }
            ]

        # Add partial finger prints for stable IDs
        if lint.id:
            sarif_result["partialFingerprints"] = {
                "id": hashlib_sha256(lint.id)[:16],
            }

        sarif_results.append(sarif_result)

    # Build SARIF document
    sarif = {
        "version": "2.1.0",
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": tool_name,
                        "version": tool_version,
                        "informationUri": "https://github.com/your-org/markdown-formatter",
                    }
                },
                "results": sarif_results,
            }
        ],
        "inlineExternalProperties": [
            {
                "artifactLocation": {
                    "uri": "<stdin>",
                }
            }
        ],
    }

    return json.dumps(sarif, indent=2)


def _severity_to_level(severity: str) -> str:
    """Convert lint severity to SARIF level."""
    severity_map = {
        "error": "error",
        "warning": "warning",
        "info": "note",
    }
    return severity_map.get(severity, "warning")


def hashlib_sha256(value: str) -> str:
    """Simple hash function for SARIF partial fingerprints."""
    import hashlib
    return hashlib.sha256(value.encode()).hexdigest()
