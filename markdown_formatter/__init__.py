"""
Python Markdown Formatter

A powerful Markdown formatter and linter with academic writing support.
"""

from .core.engine import FormatEngine
from .core.models import (
    FormatResult,
    LintResult,
    LintSeverity,
    RuleCategory,
    RuleOptions,
)

__version__ = "0.1.0"
__all__ = [
    "FormatEngine",
    "FormatResult",
    "LintResult",
    "LintSeverity",
    "RuleCategory",
    "RuleOptions",
]

# Default engine instance
default_engine = FormatEngine()
