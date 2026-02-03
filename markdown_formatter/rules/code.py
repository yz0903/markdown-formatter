"""
Code block formatting rules.
"""

import re
from typing import TYPE_CHECKING, List, Optional

from ..core.models import LintResult, LintSeverity, RuleCategory
from .base import BaseRule

if TYPE_CHECKING:
    from ..core.models import RuleOptions


class CodeFenceStyleRule(BaseRule):
    """Unify code fence style."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="code-fence-style",
            name="Code Fence Style",
            description="Unify code fence style",
            category=RuleCategory.CODE,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Convert all code fences to the configured style."""
        target_fence = options.code_fence_style
        other_fence = "~~~" if target_fence == "```" else "```"

        # Replace all instances of the other fence with target
        # Need to handle opening and closing separately
        lines = content.split("\n")
        result = []
        in_fence = False
        fence_char = None

        for line in lines:
            # Check if this is a fence line
            if re.match(r"^`{3,}", line):
                if not in_fence:
                    # Opening fence
                    in_fence = True
                    fence_char = "```"
                    # Get the language spec if any
                    lang = line[3:].strip()
                    if lang:
                        result.append(f"{target_fence} {lang}")
                    else:
                        result.append(target_fence)
                else:
                    # Closing fence
                    in_fence = False
                    result.append(target_fence)
            elif re.match(r"^~{3,}", line):
                if not in_fence:
                    # Opening fence
                    in_fence = True
                    fence_char = "~~~"
                    # Get the language spec if any
                    lang = line[3:].strip()
                    if lang:
                        result.append(f"{target_fence} {lang}")
                    else:
                        result.append(target_fence)
                else:
                    # Closing fence
                    in_fence = False
                    result.append(target_fence)
            else:
                result.append(line)

        return "\n".join(result)


class CodeFenceSpacingRule(BaseRule):
    """Add blank lines around code fences."""

    def __init__(self) -> None:
        super().__init__(
            rule_id="code-fence-spacing",
            name="Code Fence Spacing",
            description="Add blank lines around code fences",
            category=RuleCategory.CODE,
            enabled=True,
        )

    def fix(self, content: str, options: "RuleOptions") -> str:
        """Ensure blank lines before and after code fences."""
        lines = content.split("\n")
        result = []

        for i, line in enumerate(lines):
            # Check if this is a code fence line
            if re.match(r"^`{3,}|^~{3,}", line):
                # Add blank line before if not already present
                if i > 0 and result and result[-1].strip() != "":
                    result.append("")

                result.append(line)

                # Add blank line after if not already present
                if i < len(lines) - 1 and lines[i + 1].strip() != "":
                    result.append("")
            else:
                result.append(line)

        return "\n".join(result)


class UnwrappedCodeRule(BaseRule):
    """检测未包裹在代码块中的代码行。"""

    # 预编译的正则表达式模式
    CODE_PATTERNS = [
        # Shell 命令
        r"^\s*(pip|pip3|npm|cargo|python|python3|node|git|docker|yarn|pnpm)\s",
        r"^\s*(pip install|npm install|npm run|cargo install|cargo build)\s",
        # Markdown 工具
        r"^\s*markdown-formatter\s",
        # Python
        r"^\s*(import|from)\s+\w+",
        r"^\s*(def|class|async def)\s+\w+",
        r"^\s*(if|elif|else:|for|while|try|except|finally:|with)\b",
        # JavaScript/TypeScript
        r"^\s*(const|let|var)\s+\w+\s*=",
        r"^\s*(function|async function)\s+\w+",
        r"^\s*(import|from|export)\s",
        # Rust
        r"^\s*(fn|let|mut|pub)\s+\w+",
        r"^\s*(use|mod)\s+",
        # Java
        r"^\s*(public|private|protected|static|final|class|interface|enum)\s",
        r"^\s*(import|package)\s+",
        # Go
        r"^\s*(func|type|var|const)\s+\w+",
        r"^\s*(import|package)\s+",
        # C/C++
        r"^\s*#(include|define|ifdef|ifndef|endif)\s",
        r"^\s*(int|void|char|float|double|struct|enum)\s+\w+",
        # Ruby
        r"^\s*(def|class|module|require|include)\s+",
        # PHP
        r"^\s*(function|class|interface|trait)\s+\w+",
        r"^\s*(use|namespace)\s+",
    ]

    def __init__(self) -> None:
        super().__init__(
            rule_id="unwrapped-code",
            name="Unwrapped Code",
            description="检测未包裹在代码块中的代码行",
            category=RuleCategory.CODE,
            enabled=True,
        )
        # 编译所有模式以提高性能
        self._compiled_patterns = [re.compile(p, re.IGNORECASE) for p in self.CODE_PATTERNS]

    def _is_code_line(self, line: str, in_list_context: bool = False) -> bool:
        """检查一行是否看起来像代码。

        Args:
            line: 要检查的行
            in_list_context: 是否在列表上下文中（列表项的续行）
        """
        line_stripped = line.strip()

        # 跳过空行
        if not line_stripped:
            return False

        # 跳过 Markdown 标题（但不跳过 #include 等 C 预处理指令）
        if line_stripped.startswith("#") and not re.match(r"^#\s*(include|define|ifdef|ifndef|endif|pragma)\b", line):
            return False

        # 跳过列表项符号行本身
        if re.match(r"^[\s]*[-*+]\s+\S", line) or re.match(r"^[\s]*\d+\.\s+\S", line):
            return False

        # 如果在列表上下文中（续行），跳过检测
        if in_list_context:
            return False

        # 检查是否匹配任何代码模式
        for pattern in self._compiled_patterns:
            if pattern.match(line):
                return True

        return False

    def lint(
        self,
        content: str,
        options: "RuleOptions",
        changed_lines: Optional[List[int]] = None,
    ) -> List[LintResult]:
        """检测未包裹的代码行。"""
        results: List[LintResult] = []
        lines = content.split("\n")
        in_code_block = False
        code_fence = None
        in_list_context = False
        last_line_was_list_item = False

        for i, line in enumerate(lines):
            # 检查代码围栏
            fence_match = re.match(r"^(```|~~~)(.*?)$", line)
            if fence_match:
                if not in_code_block:
                    # 进入代码块
                    in_code_block = True
                    code_fence = fence_match.group(1)
                elif code_fence == fence_match.group(1):
                    # 退出代码块（匹配相同类型的围栏）
                    in_code_block = False
                    code_fence = None
                in_list_context = False
                last_line_was_list_item = False
                continue

            # 跳过代码块内的行
            if in_code_block:
                continue

            # 检测列表项
            is_list_item = bool(re.match(r"^[\s]*[-*+]\s+\S", line) or re.match(r"^[\s]*\d+\.\s+\S", line))

            if is_list_item:
                last_line_was_list_item = True
                in_list_context = True
                continue  # 跳过列表项符号行本身
            elif last_line_was_list_item and line.strip() and not line.startswith("#"):
                # 这是列表项的续行，保持列表上下文
                if line.strip() == "" or re.match(r"^\s*$", line):
                    in_list_context = False
                    last_line_was_list_item = False
            else:
                # 不在列表上下文中
                in_list_context = False
                last_line_was_list_item = False

            # 跳过 HTML 标签
            if re.match(r"^\s*<[^>]+>", line):
                continue

            # 检查是否是未包裹的代码行
            if self._is_code_line(line, in_list_context):
                results.append(
                    LintResult(
                        id=f"unwrapped-code-{i + 1}",
                        rule_id=self.id,
                        severity=LintSeverity.WARNING,
                        message="此行看起来像代码但没有被代码块包裹",
                        line=i + 1,
                        lines=[i + 1],
                    )
                )

        # 如果指定了 changed_lines，只返回相关的结果
        if changed_lines:
            results = [r for r in results if r.line in changed_lines]

        return results


# Export list of rules
code_rules = [
    CodeFenceStyleRule(),
    CodeFenceSpacingRule(),
    UnwrappedCodeRule(),
]
