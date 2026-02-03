"""
Academic formatting lint rules.
"""

import re
from typing import TYPE_CHECKING, List, Optional, Tuple

from ..core.models import LintResult, LintSeverity, RuleCategory
from .base import BaseRule

if TYPE_CHECKING:
    from ..core.models import RuleOptions


def escape_regex(value: str) -> str:
    """Escape special regex characters."""
    return re.escape(value)


def is_in_code_fence(line: str, fence_state: dict) -> bool:
    """Check if a line is inside a code fence."""
    match = re.match(r"^(```|~~~)", line)
    if match:
        in_fence = fence_state.get("inFence", False)
        fence = fence_state.get("fence")

        if not in_fence:
            fence_state["inFence"] = True
            fence_state["fence"] = match.group(1)
        elif fence == match.group(1):
            fence_state["inFence"] = False
            fence_state["fence"] = None

    return fence_state.get("inFence", False)


def parse_caption_format(
    format_str: Optional[str], fallback_label: str, fallback_punctuation: str = ":"
) -> Tuple[str, str]:
    """Parse caption format to extract label and punctuation."""
    normalized = (format_str or "").strip()
    match = re.match(r"^([A-Za-z.]+)\s+1\s*([.:])?", normalized)
    if match:
        return match.group(1), (match.group(2) or fallback_punctuation)
    return fallback_label, fallback_punctuation


def match_caption(line: str, labels: List[str]) -> Optional[dict]:
    """Match a figure/table caption line."""
    if not labels:
        return None

    pattern = f"^({'|'.join(escape_regex(l) for l in labels)})\\s+(\\d+)([.:])?\\s+(.+)"
    match = re.match(pattern, line, re.IGNORECASE)
    if match:
        return {
            "label": match.group(1),
            "number": int(match.group(2)),
            "punctuation": match.group(3) or "",
            "caption": (match.group(4) or "").strip(),
        }
    return None


class HeadingNumberingRule(BaseRule):
    """Check heading numbering consistency."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="heading-numbering",
            name="Heading Numbering",
            description="Check heading numbering consistency",
            category=RuleCategory.ACADEMIC,
            enabled=False,
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check heading numbering structure."""
        results: List[LintResult] = []
        lines = content.split("\n")
        fence_state = {"inFence": False, "fence": None}
        stack: List[int] = []
        numbering_seen = False

        for i, line in enumerate(lines):
            if is_in_code_fence(line, fence_state):
                continue

            heading_match = re.match(r"^(#+)\s+", line)
            if not heading_match:
                continue

            level = len(heading_match.group(1))
            text = line[heading_match.end():]
            numbering_match = re.match(r"^(\d+(?:\.\d+)*)(?:[.)])?\s+", text)

            if not numbering_match:
                if numbering_seen:
                    results.append(
                        LintResult(
                            id=f"heading-numbering-missing-{i + 1}",
                            rule_id=self.id,
                            severity=LintSeverity.WARNING,
                            message="Heading numbering is missing or malformed",
                            line=i + 1,
                        )
                    )
                continue

            numbering_seen = True
            numbers = [int(n) for n in numbering_match.group(1).split(".") if n.isdigit()]
            depth = len(numbers)

            # Check depth matches level
            if depth != level:
                results.append(
                    LintResult(
                        id=f"heading-numbering-depth-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message="Heading numbering depth should match heading level",
                        line=i + 1,
                    )
                )

            # Check hierarchy
            if len(stack) < depth - 1:
                results.append(
                    LintResult(
                        id=f"heading-numbering-hierarchy-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message="Heading numbering skipped a parent level",
                        line=i + 1,
                    )
                )
            else:
                # Check prefix consistency
                for j in range(min(depth - 1, len(stack))):
                    if numbers[j] != stack[j]:
                        results.append(
                            LintResult(
                                id=f"heading-numbering-prefix-{i + 1}",
                                rule_id=self.id,
                                severity=LintSeverity.WARNING,
                                message="Heading numbering prefix is inconsistent",
                                line=i + 1,
                            )
                        )
                        break

            # Check sequence
            expected = None
            if len(stack) >= depth:
                expected = stack[depth - 1] + 1
            elif len(stack) == depth - 1:
                expected = 1

            if expected is not None and numbers[depth - 1] != expected:
                expected_path = ".".join(map(str, numbers[: depth - 1] + [expected]))
                results.append(
                    LintResult(
                        id=f"heading-numbering-sequence-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message=f"Heading number should be {expected_path}",
                        line=i + 1,
                    )
                )

            # Update stack
            stack = stack[:depth]
            if depth <= len(stack):
                stack[depth - 1] = numbers[depth - 1]
            else:
                stack.append(numbers[depth - 1])

        # Filter by changed lines
        if changed_lines:
            results = [r for r in results if r.line in changed_lines]

        return results


class FigureCaptionFormatRule(BaseRule):
    """Check figure caption format."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="figure-caption-format",
            name="Figure Caption Format",
            description="Check figure caption format",
            category=RuleCategory.ACADEMIC,
            enabled=False,
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check figure caption formatting."""
        label, punctuation = parse_caption_format(
            getattr(options, "figure_format", None), "Figure", ":"
        )
        expected_label = label.lower()
        labels = list(set([label, "Figure", "Fig.", "Fig"]))

        results: List[LintResult] = []
        lines = content.split("\n")
        fence_state = {"inFence": False, "fence": None}
        last_number = 0

        for i, line in enumerate(lines):
            if is_in_code_fence(line, fence_state):
                continue

            caption = match_caption(line, labels)
            if not caption:
                continue

            if changed_lines and (i + 1) not in changed_lines:
                continue

            if caption["label"].lower() != expected_label:
                results.append(
                    LintResult(
                        id=f"figure-caption-label-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message="Figure caption label is inconsistent",
                        line=i + 1,
                    )
                )

            if caption["punctuation"] != punctuation:
                results.append(
                    LintResult(
                        id=f"figure-caption-punctuation-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message="Figure caption should use the configured punctuation",
                        line=i + 1,
                    )
                )

            if caption["number"] != last_number + 1:
                results.append(
                    LintResult(
                        id=f"figure-caption-sequence-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message=f"Figure numbering should continue with {last_number + 1}",
                        line=i + 1,
                    )
                )

            if not caption["caption"]:
                results.append(
                    LintResult(
                        id=f"figure-caption-empty-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message="Figure caption should include descriptive text",
                        line=i + 1,
                    )
                )

            if not results or results[-1].line == i + 1:
                last_number = caption["number"]

        return results


class TableCaptionFormatRule(BaseRule):
    """Check table caption format."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="table-caption-format",
            name="Table Caption Format",
            description="Check table caption format",
            category=RuleCategory.ACADEMIC,
            enabled=False,
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check table caption formatting."""
        label, punctuation = parse_caption_format(
            getattr(options, "table_format", None), "Table", ":"
        )
        expected_label = label.lower()
        labels = list(set([label, "Table", "Tab.", "Tab"]))

        results: List[LintResult] = []
        lines = content.split("\n")
        fence_state = {"inFence": False, "fence": None}
        last_number = 0

        for i, line in enumerate(lines):
            if is_in_code_fence(line, fence_state):
                continue

            caption = match_caption(line, labels)
            if not caption:
                continue

            if changed_lines and (i + 1) not in changed_lines:
                continue

            if caption["label"].lower() != expected_label:
                results.append(
                    LintResult(
                        id=f"table-caption-label-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message="Table caption label is inconsistent",
                        line=i + 1,
                    )
                )

            if caption["punctuation"] != punctuation:
                results.append(
                    LintResult(
                        id=f"table-caption-punctuation-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message="Table caption should use the configured punctuation",
                        line=i + 1,
                    )
                )

            if caption["number"] != last_number + 1:
                results.append(
                    LintResult(
                        id=f"table-caption-sequence-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message=f"Table numbering should continue with {last_number + 1}",
                        line=i + 1,
                    )
                )

            if not caption["caption"]:
                results.append(
                    LintResult(
                        id=f"table-caption-empty-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message="Table caption should include descriptive text",
                        line=i + 1,
                    )
                )

            if not results or results[-1].line == i + 1:
                last_number = caption["number"]

        return results


class CitationFormatRule(BaseRule):
    """Check citation format."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="citation-format",
            name="Citation Format",
            description="Check citation format (IEEE/ACM/APA)",
            category=RuleCategory.ACADEMIC,
            enabled=False,
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check citation formatting."""
        style = getattr(options, "citation_style", "ieee")
        results: List[LintResult] = []
        lines = content.split("\n")
        fence_state = {"inFence": False, "fence": None}

        for i, line in enumerate(lines):
            if is_in_code_fence(line, fence_state):
                continue

            if changed_lines and (i + 1) not in changed_lines:
                continue

            has_bracket = bool(re.search(r"\[\d+(?:\s*,\s*\d+|\s*-\s*\d+)?\]", line))
            has_apa = bool(re.search(r"\([A-Z][A-Za-z.\s]+?,\s*\d{4}[a-z]?\)", line))

            if style in ("ieee", "acm") and has_apa:
                results.append(
                    LintResult(
                        id=f"citation-format-style-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message='Citations should use bracketed numeric style (e.g., [1]).',
                        line=i + 1,
                    )
                )
            elif style == "apa" and has_bracket:
                results.append(
                    LintResult(
                        id=f"citation-format-style-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message='Citations should use APA author-year style (e.g., (Smith, 2024)).',
                        line=i + 1,
                    )
                )

        return results


class ReferenceListFormatRule(BaseRule):
    """Check reference list format."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="reference-list-format",
            name="Reference List Format",
            description="Check reference list format",
            category=RuleCategory.ACADEMIC,
            enabled=False,
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check reference list formatting."""
        style = getattr(options, "citation_style", "ieee")
        results: List[LintResult] = []
        lines = content.split("\n")
        fence_state = {"inFence": False, "fence": None}

        in_references = False
        reference_heading_depth = 0
        expected_number = 1

        for i, line in enumerate(lines):
            if is_in_code_fence(line, fence_state):
                continue

            # Check for references heading
            ref_heading_match = re.match(r"^(#+)\s+(References|参考文献|Bibliography)", line, re.IGNORECASE)
            if ref_heading_match:
                in_references = True
                reference_heading_depth = len(ref_heading_match.group(1))
                expected_number = 1
                continue

            # Check if we've left the references section
            if in_references and re.match(r"^#+\s+", line):
                depth = len(re.match(r"^(#+)", line).group(1))
                if depth <= reference_heading_depth:
                    in_references = False

            if not in_references:
                continue

            if changed_lines and (i + 1) not in changed_lines:
                continue

            if not line.strip():
                continue

            if style in ("ieee", "acm"):
                match = re.match(r"^\s*\[(\d+)\]\s+.+", line)
                if not match:
                    results.append(
                        LintResult(
                            id=f"reference-list-format-style-{i + 1}",
                            rule_id=self.id,
                            severity=LintSeverity.WARNING,
                            message='References should use bracketed numeric entries (e.g., [1]).',
                            line=i + 1,
                        )
                    )
                    continue

                num = int(match.group(1))
                if num != expected_number:
                    results.append(
                        LintResult(
                            id=f"reference-list-format-seq-{i + 1}",
                            rule_id=self.id,
                            severity=LintSeverity.WARNING,
                            message=f"Reference numbering should continue with [{expected_number}].",
                            line=i + 1,
                        )
                    )
                    expected_number = num
                expected_number = num + 1

            elif style == "apa":
                if re.match(r"^\s*\[\d+\]", line):
                    results.append(
                        LintResult(
                            id=f"reference-list-format-style-{i + 1}",
                            rule_id=self.id,
                            severity=LintSeverity.WARNING,
                            message="APA reference entries should not be bracket-numbered.",
                            line=i + 1,
                        )
                    )
                    continue

                if not re.search(r"[A-Za-z].*\(\d{4}[a-z]?\)", line):
                    results.append(
                        LintResult(
                            id=f"reference-list-format-pattern-{i + 1}",
                            rule_id=self.id,
                            severity=LintSeverity.WARNING,
                            message='APA references should start with author and year (e.g., Smith, J. (2024)).',
                            line=i + 1,
                        )
                    )

        return results


class FigureReferenceRule(BaseRule):
    """Check figure reference order."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="figure-reference",
            name="Figure Reference",
            description="Check figure reference order",
            category=RuleCategory.ACADEMIC,
            enabled=False,
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check that figures are referenced after they are defined."""
        label, _ = parse_caption_format(
            getattr(options, "figure_format", None), "Figure", ":"
        )
        labels = list(set([label, "Figure", "Fig.", "Fig"]))

        results: List[LintResult] = []
        lines = content.split("\n")
        fence_state = {"inFence": False, "fence": None}

        # Find all figure definitions
        caption_lines: dict[int, int] = {}
        for i, line in enumerate(lines):
            if is_in_code_fence(line, fence_state):
                continue
            caption = match_caption(line, labels)
            if caption:
                caption_lines[caption["number"]] = i + 1

        # Check references
        for i, line in enumerate(lines):
            if is_in_code_fence(line, fence_state):
                continue

            if changed_lines and (i + 1) not in changed_lines:
                continue

            ref_match = re.search(r"\b(Figure|Fig\.)\s+(\d+)\b", line, re.IGNORECASE)
            if not ref_match:
                continue

            figure_number = int(ref_match.group(2))
            caption_line = caption_lines.get(figure_number)

            if not caption_line:
                results.append(
                    LintResult(
                        id=f"figure-reference-missing-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message=f"Figure {figure_number} is referenced before it is defined.",
                        line=i + 1,
                    )
                )
            elif i + 1 < caption_line:
                results.append(
                    LintResult(
                        id=f"figure-reference-order-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message=f"Figure {figure_number} should be defined before it is referenced.",
                        line=i + 1,
                    )
                )

        return results


class AbstractFormatRule(BaseRule):
    """Check abstract section format."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="abstract-format",
            name="Abstract Format",
            description="Check abstract section format",
            category=RuleCategory.ACADEMIC,
            enabled=False,
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check abstract section exists and has content."""
        lines = content.split("\n")
        abstract_heading_line = None

        for i, line in enumerate(lines):
            if re.match(r"^#{1,6}\s+(Abstract|摘要)", line, re.IGNORECASE):
                abstract_heading_line = i + 1
                break

        if abstract_heading_line is None:
            return [
                LintResult(
                    id="abstract-format-missing",
                    rule_id=self.id,
                    severity=LintSeverity.WARNING,
                    message="Abstract section is missing.",
                    line=1,
                )
            ]

        # Check if abstract has content
        content_length = 0
        for i in range(abstract_heading_line, len(lines)):
            line = lines[i]
            if re.match(r"^#{1,6}\s+", line):
                break
            if line.strip():
                content_length += len(line.strip())
                if content_length > 0:
                    break

        if content_length == 0:
            return [
                LintResult(
                    id="abstract-format-empty",
                    rule_id=self.id,
                    severity=LintSeverity.WARNING,
                    message="Abstract section has no content.",
                    line=abstract_heading_line,
                )
            ]

        return []


class KeywordsFormatRule(BaseRule):
    """Check keywords section format."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="keywords-format",
            name="Keywords Format",
            description="Check keywords section format",
            category=RuleCategory.ACADEMIC,
            enabled=False,
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """Check keywords section exists and has valid content."""
        lines = content.split("\n")
        keywords_heading_line = None
        keywords_line = None

        for i, line in enumerate(lines):
            if re.match(r"^#{1,6}\s+(Keywords|关键词)", line, re.IGNORECASE):
                keywords_heading_line = i + 1
                # Find next non-empty line
                for j in range(i + 1, len(lines)):
                    if re.match(r"^#{1,6}\s+", lines[j]):
                        break
                    if lines[j].strip():
                        keywords_line = {"text": lines[j].strip(), "line": j + 1}
                        break
                break

        if not keywords_heading_line:
            return [
                LintResult(
                    id="keywords-format-missing",
                    rule_id=self.id,
                    severity=LintSeverity.WARNING,
                    message="Keywords section is missing.",
                    line=1,
                )
            ]

        if not keywords_line:
            return [
                LintResult(
                    id="keywords-format-empty",
                    rule_id=self.id,
                    severity=LintSeverity.WARNING,
                    message="Keywords section has no content.",
                    line=keywords_heading_line,
                )
            ]

        # Check keyword format
        parts = [p.strip() for p in re.split(r"[,;，；]", keywords_line["text"]) if p.strip()]
        if not parts:
            return [
                LintResult(
                    id="keywords-format-invalid",
                    rule_id=self.id,
                    severity=LintSeverity.WARNING,
                    message="Keywords should be a comma- or semicolon-separated list.",
                    line=keywords_line["line"],
                )
            ]

        if len(parts) > 12:
            return [
                LintResult(
                    id="keywords-format-count",
                    rule_id=self.id,
                    severity=LintSeverity.WARNING,
                    message="Too many keywords; keep the list concise.",
                    line=keywords_line["line"],
                )
            ]

        return []


# Export list of rules
academic_rules = [
    HeadingNumberingRule(),
    FigureCaptionFormatRule(),
    TableCaptionFormatRule(),
    CitationFormatRule(),
    ReferenceListFormatRule(),
    FigureReferenceRule(),
    AbstractFormatRule(),
    KeywordsFormatRule(),
]
