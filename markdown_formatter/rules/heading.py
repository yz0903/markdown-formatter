"""
Heading formatting rules.
"""

import re
from typing import TYPE_CHECKING, List, Optional

from ..core.models import RuleCategory, LintSeverity
from ..utils.heading_tree import HeadingNode, extract_heading_tree, count_all_headings
from .base import BaseRule

if TYPE_CHECKING:
    from ..core.models import RuleOptions

from ..core.models import LintResult


class HeadingSpaceRule(BaseRule):
    """Ensure space after # in headings."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="heading-space",
            name="Heading Space",
            description="Ensure space after # in headings",
            category=RuleCategory.HEADING,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Add space after # if missing."""
        # Match # without space after it (but not inside code blocks)
        lines = content.split("\n")
        result = []

        for line in lines:
            # Check if this is a heading (starts with #)
            match = re.match(r"^(#+)([^#\s].*)$", line)
            if match:
                hashes = match.group(1)
                rest = match.group(2)
                result.append(f"{hashes} {rest}")
            else:
                result.append(line)

        return "\n".join(result)


class HeadingBlankLinesRule(BaseRule):
    """Standardize blank lines around headings."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="heading-blank-lines",
            name="Heading Blank Lines",
            description="Standardize blank lines around headings",
            category=RuleCategory.HEADING,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Add blank lines before and after headings."""
        before_count = options.heading_blank_lines_before
        after_count = options.heading_blank_lines_after

        lines = content.split("\n")
        result = []

        for i, line in enumerate(lines):
            # Check if this is a heading line
            if re.match(r"^#+\s", line):
                # Add blank lines before (but not at start of file)
                if i > 0 and before_count > 0:
                    # Check how many blank lines are already before
                    blank_before = 0
                    for j in range(i - 1, -1, -1):
                        if lines[j].strip() == "":
                            blank_before += 1
                        else:
                            break

                    needed = max(0, before_count - blank_before)
                    if result and needed > 0:
                        # Add needed blank lines
                        last_blank = 0
                        for j in range(len(result) - 1, -1, -1):
                            if result[j].strip() == "":
                                last_blank += 1
                            else:
                                break

                        to_add = needed - last_blank
                        for _ in range(to_add):
                            result.append("")

                result.append(line)

                # Add blank lines after (if next line is not blank)
                if i < len(lines) - 1 and after_count > 0:
                    blank_after = 0
                    for j in range(i + 1, len(lines)):
                        if lines[j].strip() == "":
                            blank_after += 1
                        else:
                            break

                    needed = max(0, after_count - blank_after)
                    for _ in range(needed):
                        result.append("")
            else:
                result.append(line)

        return "\n".join(result)


class HeadingHierarchyRule(BaseRule):
    """校验标题层级连续性"""

    def __init__(self) -> None:
        super().__init__(
            rule_id="heading-hierarchy",
            name="Heading Hierarchy",
            description="Validate heading level continuity",
            category=RuleCategory.HEADING,
            enabled=False,  # 默认禁用（仅检查）
        )

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List["LintResult"]:
        """检查层级违规"""
        results: List["LintResult"] = []

        headings = extract_heading_tree(content)

        if not headings:
            return results

        # 检查第一个标题是否为 H1
        first = headings[0]
        if first.level != 1:
            results.append(
                LintResult(
                    id=f"heading-hierarchy-first-{first.line}",
                    rule_id=self.id,
                    severity=LintSeverity.WARNING,
                    message=f"First heading should be H1, found H{first.level}",
                    line=first.line,
                )
            )

        # 检查层级跳跃
        def check_node(node: HeadingNode, parent_level: int = 0) -> None:
            if node.level > parent_level + 1 and parent_level > 0:
                results.append(
                    LintResult(
                        id=f"heading-hierarchy-skip-{node.line}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message=f"Heading level skips from H{parent_level} to H{node.level}",
                        line=node.line,
                    )
                )
            for child in node.children:
                check_node(child, node.level)

        for root in headings:
            check_node(root, 0)

        if changed_lines:
            results = [r for r in results if r.line in changed_lines]

        return results


class HeadingTOCRule(BaseRule):
    """生成或校验目录"""

    def __init__(self) -> None:
        super().__init__(
            rule_id="heading-toc",
            name="Heading TOC",
            description="Generate or validate table of contents",
            category=RuleCategory.HEADING,
            enabled=True,  # 默认启用（用户选择）
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """生成或更新目录"""
        headings = extract_heading_tree(content)

        # 获取配置
        min_headings = getattr(options, "toc_min_headings", 3)
        total_headings = count_all_headings(headings)
        if total_headings < min_headings:
            return content  # 标题太少，不生成目录

        # 生成目录内容
        toc_title = getattr(options, "toc_title", "## Table of Contents")
        max_depth = getattr(options, "toc_max_depth", 3)
        style = getattr(options, "toc_style", "simple")
        include_links = getattr(options, "toc_include_links", True)

        toc_lines: List[str] = [toc_title, ""]
        self._add_toc_entries(headings, toc_lines, 0, max_depth, style, include_links)

        toc_content = "\n".join(toc_lines)

        # 移除现有目录
        content = self._remove_existing_toc(content)

        # 插入新目录
        position = getattr(options, "toc_position", "start")
        if position == "start":
            return toc_content + "\n\n" + content

        # after-first-heading 逻辑：在第一个标题后插入
        lines = content.split("\n")
        for i, line in enumerate(lines):
            if re.match(r"^#+\s", line):
                # 在这个标题后插入目录
                insert_after = i
                # 确保标题后有足够的空行
                while insert_after + 1 < len(lines) and lines[insert_after + 1].strip() == "":
                    insert_after += 1
                # 插入空行和目录
                lines[insert_after + 1:insert_after + 1] = ["", toc_content, ""]
                return "\n".join(lines)

        return toc_content + "\n\n" + content

    def _add_toc_entries(
        self,
        nodes: List[HeadingNode],
        lines: List[str],
        depth: int,
        max_depth: int,
        style: str,
        include_links: bool,
    ) -> None:
        """递归添加目录条目"""
        if depth >= max_depth:
            return

        for i, node in enumerate(nodes):
            indent = "  " * depth
            if style == "numbered":
                prefix = f"{i + 1}. "
            else:
                prefix = "- "

            if include_links:
                entry = f"{indent}{prefix}[{node.text}](#{node.anchor})"
            else:
                entry = f"{indent}{prefix}{node.text}"

            lines.append(entry)
            self._add_toc_entries(node.children, lines, depth + 1, max_depth, style, include_links)

    def _remove_existing_toc(self, content: str) -> str:
        """移除现有目录"""
        lines = content.split("\n")
        toc_patterns = [
            r"^#+\s*Table\s+of\s+Contents",
            r"^#+\s*目录",
            r"^#+\s*TOC",
        ]

        for i, line in enumerate(lines):
            for pattern in toc_patterns:
                if re.match(pattern, line, re.IGNORECASE):
                    # 找到目录结束位置
                    end = i + 1
                    while end < len(lines):
                        stripped = lines[end].strip()
                        if stripped == "" or re.match(r"^\s*[-*]?\s*\[", lines[end]) or re.match(r"^\s*\d+\.\s*\[", lines[end]):
                            end += 1
                        else:
                            break
                    # 删除目录部分
                    return "\n".join(lines[:i] + lines[end:])

        return content

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List["LintResult"]:
        """校验现有目录"""
        results: List["LintResult"] = []

        headings = extract_heading_tree(content)

        # 检查是否有足够多的标题但缺少目录
        total_headings = count_all_headings(headings)
        if total_headings >= getattr(options, "toc_min_headings", 3):
            has_toc = self._find_existing_toc(content)
            if not has_toc:
                results.append(
                    LintResult(
                        id="heading-toc-missing",
                        rule_id=self.id,
                        severity=LintSeverity.INFO,
                        message="Document has multiple headings but no TOC",
                        line=1,
                    )
                )

        return results

    def _find_existing_toc(self, content: str) -> bool:
        """检查是否存在目录"""
        toc_patterns = [
            r"^#+\s*Table\s+of\s+Contents",
            r"^#+\s*目录",
            r"^#+\s*TOC",
        ]
        for line in content.split("\n"):
            for pattern in toc_patterns:
                if re.match(pattern, line, re.IGNORECASE):
                    return True
        return False


# Export list of rules
heading_rules = [
    HeadingSpaceRule(),
    HeadingBlankLinesRule(),
    HeadingHierarchyRule(),
    HeadingTOCRule(),
]
