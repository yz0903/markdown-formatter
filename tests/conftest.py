"""
Pytest configuration and fixtures.
"""

import pytest
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules


@pytest.fixture
def engine() -> FormatEngine:
    """Create a FormatEngine with all rules registered."""
    engine = FormatEngine()
    register_all_rules(engine)
    return engine


@pytest.fixture
def sample_content() -> str:
    """Sample markdown content for testing."""
    return """# Introduction

This is a test document.


## Background

Some content here.

- Item 1
* Item 2
+ Item 3


```python
def hello():
    print("Hello  ")
```

More text.


"""
