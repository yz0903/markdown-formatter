# Data Flow and Execution

## Overview

This document describes the complete data flow from input Markdown to formatted output, including all intermediate processing steps.

## Complete Flow Diagram

```mermaid
flowchart TD
    A[Input Markdown] --> B[Parse Content]
    B --> C[Code Block Detection]
    C --> D{Found Code Blocks?}
    D -->|Yes| E[Extract Code Blocks]
    D -->|No| F[Continue]
    E --> G[Replace with Placeholders]
    F --> G

    G --> H[Apply Rules in Order]
    H --> I{Rule 1: code-fence-style}
    I --> J[Normalize Fence Styles]
    J --> K{Rule 2: code-fence-spacing}
    K --> L[Add Spacing]
    L --> M{Rule 3: trailing-spaces}
    M --> N[Remove Trailing Spaces]
    N --> O{...Continue...}
    O --> P{Rule N-1: heading-toc}
    P --> Q[Generate TOC]

    Q --> R{Rule N: lint checks}
    R --> S[Collect Lint Results]
    S --> T[Restore Code Blocks]
    T --> U[Final Markdown]

    U --> V[Create FormatResult]
    V --> W[Output]

    style A fill:#e3f2fd
    style G fill:#fff3e0
    style H fill:#e8f5e9
    style T fill:#fce4ec
    style U fill:#f3e5f5
```

## Detailed Flow

### Phase 1: Input Processing

```python
def process_input(raw_content: str, engine: FormatEngine, config: dict) -> dict:
    """Phase 1: Prepare content for processing."""

    # 1. Store original
    original = raw_content

    # 2. Detect and protect code blocks
    from markdown_formatter.utils.code_block import CodeBlockProtector

    protector = CodeBlockProtector()
    protected_content, code_blocks = protector.protect(raw_content)

    return {
        "original": original,
        "protected": protected_content,
        "blocks": code_blocks,
        "config": config
    }
```

### Phase 2: Rule Execution

```python
def execute_rules(protected_content: str, engine: FormatEngine, config: dict) -> dict:
    """Phase 2: Execute all rules in order."""

    # Get enabled rules
    enabled_rule_ids = config["enabled_rules"]
    rules_to_run = [r for r in engine.get_rules() if r.id in enabled_rule_ids]

    # Sort by execution order
    execution_order = [
        "code-fence-style",
        "code-fence-spacing",
        "trailing-spaces",
        "heading-space",
        "heading-blank-lines",
        "list-marker-style",
        "list-indent",
        "blockquote-space",
        "consecutive-blanks",
        "eof-newline",
    ]

    # Execute fix rules
    current_content = protected_content
    changed_lines = set()

    for rule_id in execution_order:
        rule = engine.get_rule(rule_id)
        if rule and rule_id in enabled_rule_ids:
            before = current_content
            current_content = rule.fix(current_content, RuleOptions(**config))

            # Track changed lines
            for i, (b_line, a_line) in enumerate(zip(before.split('\n'), current_content.split('\n'))):
                if b_line != a_line:
                    changed_lines.add(i + 1)

    return {
        "content": current_content,
        "changed_lines": changed_lines
    }
```

### Phase 3: Lint Phase

```python
def execute_lints(content: str, engine: FormatEngine, config: dict, changed_lines: set) -> list:
    """Phase 3: Execute all lint checks."""

    enabled_rule_ids = config["enabled_rules"]
    all_lint_results = []

    # Run lint on all rules (not just fix rules)
    for rule in engine.get_rules():
        if rule.id in enabled_rule_ids:
            issues = rule.lint(
                content,
                RuleOptions(**config),
                changed_lines
            )
            all_lint_results.extend(issues)

    return all_lint_results
```

### Phase 4: Restore Code Blocks

```python
def restore_content(protected_content: str, code_blocks: list) -> str:
    """Phase 4: Restore code blocks from placeholders."""

    from markdown_formatter.utils.code_block import CodeBlockProtector

    protector = CodeBlockProtector()
    return protector.restore(protected_content, code_blocks)
```

### Phase 5: Create Result

```python
from markdown_formatter.core.models import FormatResult

def create_result(original: str, formatted: str,
                  applied_rules: list, changed_lines: set,
                  lint_results: list) -> FormatResult:
    """Phase 5: Create result object."""

    return FormatResult(
        original=original,
        formatted=formatted,
        applied_rules=applied_rules,
        changed_lines=changed_lines,
        lint_results=lint_results,
        has_changes=len(changed_lines) > 0
    )
```

## Complete Pipeline

```python
def format_pipeline(content: str, engine: FormatEngine, config: dict) -> FormatResult:
    """Complete formatting pipeline."""

    # Phase 1: Prepare
    original = content
    protected, blocks = protect_code_blocks(content)

    # Phase 2: Fix rules
    content = protected
    changed_lines = set()

    for rule_id in get_execution_order():
        rule = engine.get_rule(rule_id)
        if rule and rule_id in config["enabled_rules"]:
            content = rule.fix(content, RuleOptions(**config))
            # Track changes...

    # Phase 3: Lint
    lint_results = []
    for rule in engine.get_rules():
        if rule.id in config["enabled_rules"]:
            issues = rule.lint(content, RuleOptions(**config), changed_lines)
            lint_results.extend(issues)

    # Phase 4: Restore
    formatted = restore_code_blocks(content, blocks)

    # Phase 5: Result
    return FormatResult(
        original=original,
        formatted=formatted,
        applied_rules=config["enabled_rules"],
        changed_lines=changed_lines,
        lint_results=lint_results,
        has_changes=bool(changed_lines)
    )
```

## Execution Order

```python
# Rules must execute in this specific order

EXECUTION_ORDER = {
    # Priority 1: Code fence normalization (must be first)
    "code-fence-style": {
        "priority": 1,
        "reason": "Normalize before other processing"
    },

    # Priority 2: Code fence spacing
    "code-fence-spacing": {
        "priority": 2,
        "reason": "Add spacing after normalization"
    },

    # Priority 3-4: Basic whitespace
    "trailing-spaces": {"priority": 3},
    "heading-space": {"priority": 4},

    # Priority 5-6: Structure
    "heading-blank-lines": {"priority": 5},
    "list-marker-style": {"priority": 6},

    # Priority 7-9: More structure
    "list-indent": {"priority": 7},
    "blockquote-space": {"priority": 8},
    "consecutive-blanks": {"priority": 9},

    # Priority 10: File ending
    "eof-newline": {"priority": 10},
}
```

## Data Structures

### Code Block Storage

```python
@dataclass
class CodeBlock:
    """Represents a protected code block."""
    index: int                    # Sequential index
    start: int                   # Start position in content
    end: int                     # End position in content
    marker: str                   # ``` or ~~~
    info: str                     # Language spec (if any)
    content: str                  # Original code content
    placeholder: str              # Placeholder string

# Example
block = CodeBlock(
    index=0,
    start=42,
    end=156,
    marker="```",
    info="python",
    content="def hello():\n    pass\n```",
    placeholder="__CODE_BLOCK_0__"
)
```

### Lint Result

```python
@dataclass
class LintResult:
    """Result from a lint check."""
    id: str                      # Unique result ID
    rule_id: str                 # Rule that generated this
    message: str                 # Human-readable message
    line: int                    # Line number (1-based)
    lines: List[int]              # Related lines
    severity: LintSeverity       # INFO, WARNING, ERROR
    fixable: bool                # Can be auto-fixed

# Example
LintResult(
    id="result-001",
    rule_id="long-paragraph",
    message="Paragraph too long (850 chars, max: 800)",
    line=42,
    lines=[42],
    severity=LintSeverity.WARNING,
    fixable=False
)
```

## Edge Cases

### Empty Content

```python
# Empty input
result = engine.format("")

# Result:
# - original: ""
# - formatted: "\n"  # Just newline (eof-newline rule)
# - has_changes: True
# - applied_rules: ["eof-newline"]
```

### No Code Blocks

```python
# Content without code blocks
content = "# Title\n\nText"

# Protection is no-op
protected, blocks = protector.protect(content)
# blocks = []
protected == content  # No change
```

### Only Code Blocks

```python
# Content that's only code blocks
content = "```python\npass\n```"

# After processing:
# - Protected: same
# - Rules: none apply (code block protected)
# - Result: no changes
```

### Code Blocks at Boundaries

```python
# Code block at start
content = "```python\nx = 1\n```\nText"

# After protection:
# Protected: "__CODE_BLOCK_0__\nText"
# (No blank line issues)
```

## Performance Considerations

### Single Pass Efficiency

```python
# Efficient: Single pass through all rules
content = "..."
for rule in rules:
    content = rule.fix(content)  # Each rule sees previous output

# Not efficient: Multiple passes
for rule in rules:
    fresh_content = original
    result = rule.fix(fresh_content)  # Re-parses each time
```

### Memory Management

```python
# For very large files

# Don't keep multiple copies
def format_large_file(file_path: Path):
    # Read once
    content = file_path.read_text(encoding="utf-8")

    # Process in-place (when possible)
    result = engine.format(content)

    # Write back
    file_path.write_text(result.formatted, encoding="utf-8")

    # Don't keep both original and formatted in memory
```

## See Also

- [Overview](overview.md) - Architecture overview
- [Engine](engine.md) - Engine details
- [Rule System](rule-system.md) - Rules
