"""
Tests for unwrapped code detection rule.
"""

import pytest
from markdown_formatter.rules.code import UnwrappedCodeRule


class TestUnwrappedCodeRule:
    """Tests for UnwrappedCodeRule."""

    def test_unwrapped_pip_command(self) -> None:
        """Test that UnwrappedCodeRule detects unwrapped pip commands."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """# 安装

pip install markdown-formatter
"""
        results = rule.lint(content, Options())

        assert len(results) == 1
        assert results[0].rule_id == "unwrapped-code"
        assert results[0].line == 3

    def test_wrapped_code(self) -> None:
        """Test that UnwrappedCodeRule ignores properly wrapped code."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """# 安装

```bash
pip install markdown-formatter
```
"""
        results = rule.lint(content, Options())

        assert len(results) == 0

    def test_python_import_detection(self) -> None:
        """Test that UnwrappedCodeRule detects Python import statements."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """import os
import sys
from pathlib import Path
"""
        results = rule.lint(content, Options())

        assert len(results) == 3

    def test_python_function_definition(self) -> None:
        """Test that UnwrappedCodeRule detects Python function definitions."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """def hello_world():
    print("Hello, World!")
"""
        results = rule.lint(content, Options())

        assert len(results) == 1
        assert results[0].line == 1

    def test_python_class_definition(self) -> None:
        """Test that UnwrappedCodeRule detects Python class definitions."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """class MyClass:
    pass
"""
        results = rule.lint(content, Options())

        assert len(results) == 1
        assert results[0].line == 1

    def test_python_control_flow(self) -> None:
        """Test that UnwrappedCodeRule detects Python control flow statements."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """for i in range(10):
    print(i)
"""
        results = rule.lint(content, Options())

        assert len(results) == 1
        assert results[0].line == 1

    def test_javascript_const_declaration(self) -> None:
        """Test that UnwrappedCodeRule detects JavaScript const declarations."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """const x = 10;
let y = 20;
var z = 30;
"""
        results = rule.lint(content, Options())

        assert len(results) == 3

    def test_shell_commands(self) -> None:
        """Test that UnwrappedCodeRule detects various shell commands."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """git status
npm install
cargo build
docker run hello-world
"""
        results = rule.lint(content, Options())

        assert len(results) == 4

    def test_ignores_markdown_headings(self) -> None:
        """Test that UnwrappedCodeRule ignores Markdown headings."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """# import
## def
### class
"""
        results = rule.lint(content, Options())

        # Headings starting with # should be ignored
        assert len(results) == 0

    def test_ignores_list_items(self) -> None:
        """Test that UnwrappedCodeRule ignores code in properly indented list items."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """- Use the following command:
  pip install package

* Another item:
  npm install package
"""
        results = rule.lint(content, Options())

        # List items with proper indentation should be ignored
        assert len(results) == 0

    def test_ignores_html_tags(self) -> None:
        """Test that UnwrappedCodeRule ignores HTML tags."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """<div class="container">
<p>This is a paragraph</p>
</div>
"""
        results = rule.lint(content, Options())

        # HTML tags should be ignored
        assert len(results) == 0

    def test_ignores_empty_lines(self) -> None:
        """Test that UnwrappedCodeRule ignores empty lines."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """


import os

"""
        results = rule.lint(content, Options())

        # Empty lines should be ignored, only import should be detected
        assert len(results) == 1
        assert results[0].line == 4

    def test_changed_lines_filter(self) -> None:
        """Test that UnwrappedCodeRule respects changed_lines filter."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """import os
import sys
def main():
    pass
"""
        results = rule.lint(content, Options(), changed_lines=[1, 3])

        # Should only return results for lines 1 and 3
        assert len(results) == 2
        assert all(r.line in [1, 3] for r in results)

    def test_code_fence_detection(self) -> None:
        """Test that UnwrappedCodeRule properly tracks code blocks."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """# Before code block

This is normal text with import keyword.

```python
import os
def function():
    pass
```

This is more text with def keyword.

import sys

```bash
pip install package
```

npm install another-package
"""
        results = rule.lint(content, Options())

        # Should detect:
        # - Line 13 (import sys after first code block)
        # - Line 19 (npm install at start of line after second code block)
        # Lines inside code blocks should be ignored
        # Line 3 "This is normal text with import keyword" is NOT code (import in sentence)
        # Line 11 "This is more text with def keyword" is NOT code (def in sentence)
        assert len(results) == 2
        assert results[0].line == 13
        assert results[1].line == 19

    def test_tilde_fence_detection(self) -> None:
        """Test that UnwrappedCodeRule handles tilde code fences."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """~~~python
import os
~~~

import sys
"""
        results = rule.lint(content, Options())

        # Only import sys should be detected (inside tilde fence should be ignored)
        assert len(results) == 1
        assert results[0].line == 5

    def test_markdown_formatter_tool(self) -> None:
        """Test that UnwrappedCodeRule detects markdown-formatter command."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """To format your markdown:

markdown-formatter format file.md
"""
        results = rule.lint(content, Options())

        assert len(results) == 1
        assert results[0].line == 3

    def test_rust_code_detection(self) -> None:
        """Test that UnwrappedCodeRule detects Rust code."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """fn main() {
    let x = 10;
    use std::collections;
}
"""
        results = rule.lint(content, Options())

        assert len(results) == 3

    def test_java_code_detection(self) -> None:
        """Test that UnwrappedCodeRule detects Java code."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """public class Main {
    private static final int x = 10;
}
"""
        results = rule.lint(content, Options())

        assert len(results) == 2

    def test_go_code_detection(self) -> None:
        """Test that UnwrappedCodeRule detects Go code."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """func main() {
    var x int
}
"""
        results = rule.lint(content, Options())

        assert len(results) == 2

    def test_c_code_detection(self) -> None:
        """Test that UnwrappedCodeRule detects C/C++ code."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """#include <stdio.h>
int main() {
    return 0;
}
"""
        results = rule.lint(content, Options())

        assert len(results) == 2

    def test_multiple_code_blocks(self) -> None:
        """Test that UnwrappedCodeRule handles multiple code blocks correctly."""
        rule = UnwrappedCodeRule()

        class Options:
            pass

        content = """import os  # Should be detected

```python
import sys  # Should be ignored
```

def foo():  # Should be detected
    pass

```bash
pip install package  # Should be ignored
```

class Bar:  # Should be detected
    pass
"""
        results = rule.lint(content, Options())

        # Should detect lines 1, 7, and 14 (not 15)
        # Line 1: import os
        # Line 7: def foo()
        # Line 14: class Bar: (not 15 as pass is on line 15)
        assert len(results) == 3
        assert results[0].line == 1
        assert results[1].line == 7
        assert results[2].line == 14
