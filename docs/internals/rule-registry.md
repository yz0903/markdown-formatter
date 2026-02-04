# Rule Registry

Internal implementation of rule registration and management.

## Overview

The rule registry manages rule registration, lookup, and execution order for the FormatEngine.

## Location

```python
# markdown_formatter/core/registry.py (conceptual)
# Actually implemented in FormatEngine
```

## Architecture

```mermaid
graph LR
    A[FormatEngine] --> B[Rule Registry]
    B --> C[Rule Storage]
    B --> D[Rule Lookup]
    B --> E[Execution Order]
```

## Data Structure

### Rule Storage

```python
class FormatEngine:
    def __init__(self):
        self._rules: Dict[str, BaseRule] = {}  # rule_id -> rule instance
```

**Design choices:**
- **Dictionary for O(1) lookup**
- **Rule ID as unique key**
- **Instance storage (not classes)**

## Registration

### register()

Register a single rule.

```python
def register(self, rule: BaseRule) -> None:
    """Register a rule instance.

    Args:
        rule: Rule instance to register

    Raises:
        ValueError: If rule ID already registered
    """
    if rule.id in self._rules:
        raise ValueError(f"Rule {rule.id} already registered")

    self._rules[rule.id] = rule
```

**Usage:**

```python
engine = FormatEngine()
engine.register(TrailingSpacesRule())
```

---

### register_all()

Register multiple rules at once.

```python
def register_all(self, rules: List[BaseRule]) -> None:
    """Register multiple rules.

    Args:
        rules: List of rule instances

    Raises:
        ValueError: If any rule ID already registered
    """
    for rule in rules:
        self.register(rule)
```

**Usage:**

```python
from markdown_formatter.rules.whitespace import whitespace_rules

engine = FormatEngine()
engine.register_all(whitespace_rules)
```

## Lookup

### get_rule()

Get rule by ID.

```python
def get_rule(self, rule_id: str) -> Optional[BaseRule]:
    """Get rule by ID.

    Args:
        rule_id: Rule identifier

    Returns:
        Rule instance or None if not found
    """
    return self._rules.get(rule_id)
```

**Usage:**

```python
rule = engine.get_rule("trailing-spaces")
if rule:
    print(rule.name)
```

---

### get_rules()

Get all registered rules.

```python
def get_rules(self) -> List[BaseRule]:
    """Get all registered rules.

    Returns:
        List of all rule instances
    """
    return list(self._rules.values())
```

---

### get_rules_by_category()

Get rules filtered by category.

```python
def get_rules_by_category(self, category: RuleCategory) -> List[BaseRule]:
    """Get all rules in a category.

    Args:
        category: RuleCategory enum

    Returns:
        List of rules in the category
    """
    return [
        rule for rule in self._rules.values()
        if rule.category == category
    ]
```

**Usage:**

```python
from markdown_formatter.core.models import RuleCategory

heading_rules = engine.get_rules_by_category(RuleCategory.HEADING)
for rule in heading_rules:
    print(f"{rule.id}: {rule.name}")
```

## Execution Order

### Defined Order

Rules must execute in specific order for correctness:

```python
# Execution order for fix rules
EXECUTION_ORDER = [
    "code-fence-style",       # 1: Normalize first
    "code-fence-spacing",      # 2: Add spacing
    "trailing-spaces",         # 3: Clean line endings
    "heading-space",           # 4: Fix headings
    "heading-blank-lines",     # 5: Add heading spacing
    "list-marker-style",       # 6: Normalize lists
    "list-indent",             # 7: Fix indentation
    "blockquote-space",        # 8: Fix blockquotes
    "consecutive-blanks",      # 9: Normalize blanks
    "eof-newline",             # 10: Ensure file ending
]
```

### Why Order Matters

```markdown
# Without proper order:
```python           # Might have inconsistent style
code = test        # Trailing spaces not removed
#Title             # Missing space

# With proper order:
```python           # Normalized first
code = test
# Title             # Spaces removed
```

### Get Rules in Order

```python
def get_ordered_rules(self, enabled: List[str] = None) -> List[BaseRule]:
    """Get rules in execution order.

    Args:
        enabled: Optional list of rule IDs to filter by

    Returns:
        List of rules in execution order
    """
    rules = []
    for rule_id in EXECUTION_ORDER:
        if enabled and rule_id not in enabled:
            continue
        rule = self.get_rule(rule_id)
        if rule:
            rules.append(rule)
    return rules
```

## Rule Validation

### Unique IDs

Each rule must have a unique ID:

```python
def register(self, rule: BaseRule) -> None:
    if rule.id in self._rules:
        raise ValueError(
            f"Rule {rule.id} already registered. "
            f"Each rule must have a unique ID."
        )
    self._rules[rule.id] = rule
```

### Category Validation

Rules must have valid categories:

```python
class BaseRule:
    def __init__(self, rule_id, name, description, category, enabled):
        if not isinstance(category, RuleCategory):
            raise ValueError(f"Invalid category: {category}")
        # ...
```

## Rule Dependencies

### Implied Dependencies

Some rules depend on others executing first:

```python
# heading-toc depends on heading-space and heading-blank-lines
# It assumes headings are properly formatted before tree building
```

### Execution in Engine

```python
def format(self, content: str, **options) -> FormatResult:
    """Format content respecting execution order."""
    enabled_rules = options.get("enabled_rules", [])

    # Get rules in correct order
    ordered_rules = self.get_ordered_rules(enabled_rules)

    current_content = content
    changed_lines = set()

    # Execute in order
    for rule in ordered_rules:
        before = current_content
        current_content = rule.fix(current_content, RuleOptions(**options))

        # Track changes
        new_changes = _compute_changed_lines(before, current_content)
        if new_changes:
            changed_lines.update(new_changes)

    # ... lint phase ...
```

## Rule Metadata

### Accessing Metadata

```python
def get_rule_info(self, rule_id: str) -> Optional[Dict]:
    """Get detailed rule information.

    Returns:
        Dict with rule metadata or None
    """
    rule = self.get_rule(rule_id)
    if not rule:
        return None

    return {
        "id": rule.id,
        "name": rule.name,
        "description": rule.description,
        "category": rule.category.value,
        "enabled": rule.enabled,
        "type": "fix" if rule.enabled else "check",
    }
```

**Usage:**

```python
info = engine.get_rule_info("trailing-spaces")
print(info)
# {
#     'id': 'trailing-spaces',
#     'name': 'Trailing Spaces',
#     'description': 'Remove trailing spaces from lines',
#     'category': 'whitespace',
#     'enabled': True,
#     'type': 'fix'
# }
```

## Bulk Operations

### Enable/Disable Rules

```python
def set_rules_enabled(self, rule_ids: List[str], enabled: bool):
    """Enable or disable rules.

    Args:
        rule_ids: List of rule IDs
        enabled: Whether to enable or disable
    """
    for rule_id in rule_ids:
        rule = self.get_rule(rule_id)
        if rule:
            rule.enabled = enabled
```

---

### Batch Register

```python
def register_category(self, category: RuleCategory):
    """Register all rules from a category module.

    Args:
        category: RuleCategory enum

    Example:
        engine.register_category(RuleCategory.WHITESPACE)
        # Registers all whitespace rules
    """
    if category == RuleCategory.WHITESPACE:
        from markdown_formatter.rules.whitespace import whitespace_rules
        self.register_all(whitespace_rules)
    # ... other categories
```

## Rule Discovery

### List All Available Rules

```python
def list_available_rules() -> Dict[str, List[str]]:
    """List all rules that can be registered.

    Returns:
        Dict mapping category to list of rule IDs
    """
    from markdown_formatter.rules import (
        academic, blockquote, code, heading,
        list as list_rules, whitespace, writing
    )

    return {
        "whitespace": [r.id for r in whitespace.whitespace_rules],
        "heading": [r.id for r in heading.heading_rules],
        "list": [r.id for r in list_rules.list_rules],
        "blockquote": [r.id for r in blockquote.blockquote_rules],
        "code": [r.id for r in code.code_rules],
        "writing": [r.id for r in writing.writing_rules],
        "academic": [r.id for r in academic.academic_rules],
    }
```

## Thread Safety

### Current Implementation

**Not thread-safe.** FormatEngine instances should not be shared across threads.

### Future Enhancement

```python
class ThreadSafeFormatEngine:
    """Thread-safe engine with locking."""

    def __init__(self):
        self._engine = FormatEngine()
        self._lock = threading.RLock()

    def format(self, content: str, **options):
        with self._lock:
            return self._engine.format(content, **options)
```

## Performance

### Lookup Complexity

- **get_rule()**: O(1) - Dictionary lookup
- **get_rules()**: O(n) - Collect all values
- **get_rules_by_category()**: O(n) - Filter all rules

### Memory Usage

```python
# Minimal overhead per rule
Rule(~200 bytes) × 25 rules = ~5 KB
# Plus dict overhead: ~10 KB total

# Negligible for typical usage
```

## Testing

### Test Registration

```python
def test_registration():
    """Test rule registration."""
    engine = FormatEngine()

    # Register rule
    rule = TrailingSpacesRule()
    engine.register(rule)

    # Verify
    assert engine.get_rule("trailing-spaces") is rule
    assert len(engine.get_rules()) == 1

def test_duplicate_registration():
    """Test that duplicate registration raises error."""
    engine = FormatEngine()
    rule = TrailingSpacesRule()

    engine.register(rule)

    with pytest.raises(ValueError):
        engine.register(rule)  # Same ID

def test_get_by_category():
    """Test category filtering."""
    engine = FormatEngine()
    register_all_rules(engine)

    heading_rules = engine.get_rules_by_category(RuleCategory.HEADING)

    assert all(r.category == RuleCategory.HEADING for r in heading_rules)
    assert len(heading_rules) == 4  # H1, H2, H3, H4
```

## See Also

- [Engine](../architecture/engine.md) - Engine implementation
- [Rule System](../architecture/rule-system.md) - Rule design
- [Rules API](../api/rules.md) - Rules reference
