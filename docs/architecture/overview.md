# Architecture Overview

## System Architecture

```mermaid
graph TB
    subgraph "Input"
        A[Markdown Content]
    end

    subgraph "Core Engine"
        B[FormatEngine]
        C[Rule Registry]
        D[Rule Executor]
        E[Code Block Protector]
    end

    subgraph "Rules"
        F[Auto-fix Rules]
        G[Check Rules]
    end

    subgraph "Output"
        H[Formatted Content]
        I[Lint Results]
        J[Export Formats]
    end

    A --> B
    B --> C
    C --> D
    D --> E
    D --> F
    D --> G
    F --> H
    G --> I
    H --> J
```

## Core Components

### 1. FormatEngine

The main orchestrator that coordinates the formatting process:

```python
class FormatEngine:
    def __init__(self):
        self._rules = []
        self._default_options = RuleOptions()

    def register(self, rule: BaseRule):
        """Register a single rule."""

    def register_all(self, rules: List[BaseRule]):
        """Register multiple rules."""

    def format(self, content: str, **options) -> FormatResult:
        """Format Markdown content."""
```

### 2. Rule Registry

Manages rule registration and retrieval:

```python
class RuleRegistry:
    def __init__(self):
        self._rules = {}
        self._by_category = {}

    def register(self, rule: BaseRule):
        """Register a rule."""

    def get(self, rule_id: str) -> BaseRule:
        """Get rule by ID."""

    def get_by_category(self, category: RuleCategory) -> List[BaseRule]:
        """Get all rules in a category."""
```

### 3. Rule Executor

Executes rules in the correct order:

```python
class RuleExecutor:
    def __init__(self):
        self._execution_order = [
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
            # ... check rules last
        ]

    def execute(self, content: str, rules: List[BaseRule], options: RuleOptions):
        """Execute rules in order."""
```

### 4. Code Block Protector

Protects code blocks from modification:

```python
class CodeBlockProtector:
    def protect(self, content: str) -> Tuple[str, List[CodeBlock]]:
        """Replace code blocks with placeholders."""

    def restore(self, content: str, blocks: List[CodeBlock]) -> str:
        """Restore code blocks from placeholders."""
```

## Data Flow

```mermaid
sequenceDiagram
    participant User
    participant Engine
    participant Protector
    participant Rules
    participant Result

    User->>Engine: format(content, **options)
    Engine->>Protector: protect(content)
    Protector-->>Engine: protected_content, blocks

    loop For each rule
        Engine->>Rules: execute(content, options)
        Rules-->>Engine: modified_content
    end

    Engine->>Protector: restore(content, blocks)
    Protector-->>Engine: final_content
    Engine->>Result: create_result()
    Result-->>User: FormatResult
```

## Rule Categories

```mermaid
graph LR
    subgraph "Rules"
        A[WHITESPACE]
        B[HEADING]
        C[LIST]
        D[BLOCKQUOTE]
        E[CODE]
        F[WRITING]
        G[ACADEMIC]
    end

    A --> A1[trailing-spaces]
    A --> A2[eof-newline]
    A --> A3[consecutive-blanks]

    B --> B1[heading-space]
    B --> B2[heading-blank-lines]
    B --> B3[heading-hierarchy]
    B --> B4[heading-toc]

    C --> C1[list-marker-style]
    C --> C2[list-indent]

    D --> D1[blockquote-space]

    E --> E1[code-fence-style]
    E --> E2[code-fence-spacing]
    E --> E3[unwrapped-code]

    F --> F1[heading-depth]
    F --> F2[long-paragraph]
    F --> F3[english-spelling]
    F --> F4[chinese-spelling]

    G --> G1[heading-numbering]
    G --> G2[figure-caption-format]
    G --> G3[citation-format]
    G --> G4[reference-list-format]
```

## Design Principles

### 1. Modularity

Each rule is independent and self-contained:

```python
class BaseRule:
    id: str
    name: str
    description: str
    category: RuleCategory

    def fix(self, content: str, options: RuleOptions) -> str:
        """Auto-fix issues."""
        raise NotImplementedError

    def lint(self, content: str, options: RuleOptions,
             changed_lines: Set[int]) -> List[LintResult]:
        """Check for issues."""
        return []
```

### 2. Composability

Rules can be combined in any configuration:

```python
# Custom configuration
engine = FormatEngine()
engine.register_all([
    TrailingSpacesRule(),
    HeadingSpaceRule(),
    ListMarkerStyleRule()
])
```

### 3. Extensibility

Easy to add custom rules:

```python
class MyCustomRule(BaseRule):
    id = "my-custom-rule"
    name = "My Custom Rule"
    description = "Does something custom"
    category = RuleCategory.WHITESPACE

    def fix(self, content: str, options: RuleOptions) -> str:
        # Implementation
        return content

engine.register(MyCustomRule())
```

### 4. Testability

Each rule can be tested independently:

```python
def test_trailing_spaces():
    rule = TrailingSpacesRule()
    input = "Line 1  \nLine 2\n"
    expected = "Line 1\nLine 2\n"
    result = rule.fix(input, RuleOptions())
    assert result == expected
```

## Preset System

Presets are pre-configured rule sets:

```python
PRESETS = {
    "standard": {
        "enabled_rules": [
            "trailing-spaces",
            "eof-newline",
            # ...
        ],
        "toc_min_headings": 3,
        "list_marker": "-"
    },
    # ...
}
```

## Performance Considerations

1. **Rule Execution Order**: Rules execute in optimized order
2. **Single Pass**: Content is processed once per rule
3. **Code Protection**: Code blocks are protected, not processed
4. **Lazy Evaluation**: Check rules only evaluate changed lines

## See Also

- [Engine Details](engine.md)
- [Rule System](rule-system.md)
- [Preset System](preset-system.md)
- [Data Flow](data-flow.md)
