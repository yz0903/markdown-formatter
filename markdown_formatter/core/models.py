"""
Core data models for the markdown formatter.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Literal, Optional


class RuleCategory(str, Enum):
    """Categories of formatting rules."""

    WHITESPACE = "whitespace"
    HEADING = "heading"
    LIST = "list"
    BLOCKQUOTE = "blockquote"
    CODE = "code"
    WRITING = "writing"
    ACADEMIC = "academic"


class LintSeverity(str, Enum):
    """Severity levels for lint results."""

    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


# ListMarker type for type hints
ListMarker = Literal["-", "*", "+"]


@dataclass
class RuleOptions:
    """Options for formatting rules."""

    # Whitespace options
    max_consecutive_blank_lines: int = 1

    # List options
    list_indent_size: int = 2
    list_marker: ListMarker = "-"

    # Heading options
    heading_blank_lines_before: int = 1
    heading_blank_lines_after: int = 1

    # Code block options
    code_fence_style: Literal["```", "~~~"] = "```"

    # Writing quality options
    max_heading_depth: int = 4
    max_paragraph_chars: int = 800

    # Academic options
    figure_format: str = "Figure 1:"
    table_format: str = "Table 1:"
    citation_style: Literal["ieee", "acm", "apa"] = "ieee"

    # Spelling check options
    enable_english_spell: bool = False
    enable_chinese_spell: bool = False
    english_spell_ignore: List[str] = field(default_factory=list)
    chinese_spell_ignore: List[str] = field(default_factory=list)
    english_custom_dict: Optional[str] = None
    chinese_custom_dict: Optional[str] = None
    spell_check_code_blocks: bool = False
    spell_min_word_length: int = 3

    # TOC options
    toc_min_headings: int = 3
    toc_max_depth: int = 3
    toc_style: Literal["simple", "numbered"] = "simple"
    toc_include_links: bool = True
    toc_title: str = "## Table of Contents"
    toc_position: Literal["start", "after-first-heading"] = "start"

    # Hierarchy validation options
    hierarchy_strict: bool = False  # 如果为 True，第一个标题必须是 H1


@dataclass
class LintResult:
    """Result from a lint check."""

    id: str
    rule_id: str
    severity: LintSeverity
    message: str
    line: Optional[int] = None
    lines: Optional[List[int]] = None
    message_key: Optional[str] = None


@dataclass
class FormatResult:
    """Result from formatting content."""

    original: str
    formatted: str
    applied_rules: List[str] = field(default_factory=list)
    lint_results: List[LintResult] = field(default_factory=list)
    changed_lines: List[int] = field(default_factory=list)
    has_changes: bool = False
