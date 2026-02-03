"""
Tests for HeadingTOCRule.
"""

import pytest

from markdown_formatter.core.models import RuleOptions
from markdown_formatter.rules.heading import HeadingTOCRule


class TestHeadingTOCRule:
    """Tests for HeadingTOCRule."""

    def test_rule_initialization(self):
        """Test rule is initialized correctly."""
        rule = HeadingTOCRule()
        assert rule.id == "heading-toc"
        assert rule.name == "Heading TOC"
        assert rule.description == "Generate or validate table of contents"
        assert rule.enabled is True  # Default enabled

    def test_generate_toc_simple(self):
        """Test generating simple TOC."""
        content = """# Introduction

Some content.

## Features

Feature 1.

### Detail

More details.
"""
        rule = HeadingTOCRule()
        options = RuleOptions()
        result = rule.fix(content, options)

        assert "## Table of Contents" in result
        assert "[Introduction](#introduction)" in result
        assert "[Features](#features)" in result
        assert "[Detail](#detail)" in result

    def test_generate_toc_numbered(self):
        """Test generating numbered TOC."""
        content = """# Introduction

## Features

### Detail
"""
        rule = HeadingTOCRule()
        options = RuleOptions(toc_style="numbered")
        result = rule.fix(content, options)

        assert "## Table of Contents" in result
        assert "1. [Introduction](#introduction)" in result
        assert "1. [Features](#features)" in result
        assert "1. [Detail](#detail)" in result

    def test_generate_toc_max_depth(self):
        """Test TOC with max depth limit."""
        content = """# H1

## H2

### H3

#### H4
"""
        rule = HeadingTOCRule()
        options = RuleOptions(toc_max_depth=2)
        result = rule.fix(content, options)

        # H1 and H2 should be in TOC
        assert "[H1](#h1)" in result
        assert "[H2](#h2)" in result
        # H3 should not be in TOC (depth 2 limit)
        assert "[H3](#h3)" not in result
        assert "[H4](#h4)" not in result

    def test_min_headings_threshold(self):
        """Test TOC is not generated with too few headings."""
        content = """# Only Title

Some content.
"""
        rule = HeadingTOCRule()
        options = RuleOptions(toc_min_headings=3)
        result = rule.fix(content, options)

        # Should not generate TOC
        assert "Table of Contents" not in result

    def test_update_existing_toc(self):
        """Test updating existing TOC."""
        content = """## Table of Contents

- [Old](#old)

# New Heading

## Section
"""
        rule = HeadingTOCRule()
        options = RuleOptions()
        result = rule.fix(content, options)

        # Old TOC should be replaced
        assert "[Old](#old)" not in result
        assert "[New Heading](#new-heading)" in result
        assert "[Section](#section)" in result

    def test_no_toc_without_links(self):
        """Test TOC generation without links."""
        content = """# Introduction

## Features

### Details
"""
        rule = HeadingTOCRule()
        options = RuleOptions(toc_include_links=False)
        result = rule.fix(content, options)

        assert "## Table of Contents" in result
        assert "- Introduction" in result
        assert "- Features" in result
        # Should not have markdown links
        assert "[Introduction](#introduction)" not in result

    def test_custom_toc_title(self):
        """Test TOC with custom title."""
        content = """# Introduction

## Features

### Details
"""
        rule = HeadingTOCRule()
        options = RuleOptions(toc_title="## 目录")
        result = rule.fix(content, options)

        assert "## 目录" in result
        assert "Table of Contents" not in result

    def test_toc_position_start(self):
        """Test TOC at start of document."""
        content = """# Title

Content here.
"""
        rule = HeadingTOCRule()
        options = RuleOptions(toc_position="start", toc_min_headings=1)
        result = rule.fix(content, options)

        # TOC should be at the beginning
        lines = result.split("\n")
        assert lines[0] == "## Table of Contents"

    def test_lint_missing_toc(self):
        """Test linting detects missing TOC."""
        content = """# Title

## Section 1

## Section 2

## Section 3
"""
        rule = HeadingTOCRule()
        options = RuleOptions()
        results = rule.lint(content, options)

        # Should detect missing TOC (3+ headings)
        assert len(results) == 1
        assert "toc" in results[0].message.lower()

    def test_lint_with_toc(self):
        """Test linting passes with existing TOC."""
        content = """## Table of Contents

- [Title](#title)
  - [Section 1](#section-1)

# Title

## Section 1
"""
        rule = HeadingTOCRule()
        options = RuleOptions()
        results = rule.lint(content, options)

        assert len(results) == 0

    def test_lint_few_headings_no_warning(self):
        """Test no warning with few headings."""
        content = """# Title

Some content.
"""
        rule = HeadingTOCRule()
        options = RuleOptions()
        results = rule.lint(content, options)

        # Should not warn about missing TOC with only 1 heading
        assert len(results) == 0

    def test_find_existing_toc(self):
        """Test finding existing TOC."""
        rule = HeadingTOCRule()

        # Should find TOC
        assert rule._find_existing_toc("## Table of Contents\n")
        assert rule._find_existing_toc("## 目录\n")
        assert rule._find_existing_toc("# TOC\n")

        # Should not find TOC
        assert not rule._find_existing_toc("# Introduction\n")
        assert not rule._find_existing_toc("Just content\n")

    def test_code_blocks_ignored_for_toc(self):
        """Test that headings in code blocks are not included in TOC."""
        content = """# Real Heading

```
# Not a Heading
## Also Not a Heading
```

## Another Real Heading

### Third Heading
"""
        rule = HeadingTOCRule()
        options = RuleOptions(toc_min_headings=2)
        result = rule.fix(content, options)

        assert "[Real Heading](#real-heading)" in result
        assert "[Another Real Heading](#another-real-heading)" in result
        assert "[Third Heading](#third-heading)" in result
        # Check that headings from code blocks are not in TOC
        assert "[Not a Heading](#not-a-heading)" not in result
        assert "[Also Not a Heading](#also-not-a-heading)" not in result

    def test_nested_heading_structure_in_toc(self):
        """Test TOC with complex nested structure."""
        content = """# H1

## H2-1

### H3-1

## H2-2

### H3-2

#### H4
"""
        rule = HeadingTOCRule()
        options = RuleOptions()
        result = rule.fix(content, options)

        lines = result.split("\n")
        toc_lines = []
        in_toc = False
        for line in lines:
            if "Table of Contents" in line:
                in_toc = True
            elif in_toc:
                if line.strip() == "" and len(toc_lines) > 0:
                    break
                toc_lines.append(line)

        # Check indentation (should have nested structure)
        toc_text = "\n".join(toc_lines)
        assert "[H1](#h1)" in toc_text
        # H2 should be indented
        assert any("  " in line and "[H2-1](#h2-1)" in line for line in toc_lines)
        # H3 should be more indented
        assert any("    " in line and "[H3-1](#h3-1)" in line for line in toc_lines)
