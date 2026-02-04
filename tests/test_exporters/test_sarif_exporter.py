"""
Tests for SARIF exporter.
"""

import json
from markdown_formatter.exporters.sarif_exporter import export_sarif
from markdown_formatter.core.models import FormatResult, LintResult, LintSeverity


class TestSARIFExporter:
    """Tests for SARIF export functionality."""

    def test_export_sarif_basic_structure(self) -> None:
        """Test SARIF export has correct basic structure."""
        result = FormatResult(
            original="# Test\n\nContent.",
            formatted="# Test\n\nContent.",
            applied_rules=[],
            lint_results=[],
            changed_lines=[],
            has_changes=False
        )

        output = export_sarif(result)
        data = json.loads(output)

        assert data["version"] == "2.1.0"
        assert "$schema" in data
        assert "runs" in data
        assert len(data["runs"]) == 1
        assert "inlineExternalProperties" in data

    def test_export_sarif_tool_information(self) -> None:
        """Test SARIF export includes correct tool information."""
        result = FormatResult(
            original="Content",
            formatted="Content",
            applied_rules=[],
            lint_results=[],
            changed_lines=[],
            has_changes=False
        )

        output = export_sarif(result)
        data = json.loads(output)

        tool = data["runs"][0]["tool"]["driver"]
        assert tool["name"] == "markdown-formatter"
        assert tool["version"] == "0.1.0"
        assert "informationUri" in tool

    def test_export_sarif_with_results(self) -> None:
        """Test SARIF export with lint results."""
        lint_results = [
            LintResult(
                id="test-1",
                rule_id="heading-depth",
                severity=LintSeverity.WARNING,
                message="Heading depth exceeds maximum",
                line=5
            )
        ]

        result = FormatResult(
            original="# Test\n\nContent.",
            formatted="# Test\n\nContent.",
            applied_rules=[],
            lint_results=lint_results,
            changed_lines=[],
            has_changes=False
        )

        output = export_sarif(result)
        data = json.loads(output)

        sarif_results = data["runs"][0]["results"]
        assert len(sarif_results) == 1

        result_data = sarif_results[0]
        assert result_data["ruleId"] == "heading-depth"
        assert result_data["level"] == "warning"
        assert result_data["message"]["text"] == "Heading depth exceeds maximum"

    def test_export_sarif_severity_levels(self) -> None:
        """Test SARIF severity level mapping."""
        lint_results = [
            LintResult(
                id="error-1",
                rule_id="error-rule",
                severity=LintSeverity.ERROR,
                message="Error message",
                line=1
            ),
            LintResult(
                id="warn-1",
                rule_id="warning-rule",
                severity=LintSeverity.WARNING,
                message="Warning message",
                line=2
            ),
            LintResult(
                id="info-1",
                rule_id="info-rule",
                severity=LintSeverity.INFO,
                message="Info message",
                line=3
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

        output = export_sarif(result)
        data = json.loads(output)

        sarif_results = data["runs"][0]["results"]
        assert len(sarif_results) == 3

        # Check severity mappings
        levels = {r["ruleId"]: r["level"] for r in sarif_results}
        assert levels["error-rule"] == "error"
        assert levels["warning-rule"] == "warning"
        assert levels["info-rule"] == "note"

    def test_export_sarif_location_information(self) -> None:
        """Test SARIF export includes location information."""
        lint_results = [
            LintResult(
                id="location-test",
                rule_id="test-rule",
                severity=LintSeverity.WARNING,
                message="Test message",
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

        output = export_sarif(result)
        data = json.loads(output)

        sarif_results = data["runs"][0]["results"]
        result_data = sarif_results[0]

        assert "locations" in result_data
        locations = result_data["locations"]
        assert len(locations) == 1

        physical_location = locations[0]["physicalLocation"]
        assert physical_location["artifactLocation"]["uri"] == "<stdin>"
        assert physical_location["region"]["startLine"] == 10

    def test_export_sarif_fingerprints(self) -> None:
        """Test SARIF export includes partial fingerprints."""
        lint_results = [
            LintResult(
                id="test-fingerprint-abc123",
                rule_id="fingerprint-rule",
                severity=LintSeverity.WARNING,
                message="Test fingerprint",
                line=5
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

        output = export_sarif(result)
        data = json.loads(output)

        sarif_results = data["runs"][0]["results"]
        result_data = sarif_results[0]

        assert "partialFingerprints" in result_data
        assert "id" in result_data["partialFingerprints"]

        # Fingerprint should be a hash (16 chars for first 16 bytes of SHA256)
        fingerprint = result_data["partialFingerprints"]["id"]
        assert len(fingerprint) == 16
        # Should be hexadecimal
        assert all(c in "0123456789abcdef" for c in fingerprint)

    def test_export_sarif_no_issues(self) -> None:
        """Test SARIF export with no lint results."""
        result = FormatResult(
            original="Content",
            formatted="Content",
            applied_rules=[],
            lint_results=[],
            changed_lines=[],
            has_changes=False
        )

        output = export_sarif(result)
        data = json.loads(output)

        sarif_results = data["runs"][0]["results"]
        assert len(sarif_results) == 0

    def test_export_sarif_custom_tool_info(self) -> None:
        """Test SARIF export with custom tool information."""
        result = FormatResult(
            original="Content",
            formatted="Content",
            applied_rules=[],
            lint_results=[],
            changed_lines=[],
            has_changes=False
        )

        output = export_sarif(
            result,
            tool_name="custom-tool",
            tool_version="2.0.0"
        )
        data = json.loads(output)

        tool = data["runs"][0]["tool"]["driver"]
        assert tool["name"] == "custom-tool"
        assert tool["version"] == "2.0.0"

    def test_export_sarif_without_line_number(self) -> None:
        """Test SARIF export handles results without line numbers."""
        lint_results = [
            LintResult(
                id="no-line",
                rule_id="general-rule",
                severity=LintSeverity.WARNING,
                message="General warning without line number",
                line=None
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

        output = export_sarif(result)
        data = json.loads(output)

        sarif_results = data["runs"][0]["results"]
        result_data = sarif_results[0]

        # Should not have locations if no line number
        assert "locations" not in result_data
        assert result_data["ruleId"] == "general-rule"
        assert result_data["message"]["text"] == "General warning without line number"

    def test_export_sarif_schema_uri(self) -> None:
        """Test SARIF export uses correct schema URI."""
        result = FormatResult(
            original="Content",
            formatted="Content",
            applied_rules=[],
            lint_results=[],
            changed_lines=[],
            has_changes=False
        )

        output = export_sarif(result)
        data = json.loads(output)

        assert data["$schema"] == "https://json.schemastore.org/sarif-2.1.0.json"

    def test_export_sarif_inline_external_properties(self) -> None:
        """Test SARIF export includes inline external properties."""
        result = FormatResult(
            original="Content",
            formatted="Content",
            applied_rules=[],
            lint_results=[],
            changed_lines=[],
            has_changes=False
        )

        output = export_sarif(result)
        data = json.loads(output)

        assert "inlineExternalProperties" in data
        assert len(data["inlineExternalProperties"]) == 1
        assert data["inlineExternalProperties"][0]["artifactLocation"]["uri"] == "<stdin>"

    def test_export_sarif_multiple_results(self) -> None:
        """Test SARIF export with multiple results."""
        lint_results = [
            LintResult(
                id="result-1",
                rule_id="rule-1",
                severity=LintSeverity.ERROR,
                message="Error message",
                line=1
            ),
            LintResult(
                id="result-2",
                rule_id="rule-2",
                severity=LintSeverity.WARNING,
                message="Warning message",
                line=5
            ),
            LintResult(
                id="result-3",
                rule_id="rule-3",
                severity=LintSeverity.INFO,
                message="Info message",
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

        output = export_sarif(result)
        data = json.loads(output)

        sarif_results = data["runs"][0]["results"]
        assert len(sarif_results) == 3

        # Verify rule IDs
        rule_ids = [r["ruleId"] for r in sarif_results]
        assert "rule-1" in rule_ids
        assert "rule-2" in rule_ids
        assert "rule-3" in rule_ids
