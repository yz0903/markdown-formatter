"""
Tests for HeadingHierarchyRule.
"""

import pytest

from markdown_formatter.core.models import LintSeverity, RuleOptions
from markdown_formatter.rules.heading import HeadingHierarchyRule


class TestHeadingHierarchyRule:
    """Tests for HeadingHierarchyRule."""

    def test_rule_initialization(self):
        """Test rule is initialized correctly."""
        rule = HeadingHierarchyRule()
        assert rule.id == "heading-hierarchy"
        assert rule.name == "Heading Hierarchy"
        assert rule.description == "Validate heading level continuity"
        assert rule.enabled is False  # Default disabled

    def test_proper_hierarchy_passes(self):
        """Test that proper hierarchy passes validation."""
        content = """# Heading 1

## Heading 2

### Heading 3

## Another Heading 2

### Another Heading 3
"""
        rule = HeadingHierarchyRule()
        options = RuleOptions()
        results = rule.lint(content, options)
        assert len(results) == 0

    def test_first_heading_not_h1(self):
        """Test detection of first heading not being H1."""
        content = """## Heading 2

### Heading 3
"""
        rule = HeadingHierarchyRule()
        options = RuleOptions()
        results = rule.lint(content, options)
        assert len(results) == 1
        assert results[0].severity == LintSeverity.WARNING
        assert "First heading should be H1" in results[0].message
        assert results[0].line == 1

    def test_skipped_level_detected(self):
        """Test detection of skipped heading levels."""
        content = """# Heading 1

### Heading 3  # Skipped H2
"""
        rule = HeadingHierarchyRule()
        options = RuleOptions()
        results = rule.lint(content, options)
        assert len(results) == 1
        assert results[0].severity == LintSeverity.WARNING
        assert "level skips" in results[0].message.lower()
        assert "H1" in results[0].message
        assert "H3" in results[0].message
        assert results[0].line == 3

    def test_multiple_skipped_levels(self):
        """Test detection of multiple skipped levels."""
        content = """# H1

### H3

# H1-2

#### H4  # Skipped H2 and H3
"""
        rule = HeadingHierarchyRule()
        options = RuleOptions()
        results = rule.lint(content, options)
        assert len(results) == 2

    def test_no_headings(self):
        """Test content with no headings."""
        content = "Just some regular text.\nNo headings here."
        rule = HeadingHierarchyRule()
        options = RuleOptions()
        results = rule.lint(content, options)
        assert len(results) == 0

    def test_complex_valid_structure(self):
        """Test complex but valid heading structure."""
        content = """# Main Title

## Section 1

Content here.

### Subsection 1.1

More content.

### Subsection 1.2

## Section 2

Content.

### Subsection 2.1

#### Detail 2.1.1

## Section 3
"""
        rule = HeadingHierarchyRule()
        options = RuleOptions()
        results = rule.lint(content, options)
        assert len(results) == 0

    def test_fix_returns_content_unchanged(self):
        """Test that fix method returns content unchanged."""
        content = "# Heading\n\nSome content"
        rule = HeadingHierarchyRule()
        options = RuleOptions()
        result = rule.fix(content, options)
        assert result == content

    def test_changed_lines_filter(self):
        """Test filtering by changed lines."""
        content = """# H1

### H3  # Line 3 - skipped level

## H2   # Line 5 - valid
"""
        rule = HeadingHierarchyRule()
        options = RuleOptions()
        # Only check line 5
        results = rule.lint(content, options, changed_lines=[5])
        assert len(results) == 0

        # Only check line 3
        results = rule.lint(content, options, changed_lines=[3])
        assert len(results) == 1

    def test_code_blocks_ignored(self):
        """Test that headings in code blocks are ignored."""
        content = """# H1

```
## Not a real H2
### Not a real H3
```

## Real H2
"""
        rule = HeadingHierarchyRule()
        options = RuleOptions()
        results = rule.lint(content, options)
        assert len(results) == 0
