"""
标题树提取和处理工具
"""
import re
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class HeadingNode:
    """表示文档中的一个标题"""
    level: int
    text: str
    line: int
    anchor: str
    children: List['HeadingNode'] = field(default_factory=list)
    parent: Optional['HeadingNode'] = None


def _skip_yaml_frontmatter(lines: List[str], start_index: int = 0) -> int:
    """跳过 YAML frontmatter，返回结束位置的索引

    如果检测到 YAML frontmatter（--- 开头和结尾），返回结束后的下一行索引。
    如果没有检测到，返回 start_index。
    """
    if start_index != 0:
        return start_index

    # 检查是否以 --- 开头
    if len(lines) > start_index and lines[start_index].strip() == "---":
        # 查找结束的 ---
        for i in range(start_index + 1, len(lines)):
            if lines[i].strip() == "---":
                return i + 1  # 返回结束标记后的下一行

    return start_index


def extract_heading_tree(content: str) -> List[HeadingNode]:
    """从 Markdown 内容中提取标题树结构"""
    lines = content.split("\n")

    # 跳过 YAML frontmatter
    start_line = _skip_yaml_frontmatter(lines)

    fence_state = {"inFence": False, "fence": None, "linesInFence": 0, "justEnteredFence": False}
    headings = []
    stack: List[HeadingNode] = []

    for i in range(start_line, len(lines)):
        line = lines[i]

        # 先检查是否是标题
        is_heading = re.match(r"^(#+)\s+(.+)$", line) is not None

        # 检查是否是代码围栏行
        is_fence_line = re.match(r"^(```|~~~)", line) is not None

        # 跳过代码块
        in_fence = _is_in_code_fence(line, fence_state)

        # 如果当前在代码块内，但这一行是标题
        # 使用启发式：
        # - 第一行标题假设是代码内容
        # - 如果已经有过非标题内容，假设围栏未关闭
        # - 如果前一行也是标题：
        #   - 检查标题层级关系
        #   - 如果层级递增（更深嵌套，如 H1 -> H2），假设是代码示例
        #   - 如果层级递减或相同，假设围栏未关闭
        if in_fence and is_heading:
            current_level = len(re.match(r"^(#+)\s+", line).group(1))

            # 检查前一行是否也是标题（在代码块内）
            if fence_state.get("lastLineWasHeading", False):
                last_level = fence_state.get("lastHeadingLevel", 1)
                # 层级递增（更深，如 H1 -> H2, H2 -> H3），假设是代码示例
                if current_level > last_level:
                    fence_state["linesInFence"] = fence_state.get("linesInFence", 0) + 1
                    fence_state["lastHeadingLevel"] = current_level
                else:
                    # 层级递减或相同，假设围栏未关闭
                    fence_state["inFence"] = False
                    fence_state["fence"] = None
                    fence_state["linesInFence"] = 0
                    fence_state["lastLineWasHeading"] = False
                    in_fence = False
            elif fence_state.get("linesInFence", 0) > 0:
                # 已经有过非标题内容，认为围栏可能未关闭
                fence_state["inFence"] = False
                fence_state["fence"] = None
                fence_state["linesInFence"] = 0
                fence_state["lastLineWasHeading"] = False
                in_fence = False
            else:
                # 第一行标题，需要进一步判断
                # 检查是否紧跟在代码围栏开始后（行首）
                # 如果是，假设是代码示例；如果不是，假设围栏未关闭
                if fence_state.get("justEnteredFence", False):
                    # 刚进入代码块，假设是代码示例
                    fence_state["linesInFence"] = 1
                    fence_state["lastLineWasHeading"] = True
                    fence_state["lastHeadingLevel"] = current_level
                    fence_state["justEnteredFence"] = False
                else:
                    # 不是刚进入代码块，假设围栏未关闭
                    fence_state["inFence"] = False
                    fence_state["fence"] = None
                    fence_state["linesInFence"] = 0
                    fence_state["lastLineWasHeading"] = False
                    in_fence = False
        elif in_fence and not is_fence_line:
            # 如果在代码块内且不是围栏行，增加计数
            fence_state["linesInFence"] = fence_state.get("linesInFence", 0) + 1
            fence_state["lastLineWasHeading"] = False
            fence_state["justEnteredFence"] = False
        elif not in_fence:
            # 退出代码块，重置计数
            fence_state["linesInFence"] = 0
            fence_state["lastLineWasHeading"] = False
            fence_state["justEnteredFence"] = False

        if in_fence:
            continue

        match = re.match(r"^(#+)\s+(.+)$", line)
        if not match:
            continue

        level = len(match.group(1))
        text = match.group(2).strip()
        anchor = _generate_anchor(text)

        node = HeadingNode(
            level=level,
            text=text,
            line=i + 1,
            anchor=anchor,
        )

        # 构建树结构
        while stack and stack[-1].level >= level:
            stack.pop()

        if stack:
            stack[-1].children.append(node)
            node.parent = stack[-1]
        else:
            headings.append(node)

        stack.append(node)

    return headings


def count_all_headings(nodes: List[HeadingNode]) -> int:
    """递归计算所有标题数量"""
    count = len(nodes)
    for node in nodes:
        count += count_all_headings(node.children)
    return count


def flatten_headings(nodes: List[HeadingNode]) -> List[HeadingNode]:
    """将标题树展平为列表（按文档顺序）"""
    result: List[HeadingNode] = []
    for node in nodes:
        result.append(node)
        result.extend(flatten_headings(node.children))
    return result


def _is_in_code_fence(line: str, fence_state: dict) -> bool:
    """检查行是否在代码块内

    改进版本：
    - 遇到标题时自动重置不完整围栏状态
    - 只支持标准 Markdown（围栏必须在行首）
    - 更健壮的状态管理

    注意：此函数只负责检测代码围栏状态，不应该在这里处理自动重置逻辑。
    自动重置应该在 extract_heading_tree 中处理，因为我们需要区分
    "在代码块内的标题"和"不完整围栏后的标题"。
    """
    # 检测代码围栏（标准 Markdown：行首必须是 ``` 或 ~~~）
    match = re.match(r"^(```|~~~)", line)
    if match:
        fence_marker = match.group(1)
        in_fence = fence_state.get("inFence", False)
        current_fence = fence_state.get("fence")

        if not in_fence:
            # 进入代码块
            fence_state["inFence"] = True
            fence_state["fence"] = fence_marker
            fence_state["justEnteredFence"] = True
        elif current_fence == fence_marker:
            # 退出代码块（围栏类型必须匹配）
            fence_state["inFence"] = False
            fence_state["fence"] = None
            fence_state["justEnteredFence"] = False

    return fence_state.get("inFence", False)


def _generate_anchor(text: str) -> str:
    """生成 GitHub 风格的锚点 ID"""
    anchor = text.lower()
    # 移除非单词字符（保留连字符和空格用于后续处理）
    anchor = re.sub(r'[^\w\s-]', '', anchor)
    # 将空格和下划线转换为连字符
    anchor = re.sub(r'[\s_]+', '-', anchor)
    return anchor.strip('-')


def _has_unclosed_fence(content: str) -> bool:
    """检查文档是否存在未关闭的代码围栏（用于测试）"""
    lines = content.split("\n")
    fence_count = 0

    for line in lines:
        match = re.match(r"^(```|~~~)", line)
        if match:
            fence_count += 1

    return fence_count % 2 != 0
