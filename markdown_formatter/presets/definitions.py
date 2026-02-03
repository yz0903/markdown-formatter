"""
Preset configurations for different use cases.
"""

from typing import List, Literal, Optional

# Import all rules
from ..rules import (
    academic,
    blockquote,
    code,
    heading,
    list as list_rules,
    whitespace,
    writing,
)


def register_all_rules(engine) -> None:
    """Register all rules with the engine."""
    # Register all rules
    for rule in whitespace.whitespace_rules:
        engine.register(rule)
    for rule in heading.heading_rules:
        engine.register(rule)
    for rule in list_rules.list_rules:
        engine.register(rule)
    for rule in blockquote.blockquote_rules:
        engine.register(rule)
    for rule in code.code_rules:
        engine.register(rule)
    for rule in writing.writing_rules:
        engine.register(rule)
    for rule in academic.academic_rules:
        engine.register(rule)


# Base rules (non-academic)
BASE_RULE_IDS = [
    "trailing-spaces",
    "eof-newline",
    "consecutive-blanks",
    "heading-space",
    "heading-blank-lines",
    "heading-hierarchy",
    "heading-toc",
    "list-marker-style",
    "list-indent",
    "blockquote-space",
    "code-fence-style",
    "code-fence-spacing",
    "unwrapped-code",
    "heading-depth",
    "long-paragraph",
    "english-spelling",
    "chinese-spelling",
]

# Academic rule IDs
ACADEMIC_RULE_IDS = [
    "heading-numbering",
    "figure-caption-format",
    "table-caption-format",
    "citation-format",
    "reference-list-format",
    "figure-reference",
    "abstract-format",
    "keywords-format",
]


def _create_preset(
    enabled_rules: List[str],
    list_marker: Literal["-", "*", "+"] = "-",
    max_consecutive_blank_lines: int = 1,
    list_indent_size: int = 2,
    heading_blank_lines_before: int = 1,
    heading_blank_lines_after: int = 1,
    code_fence_style: Literal['```', '~~~'] = "```",
    max_heading_depth: int = 4,
    max_paragraph_chars: int = 800,
    figure_format: str = "Figure 1:",
    table_format: str = "Table 1:",
    citation_style: Literal["ieee", "acm", "apa"] = "ieee",
    enable_english_spell: bool = False,
    enable_chinese_spell: bool = False,
    english_spell_ignore: List[str] = None,
    chinese_spell_ignore: List[str] = None,
    english_custom_dict: Optional[str] = None,
    chinese_custom_dict: Optional[str] = None,
    spell_check_code_blocks: bool = False,
    spell_min_word_length: int = 3,
    # TOC options
    toc_min_headings: int = 3,
    toc_max_depth: int = 3,
    toc_style: Literal["simple", "numbered"] = "simple",
    toc_include_links: bool = True,
    toc_title: str = "## Table of Contents",
    toc_position: Literal["start", "after-first-heading"] = "start",
    hierarchy_strict: bool = False,
) -> dict:
    """Helper to create a preset configuration."""
    if english_spell_ignore is None:
        english_spell_ignore = []
    if chinese_spell_ignore is None:
        chinese_spell_ignore = []

    return {
        "enabled_rules": enabled_rules,
        "list_marker": list_marker,
        "max_consecutive_blank_lines": max_consecutive_blank_lines,
        "list_indent_size": list_indent_size,
        "heading_blank_lines_before": heading_blank_lines_before,
        "heading_blank_lines_after": heading_blank_lines_after,
        "code_fence_style": code_fence_style,
        "max_heading_depth": max_heading_depth,
        "max_paragraph_chars": max_paragraph_chars,
        "figure_format": figure_format,
        "table_format": table_format,
        "citation_style": citation_style,
        "enable_english_spell": enable_english_spell,
        "enable_chinese_spell": enable_chinese_spell,
        "english_spell_ignore": english_spell_ignore,
        "chinese_spell_ignore": chinese_spell_ignore,
        "english_custom_dict": english_custom_dict,
        "chinese_custom_dict": chinese_custom_dict,
        "spell_check_code_blocks": spell_check_code_blocks,
        "spell_min_word_length": spell_min_word_length,
        "toc_min_headings": toc_min_headings,
        "toc_max_depth": toc_max_depth,
        "toc_style": toc_style,
        "toc_include_links": toc_include_links,
        "toc_title": toc_title,
        "toc_position": toc_position,
        "hierarchy_strict": hierarchy_strict,
    }


# Preset definitions
PRESETS = {
    "standard": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "consecutive-blanks",
            "heading-space",
            "heading-blank-lines",
            "heading-toc",
            "list-marker-style",
            "blockquote-space",
            "code-fence-style",
            "code-fence-spacing",
        ],
    ),
    "documentation": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "consecutive-blanks",
            "heading-space",
            "heading-blank-lines",
            "heading-hierarchy",
            "heading-toc",
            "list-marker-style",
            "list-indent",
            "blockquote-space",
            "code-fence-style",
            "code-fence-spacing",
            "unwrapped-code",
        ],
        toc_min_headings=3,
        toc_max_depth=3,
        toc_style="simple",
        toc_title="## Table of Contents",
    ),
    "github": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "consecutive-blanks",
            "heading-space",
            "heading-blank-lines",
            "list-marker-style",
            "list-indent",
            "blockquote-space",
            "code-fence-style",
            "code-fence-spacing",
        ],
    ),
    "quality": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "heading-space",
            "consecutive-blanks",
            "heading-depth",
            "long-paragraph",
            "unwrapped-code",
        ],
    ),
    "writing": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "heading-space",
        ],
        max_consecutive_blank_lines=2,
    ),
    "strict": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "consecutive-blanks",
            "heading-space",
            "heading-blank-lines",
            "list-marker-style",
            "list-indent",
            "blockquote-space",
            "code-fence-style",
            "code-fence-spacing",
            "unwrapped-code",
        ],
    ),
    "ieee": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "heading-space",
            "heading-blank-lines",
            "list-marker-style",
            "list-indent",
            "blockquote-space",
            "code-fence-style",
            "code-fence-spacing",
            "heading-numbering",
            "figure-caption-format",
            "table-caption-format",
            "heading-depth",
            "long-paragraph",
            "citation-format",
            "reference-list-format",
            "figure-reference",
            "abstract-format",
            "keywords-format",
        ],
        figure_format="Figure 1:",
        table_format="Table 1:",
        citation_style="ieee",
    ),
    "acm": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "heading-space",
            "heading-blank-lines",
            "list-marker-style",
            "list-indent",
            "blockquote-space",
            "code-fence-style",
            "code-fence-spacing",
            "heading-numbering",
            "figure-caption-format",
            "table-caption-format",
            "heading-depth",
            "long-paragraph",
            "citation-format",
            "reference-list-format",
            "figure-reference",
            "abstract-format",
            "keywords-format",
        ],
        figure_format="Figure 1.",
        table_format="Table 1.",
        citation_style="acm",
    ),
    "apa": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "heading-space",
            "heading-blank-lines",
            "list-marker-style",
            "list-indent",
            "blockquote-space",
            "code-fence-style",
            "code-fence-spacing",
            "heading-numbering",
            "figure-caption-format",
            "table-caption-format",
            "heading-depth",
            "long-paragraph",
            "citation-format",
            "reference-list-format",
            "figure-reference",
            "abstract-format",
            "keywords-format",
        ],
        figure_format="Figure 1",
        table_format="Table 1",
        max_paragraph_chars=600,
        citation_style="apa",
    ),
    "spellcheck": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "heading-space",
            "consecutive-blanks",
            "heading-depth",
            "long-paragraph",
            "english-spelling",
            "chinese-spelling",
        ],
        enable_english_spell=True,
        enable_chinese_spell=True,
    ),
    "english-spell": _create_preset(
        enabled_rules=[
            "trailing-spaces",
            "eof-newline",
            "heading-space",
            "consecutive-blanks",
            "heading-depth",
            "long-paragraph",
            "english-spelling",
        ],
        enable_english_spell=True,
        enable_chinese_spell=False,
    ),
}

# Preset metadata
PRESET_META = {
    "standard": {
        "label": "Standard",
        "description": "Balanced rules for most use cases with TOC generation",
        "rules_count": len(PRESETS["standard"]["enabled_rules"]),
    },
    "documentation": {
        "label": "Documentation",
        "description": "Full documentation preset with hierarchy validation and TOC",
        "rules_count": len(PRESETS["documentation"]["enabled_rules"]),
    },
    "github": {
        "label": "GitHub",
        "description": "GitHub Flavored Markdown style",
        "rules_count": len(PRESETS["github"]["enabled_rules"]),
    },
    "quality": {
        "label": "Quality",
        "description": "Writing-quality checks with safe fixes",
        "rules_count": len(PRESETS["quality"]["enabled_rules"]),
    },
    "writing": {
        "label": "Writing",
        "description": "Minimal rules for prose and articles",
        "rules_count": len(PRESETS["writing"]["enabled_rules"]),
    },
    "strict": {
        "label": "Strict",
        "description": "All rules for technical docs",
        "rules_count": len(PRESETS["strict"]["enabled_rules"]),
    },
    "ieee": {
        "label": "IEEE",
        "description": "Academic preset for IEEE submissions",
        "rules_count": len(PRESETS["ieee"]["enabled_rules"]),
    },
    "acm": {
        "label": "ACM",
        "description": "Academic preset for ACM submissions",
        "rules_count": len(PRESETS["acm"]["enabled_rules"]),
    },
    "apa": {
        "label": "APA",
        "description": "Academic preset for APA style papers",
        "rules_count": len(PRESETS["apa"]["enabled_rules"]),
    },
    "spellcheck": {
        "label": "Spell Check",
        "description": "Enable both English and Chinese spelling checks",
        "rules_count": len(PRESETS["spellcheck"]["enabled_rules"]),
    },
    "english-spell": {
        "label": "English Spell",
        "description": "Enable English spelling check only",
        "rules_count": len(PRESETS["english-spell"]["enabled_rules"]),
    },
}


def get_preset(name: str) -> dict:
    """
    Get a preset configuration by name.

    Args:
        name: The preset name

    Returns:
        Dictionary with preset configuration

    Raises:
        KeyError: If preset not found
    """
    if name not in PRESETS:
        available = ", ".join(PRESETS.keys())
        raise KeyError(f"Unknown preset '{name}'. Available presets: {available}")
    return PRESETS[name].copy()


def get_available_presets() -> List[str]:
    """List all available preset names."""
    return list(PRESETS.keys())
