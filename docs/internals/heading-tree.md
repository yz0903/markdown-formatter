# Heading Tree

Internal implementation of heading tree extraction and manipulation.

## Overview

The heading tree module provides functionality to extract, analyze, and manipulate Markdown heading structures. This is used by heading-related rules like TOC generation and hierarchy validation.

## Location

```python
# markdown_formatter/utils/heading_tree.py
```

## Data Structures

### HeadingNode

```python
@dataclass
class HeadingNode:
    """Represents a heading in the document tree."""

    level: int              # H1-H6 (1-6)
    text: str              # Heading text (without #)
    anchor: str            # URL-friendly slug
    line: int              # Line number (1-based)
    children: List[HeadingNode]  # Nested headings
```

**Example:**

```python
# For heading: "## Deep Learning for NLP"
HeadingNode(
    level=2,
    text="Deep Learning for NLP",
    anchor="deep-learning-for-nlp",
    line=42,
    children=[]
)
```

## Functions

### extract_heading_tree()

Extract all headings as a tree structure.

```python
def extract_heading_tree(content: str) -> List[HeadingNode]:
    """Extract heading tree from markdown content.

    Args:
        content: Markdown content

    Returns:
        List of root-level heading nodes

    Example:
        >>> headings = extract_heading_tree("# Title\\n## Subtitle")
        >>> len(headings)
        1
        >>> headings[0].text
        'Title'
    """
```

**Behavior:**

1. Parse content line-by-line
2. Detect heading lines (start with `#`)
3. Build tree based on heading levels
4. Generate anchors for each heading

**Returns:** List of root-level H1 headings (or highest level if no H1)

---

### count_all_headings()

Count total headings in tree.

```python
def count_all_headings(headings: List[HeadingNode]) -> int:
    """Count all headings including nested.

    Args:
        headings: List of root heading nodes

    Returns:
        Total number of headings
    """
```

---

### find_heading_by_anchor()

Find a heading by its anchor.

```python
def find_heading_by_anchor(headings: List[HeadingNode], anchor: str) -> Optional[HeadingNode]:
    """Find heading by anchor text.

    Args:
        headings: List of root heading nodes
        anchor: Anchor to search for

    Returns:
        HeadingNode if found, None otherwise
    """
```

## Anchor Generation

### Algorithm

```python
def generate_anchor(text: str) -> str:
    """Generate URL-friendly anchor from heading text.

    Process:
    1. Lowercase the text
    2. Remove special characters
    3. Replace spaces with hyphens
    4. Remove consecutive hyphens
    5. Limit to reasonable length

    Examples:
        "Hello World" → "hello-world"
        "API & REST" → "api-rest"
        "C++ Guide" → "c-guide"
    """
```

### Implementation

```python
import re

def generate_anchor(text: str) -> str:
    # Lowercase
    anchor = text.lower()

    # Remove special chars (keep alphanumeric, hyphen, underscore)
    anchor = re.sub(r"[^a-z0-9\s-_]", "", anchor)

    # Replace spaces and underscores with hyphens
    anchor = re.sub(r"[\s_]+", "-", anchor)

    # Remove consecutive hyphens
    anchor = re.sub(r"-+", "-", anchor)

    # Strip leading/trailing hyphens
    anchor = anchor.strip("-")

    # Limit length (optional)
    anchor = anchor[:50]

    return anchor if anchor else "heading"
```

## Tree Building

### Algorithm

```python
def extract_heading_tree(content: str) -> List[HeadingNode]:
    lines = content.split("\n")
    root_nodes = []
    stack = []  # Track current path in tree

    for i, line in enumerate(lines, start=1):
        match = re.match(r"^(#+)\s+(.+)$", line)
        if not match:
            continue

        level = len(match.group(1))
        text = match.group(2).strip()

        # Create node
        node = HeadingNode(
            level=level,
            text=text,
            anchor=generate_anchor(text),
            line=i,
            children=[]
        )

        # Find parent in stack
        while stack and stack[-1].level >= level:
            stack.pop()

        if stack:
            # Add as child of last node in stack
            stack[-1].children.append(node)
        else:
            # New root node
            root_nodes.append(node)

        stack.append(node)

    return root_nodes
```

### Example

**Input:**

```markdown
# Main Title

## Section 1

### Subsection 1.1

### Subsection 1.2

## Section 2

### Subsection 2.1
```

**Tree Structure:**

```
MainTitle (H1, line 1)
├── Section 1 (H2, line 5)
│   ├── Subsection 1.1 (H3, line 7)
│   └── Subsection 1.2 (H3, line 9)
└── Section 2 (H2, line 11)
    └── Subsection 2.1 (H3, line 13)
```

**Returned:**

```python
[
    HeadingNode(
        level=1,
        text="Main Title",
        anchor="main-title",
        line=1,
        children=[
            HeadingNode(level=2, text="Section 1", ...),
            HeadingNode(level=2, text="Section 2", ...)
        ]
    )
]
```

## Tree Traversal

### Depth-First Traversal

```python
def traverse_tree(node: HeadingNode, visitor: Callable):
    """Traverse tree depth-first.

    Args:
        node: Root node
        visitor: Function to call on each node
    """
    visitor(node)
    for child in node.children:
        traverse_tree(child, visitor)
```

**Usage:**

```python
def print_heading(node):
    print(f"{'  ' * (node.level - 1)}- {node.text}")

for root in headings:
    traverse_tree(root, print_heading)
```

### Collect All Headings

```python
def collect_all_headings(headings: List[HeadingNode]) -> List[HeadingNode]:
    """Flatten tree into list of all headings."""
    result = []

    def collect(node):
        result.append(node)
        for child in node.children:
            collect(child)

    for root in headings:
        collect(root)

    return result
```

## Hierarchy Validation

### Check Hierarchy

```python
def validate_hierarchy(headings: List[HeadingNode]) -> List[str]:
    """Validate heading hierarchy rules.

    Returns:
        List of error messages

    Rules:
    1. First heading must be H1
    2. No level skipping (H1 → H3 is invalid)
    3. Proper nesting
    """
    errors = []

    if not headings:
        return errors

    # Check first heading
    first = headings[0]
    if first.level != 1:
        errors.append(f"Line {first.line}: First heading should be H1, found H{first.level}")

    # Check for skips
    def check_node(node, parent_level=0):
        if node.level > parent_level + 1 and parent_level > 0:
            errors.append(
                f"Line {node.line}: Heading level skips from H{parent_level} to H{node.level}"
            )
        for child in node.children:
            check_node(child, node.level)

    for root in headings:
        check_node(root, 0)

    return errors
```

## TOC Generation

### Simple TOC

```python
def generate_toc_simple(headings: List[HeadingNode], max_depth: int = 3) -> str:
    """Generate simple TOC.

    Args:
        headings: Root heading nodes
        max_depth: Maximum depth to include

    Returns:
        TOC markdown
    """
    lines = ["## Table of Contents", ""]

    def add_node(node, depth):
        if depth > max_depth:
            return

        indent = "  " * (depth - 1)
        entry = f"{indent}- [{node.text}](#{node.anchor})"
        lines.append(entry)

        for child in node.children:
            add_node(child, depth + 1)

    for root in headings:
        add_node(root, 1)

    return "\n".join(lines)
```

### Numbered TOC

```python
def generate_toc_numbered(headings: List[HeadingNode], max_depth: int = 3) -> str:
    """Generate numbered TOC.

    Args:
        headings: Root heading nodes
        max_depth: Maximum depth to include

    Returns:
        TOC markdown
    """
    lines = ["## Table of Contents", ""]

    counters = [0] * max_depth

    def add_node(node, depth):
        if depth > max_depth:
            return

        counters[depth - 1] += 1
        # Reset deeper counters
        for i in range(depth, max_depth):
            counters[i] = 0

        number = ".".join(str(c) for c in counters[:depth])
        indent = "  " * (depth - 1)
        entry = f"{indent}{number}. [{node.text}](#{node.anchor})"
        lines.append(entry)

        for child in node.children:
            add_node(child, depth + 1)

    for root in headings:
        add_node(root, 1)

    return "\n".join(lines)
```

## Usage Examples

### Get All Headings

```python
from markdown_formatter.utils.heading_tree import extract_heading_tree, count_all_headings

content = Path("document.md").read_text()
headings = extract_heading_tree(content)

print(f"Found {count_all_headings(headings)} headings")

# Print hierarchy
for root in headings:
    print_tree(root)
```

---

### Validate Hierarchy

```python
from markdown_formatter.utils.heading_tree import extract_heading_tree, validate_hierarchy

content = Path("document.md").read_text()
headings = extract_heading_tree(content)

errors = validate_hierarchy(headings)
for error in errors:
    print(error)
```

---

### Generate TOC

```python
from markdown_formatter.utils.heading_tree import extract_heading_tree
from markdown_formatter.utils.heading_tree import generate_toc_simple

content = Path("document.md").read_text()
headings = extract_heading_tree(content)

toc = generate_toc_simple(headings, max_depth=3)
print(toc)
```

## Performance

### Complexity

- **Extraction:** O(n) where n = content length
- **Tree building:** O(h) where h = number of headings
- **Traversal:** O(h) where h = number of headings

### Optimization

- Single pass extraction
- Efficient stack-based tree building
- Pre-computed anchors

## Testing

### Unit Tests

```python
def test_extract_simple():
    """Test simple heading extraction."""
    content = "# Title\n\n## Subtitle"
    headings = extract_heading_tree(content)

    assert len(headings) == 1
    assert headings[0].text == "Title"
    assert len(headings[0].children) == 1
    assert headings[0].children[0].text == "Subtitle"

def test_anchor_generation():
    """Test anchor generation."""
    tests = [
        ("Hello World", "hello-world"),
        ("API & REST", "api-rest"),
        ("C++ Guide", "c-guide"),
    ]

    for text, expected in tests:
        anchor = generate_anchor(text)
        assert anchor == expected
```

## See Also

- [Heading Rules](../rules/heading.md) - Heading-related rules
- [Data Flow](../architecture/data-flow.md) - How trees are used
- [Code Block Protector](./code-block-protector.md) - Related protection mechanism
