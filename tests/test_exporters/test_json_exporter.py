"""
Tests for JSON exporter.
"""

import json
from markdown_formatter.exporters.json_exporter import export_json
from markdown_formatter.core.models import FormatResult, LintResult, LintSeverity


class TestJSONExporter:
    """Tests for JSON export functionality."""

    def test_export_json_no_changes(self) -> None:
        """Test JSON export with no changes."""
        result = FormatResult(
            original="# Test\n\nContent.",
            formatted="# Test\n\nContent.",
            applied_rules=[],
            lint_results=[],
            changed_lines=[],
            has_changes=False
        )

        output = export_json(result)
        data = json.loads(output)

        assert data["has_changes"] is False
        assert data["applied_rules"] == []
        assert data["changed_lines"] == []
        assert data["lint_results"] == []

    def test_export_json_with_changes(self) -> None:
        """Test JSON export with formatting changes."""
        result = FormatResult(
            original="#Test",
            formatted="# Test",
            applied_rules=["heading-space"],
            lint_results=[],
            changed_lines=[1],
            has_changes=True
        )

        output = export_json(result)
        data = json.loads(output)

        assert data["has_changes"] is True
        assert data["applied_rules"] == ["heading-space"]
        assert data["changed_lines"] == [1]
        assert data["lint_results"] == []

    def test_export_json_with_lint_results(self) -> None:
        """Test JSON export with lint results."""
        lint_result = LintResult(
            id="test-1",
            rule_id="heading-depth",
            severity=LintSeverity.WARNING,
            message="Heading depth exceeds maximum",
            line=5
        )

        result = FormatResult(
            original="# Test\n\nContent.",
            formatted="# Test\n\nContent.",
            applied_rules=[],
            lint_results=[lint_result],
            changed_lines=[],
            has_changes=False
        )

        output = export_json(result)
        data = json.loads(output)

        assert data["has_changes"] is False
        assert len(data["lint_results"]) == 1
        assert data["lint_results"][0]["id"] == "test-1"
        assert data["lint_results"][0]["rule_id"] == "heading-depth"
        assert data["lint_results"][0]["severity"] == "warning"
        assert data["lint_results"][0]["message"] == "Heading depth exceeds maximum"
        assert data["lint_results"][0]["line"] == 5

    def test_export_json_full_result(self) -> None:
        """Test JSON export with complete result data."""
        lint_results = [
            LintResult(
                id="lint-1",
                rule_id="trailing-spaces",
                severity=LintSeverity.INFO,
                message="Trailing spaces detected",
                line=3,
                lines=[3]
            ),
            LintResult(
                id="lint-2",
                rule_id="long-paragraph",
                severity=LintSeverity.WARNING,
                message="Paragraph exceeds maximum length",
                line=10,
                lines=[10, 11, 12]
            )
        ]

        result = FormatResult(
            original="#Test  \n\nContent.",
            formatted="# Test\n\nContent.",
            applied_rules=["heading-space", "trailing-spaces"],
            lint_results=lint_results,
            changed_lines=[1, 2],
            has_changes=True
        )

        output = export_json(result)
        data = json.loads(output)

        assert data["has_changes"] is True
        assert set(data["applied_rules"]) == {"heading-space", "trailing-spaces"}
        assert data["changed_lines"] == [1, 2]
        assert len(data["lint_results"]) == 2

        # Check first lint result
        assert data["lint_results"][0]["id"] == "lint-1"
        assert data["lint_results"][0]["rule_id"] == "trailing-spaces"
        assert data["lint_results"][0]["severity"] == "info"
        assert data["lint_results"][0]["line"] == 3
        assert data["lint_results"][0]["lines"] == [3]

        # Check second lint result
        assert data["lint_results"][1]["id"] == "lint-2"
        assert data["lint_results"][1]["rule_id"] == "long-paragraph"
        assert data["lint_results"][1"]["severity"] == "warning"
        assert data["lint_results"][1]["line"] == 10
        assert data["lint_results"][1]["lines"] == [10, 11, 12]

    def test_export_json_with_multiple_lint_results(self) -> None:
        """Test JSON export with multiple lint results of different types."""
        lint_results = [
            LintResult(
                id="error-1",
                rule_id="syntax-error",
                severity=LintSeverity.ERROR,
                message="Critical syntax error",
                line=1
            ),
            LintResult(
                id="warn-1",
                rule_id="style-warning",
                severity=LintSeverity.WARNING,
                message="Style suggestion",
                line=5
            ),
            LintResult(
                id="info-1",
                rule_id="info-note",
                severity=LintSeverity.INFO,
                message="Informational message",
                line=10
            )
        ]

        result = FormatResult(
            original="Content",
            formatted="Content",
            applied_rules=[],
            lint_results=lint_results,
            changed_lines=[],
            has_changes=False
        )

        output = export_json(result)
        data = json.loads(output)

        assert len(data["lint_results"]) == 3

        # Verify severity levels
        severities = [r["severity"] for r in data["lint_results"]]
        assert "error" in severities
        assert "warning" in severities
        assert "info" in severities

    def test_export_json_empty_content(self) -> None:
        """Test JSON export with empty content."""
        result = FormatResult(
            original="",
            formatted="",
            applied_rules=[],
            lint_results=[],
            changed_lines=[],
            has_changes=False
        )

        output = export_json(result)
        data = json.loads(output)

        assert data["has_changes"] is False
        assert data["applied_rules"] == []
        assert data["changed_lines"] == []
        assert data["lint_results"] == []
