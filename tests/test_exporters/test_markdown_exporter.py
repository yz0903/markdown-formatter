"""
Tests for Markdown exporter.
"""

from markdown_formatter.exporters.markdown_exporter import export_markdown
from markdown_formatter.core.models import FormatResult, LintResult, LintSeverity


class TestMarkdownExporter:
    """Tests for Markdown export functionality."""

    def test_export_markdown_no_issues(self) -> None:
        """Test Markdown export with no issues."""
        result = FormatResult(
            original="# Test\n\nContent.",
            formatted="# Test\n\nContent.",
            applied_rules=[],
            lint_results=[],
            changed_lines=[],
            has_changes=False
        )

        output = export_markdown(result)

        assert "## Format Summary" in output
        assert "No changes were made" in output
        assert "## Lint Results" in output
        assert "No issues found" in output

    def test_export_markdown_format_changes(self) -> None:
        """Test Markdown export with format changes."""
        result = FormatResult(
            original="#Test",
            formatted="# Test",
            applied_rules=["heading-space"],
            lint_results=[],
            changed_lines=[1],
            has_changes=True
        )

        output = export_markdown(result)

        assert "## Format Summary" in output
        assert "**Applied Rules**" in output
        assert "heading-space" in output
        assert "**Changed Lines**: 1" in output
        assert "## Lint Results" in output
        assert "No issues found" in output

    def test_export_markdown_lint_warnings(self) -> None:
        """Test Markdown export with lint warnings."""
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

        output = export_markdown(result)

        assert "## Format Summary" in output
        assert "No changes were made" in output
        assert "## Lint Results" in output
        assert "Found 1 issue" in output
        assert "[WARNING] heading-depth" in output
        assert "**Location**: Line 5" in output
        assert "**Message**: Heading depth exceeds maximum" in output

    def test_export_markdown_mixed_results(self) -> None:
        """Test Markdown export with both format changes and lint results."""
        lint_results = [
            LintResult(
                id="lint-1",
                rule_id="long-paragraph",
                severity=LintSeverity.WARNING,
                message="Paragraph is too long",
                line=3
            ),
            LintResult(
                id="lint-2",
                rule_id="trailing-spaces",
                severity=LintSeverity.INFO,
                message="Trailing spaces detected",
                line=5
            )
        ]

        result = FormatResult(
            original="#Test  \n\nLong paragraph here.",
            formatted="# Test\n\nLong paragraph here.",
            applied_rules=["heading-space", "trailing-spaces"],
            lint_results=lint_results,
            changed_lines=[1, 2],
            has_changes=True
        )

        output = export_markdown(result)

        assert "## Format Summary" in output
        assert "**Applied Rules**" in output
        assert "heading-space" in output
        assert "trailing-spaces" in output
        assert "**Changed Lines**: 2" in output
        assert "## Lint Results" in output
        assert "Found 2 issue" in output
        assert "[WARNING] long-paragraph" in output
        assert "[INFO] trailing-spaces" in output

    def test_export_markdown_empty_content(self) -> None:
        """Test Markdown export with empty content."""
        result = FormatResult(
            original="",
            formatted="",
            applied_rules=[],
            lint_results=[],
            changed_lines=[],
            has_changes=False
        )

        output = export_markdown(result)

        assert "## Format Summary" in output
        assert "No changes were made" in output
        assert "## Lint Results" in output
        assert "No issues found" in output

    def test_export_markdown_multiple_lint_results(self) -> None:
        """Test Markdown export with multiple lint results."""
        lint_results = [
            LintResult(
                id="error-1",
                rule_id="critical-error",
                severity=LintSeverity.ERROR,
                message="Critical error found",
                line=1
            ),
            LintResult(
                id="warn-1",
                rule_id="warning-1",
                severity=LintSeverity.WARNING,
                message="Warning message",
                line=5
            ),
            LintResult(
                id="info-1",
                rule_id="info-1",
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

        output = export_markdown(result)

        assert "Found 3 issue" in output
        assert "[ERROR] critical-error" in output
        assert "**Location**: Line 1" in output
        assert "[WARNING] warning-1" in output
        assert "**Location**: Line 5" in output
        assert "[INFO] info-1" in output
        assert "**Location**: Line 10" in output

    def test_export_markdown_lint_with_no_line_number(self) -> None:
        """Test Markdown export with lint result without line number."""
        lint_results = [
            LintResult(
                id="general-1",
                rule_id="general-check",
                severity=LintSeverity.WARNING,
                message="General warning without specific line",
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

        output = export_markdown(result)

        assert "Found 1 issue" in output
        assert "[WARNING] general-check" in output
        assert "**Location**: Unknown location" in output
        assert "**Message**: General warning without specific line" in output

    def test_export_markdown_with_lines_field(self) -> None:
        """Test Markdown export respects lines field in lint results."""
        lint_results = [
            LintResult(
                id="multi-line-1",
                rule_id="multi-line-issue",
                severity=LintSeverity.WARNING,
                message="Issue spans multiple lines",
                line=5,
                lines=[5, 6, 7]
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

        output = export_markdown(result)

        # The exporter should show the line number from the line field
        assert "**Location**: Line 5" in output
        assert "**Message**: Issue spans multiple lines" in output

    def test_export_markdown_format_summary_structure(self) -> None:
        """Test that format summary has correct structure."""
        result = FormatResult(
            original="#Test",
            formatted="# Test",
            applied_rules=["heading-space"],
            lint_results=[],
            changed_lines=[1],
            has_changes=True
        )

        output = export_markdown(result)

        # Check structure order
        format_idx = output.index("## Format Summary")
        lint_idx = output.index("## Lint Results")
        assert format_idx < lint_idx

        # Check headings are level 2
        assert "## Format Summary" in output
        assert "## Lint Results" in output
