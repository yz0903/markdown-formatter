# Batch Processing

Guide to batch processing multiple Markdown files.

## Overview

Batch processing allows you to format multiple Markdown files at once, useful for:
- Large documentation sets
- Multiple blog posts
- Recursive directory processing
- CI/CD pipelines

## Command-Line Batch Processing

### Format All Markdown Files

```bash
# Format all .md files in current directory
markdown-formatter format *.md --preset standard

# Format all files recursively
find . -name "*.md" -exec markdown-formatter format {} \;
```

---

### Check Multiple Files

```bash
# Check all files
markdown-formatter format **/*.md --check --preset standard

# Exit on first issue
find . -name "*.md" -exec markdown-formatter format {} --check \; -exit 1
```

---

### Specific Directory

```bash
# Documentation
markdown-formatter format docs/**/*.md --preset documentation

# Blog posts
markdown-formatter format _posts/**/*.md --preset standard

# Papers
markdown-formatter format papers/**/*.md --preset ieee
```

---

### With Output Directory

```bash
# Format to separate directory
for file in docs/**/*.md; do
  output="formatted/$(basename $file)"
  markdown-formatter format "$file" --output "$output"
done
```

---

## Shell Scripts

### Basic Batch Script

```bash
#!/bin/bash
# format-all.sh - Format all Markdown files

set -e

PRESET="standard"
ENGINE="markdown-formatter"

echo "Formatting Markdown files with preset: $PRESET"

# Find and format all .md files
find . -name "*.md" -type f | while read file; do
    echo "Formatting: $file"
    $ENGINE format "$file" --preset "$PRESET"
done

echo "Done!"
```

Usage:

```bash
chmod +x format-all.sh
./format-all.sh
```

---

### Dry Run Script

```bash
#!/bin/bash
# check-all.sh - Check all files without modifying

set -e

PRESET="standard"
HAS_ISSUES=0

find . -name "*.md" -type f | while read file; do
    echo "Checking: $file"
    if ! markdown-formatter format "$file" --check --preset "$PRESET"; then
        echo "❌ Issues found in: $file"
        HAS_ISSUES=1
    fi
done

if [ $HAS_ISSUES -eq 1 ]; then
    echo "❌ Some files have issues"
    exit 1
else
    echo "✅ All files OK"
fi
```

---

### Parallel Processing

```bash
#!/bin/bash
# format-parallel.sh - Format files in parallel

find . -name "*.md" -type f | parallel -j 4 markdown-formatter format {} --preset standard
```

Requires GNU parallel:

```bash
sudo apt-get install parallel  # Debian/Ubuntu
brew install parallel          # macOS
```

---

### Progress Bar

```bash
#!/bin/bash
# format-with-progress.sh

total=$(find . -name "*.md" | wc -l)
current=0

find . -name "*.md" -type f | while read file; do
    current=$((current + 1))
    percent=$((current * 100 / total))
    echo -ne "\rProgress: [$current/$total] ($percent%)"
    markdown-formatter format "$file" --preset standard > /dev/null
done

echo -e "\nDone!"
```

---

## Python Scripts

### Basic Batch Processing

```python
#!/usr/bin/env python3
"""Format all Markdown files in a directory."""

from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

def batch_format(directory: str, preset: str = "standard"):
    """Format all Markdown files in directory."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset(preset)

    count = 0
    for md_file in Path(directory).rglob("*.md"):
        print(f"Formatting: {md_file}")

        content = md_file.read_text(encoding="utf-8")
        result = engine.format(content, **config)

        # Save formatted content
        md_file.write_text(result.formatted, encoding="utf-8")

        if result.lint_results:
            print(f"  ⚠️  {len(result.lint_results)} issues found")

        count += 1

    print(f"\nFormatted {count} files")

if __name__ == "__main__":
    import sys
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    batch_format(directory)
```

Usage:

```bash
python3 batch_format.py docs/
```

---

### Check-Only Mode

```python
#!/usr/bin/env python3
"""Check all Markdown files without modifying."""

from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

def batch_check(directory: str, preset: str = "standard"):
    """Check all Markdown files."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset(preset)

    has_issues = False

    for md_file in Path(directory).rglob("*.md"):
        content = md_file.read_text(encoding="utf-8")
        result = engine.format(content, **config)

        if result.has_changes or result.lint_results:
            print(f"❌ {md_file}")
            if result.has_changes:
                print(f"   Would modify {len(result.changed_lines)} lines")
            for issue in result.lint_results:
                print(f"   Line {issue.line}: {issue.message}")
            has_issues = True

    if not has_issues:
        print("✅ All files OK")
    return has_issues

if __name__ == "__main__":
    import sys
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    sys.exit(1 if batch_check(directory) else 0)
```

---

### Report Generation

```python
#!/usr/bin/env python3
"""Batch format and generate reports."""

import json
from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules
from markdown_formatter.exporters import export_json

def batch_with_reports(directory: str, output_dir: str):
    """Format files and generate individual reports."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset("standard")

    out_dir = Path(output_dir)
    out_dir.mkdir(exist_ok=True)

    for md_file in Path(directory).rglob("*.md"):
        print(f"Processing: {md_file}")

        content = md_file.read_text(encoding="utf-8")
        result = engine.format(content, **config)

        # Save formatted
        md_file.write_text(result.formatted, encoding="utf-8")

        # Generate report
        report_path = out_dir / f"{md_file.stem}.json"
        report_path.write_text(export_json(result), encoding="utf-8")

        print(f"  Report: {report_path}")

if __name__ == "__main__":
    import sys
    batch_with_reports(sys.argv[1], sys.argv[2])
```

---

### Multi-Preset Processing

```python
#!/usr/bin/env python3
"""Apply different presets to different directories."""

from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

PRESET_MAPPING = {
    "docs": "documentation",
    "blog": "standard",
    "papers": "ieee",
}

def batch_with_presets(root_dir: str):
    """Apply presets based on directory name."""
    engine = FormatEngine()
    register_all_rules(engine)

    root = Path(root_dir)

    for preset_dir, preset_name in PRESET_MAPPING.items():
        dir_path = root / preset_dir

        if not dir_path.exists():
            print(f"Skipping {preset_dir}/ (not found)")
            continue

        print(f"\nProcessing {preset_dir}/ with preset: {preset_name}")
        config = get_preset(preset_name)

        for md_file in dir_path.rglob("*.md"):
            print(f"  {md_file.relative_to(root)}")

            content = md_file.read_text(encoding="utf-8")
            result = engine.format(content, **config)
            md_file.write_text(result.formatted, encoding="utf-8")

if __name__ == "__main__":
    import sys
    batch_with_presets(sys.argv[1] if len(sys.argv) > 1 else ".")
```

---

## Advanced Patterns

### Filter by File Pattern

```bash
# Only README files
find . -name "README*.md" -exec markdown-formatter format {} \;

# Only docs (exclude examples)
find docs -name "*.md" ! -path "*/examples/*" -exec markdown-formatter format {} \;
```

---

### Process Changed Files Only

```bash
#!/bin/bash
# Git: Process only changed .md files

CHANGED_FILES=$(git diff --name-only HEAD~1 | grep '\.md$' || true)

if [ -z "$CHANGED_FILES" ]; then
    echo "No Markdown files changed"
    exit 0
fi

echo "Changed files:"
echo "$CHANGED_FILES"

for file in $CHANGED_FILES; do
    echo "Formatting: $file"
    markdown-formatter format "$file" --preset standard
done
```

---

### Incremental Processing

```python
#!/usr/bin/env python3
"""Only process files that need changes."""

from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

def incremental_format(directory: str):
    """Only format files that would change."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset("standard")

    for md_file in Path(directory).rglob("*.md"):
        content = md_file.read_text(encoding="utf-8")
        result = engine.format(content, **config)

        if result.has_changes:
            print(f"Formatting: {md_file} ({len(result.changed_lines)} lines)")
            md_file.write_text(result.formatted, encoding="utf-8")
        else:
            print(f"Skipping: {md_file} (no changes)")

if __name__ == "__main__":
    import sys
    incremental_format(sys.argv[1] if len(sys.argv) > 1 else ".")
```

---

### Stats Collection

```python
#!/usr/bin/env python3
"""Collect statistics across all files."""

from pathlib import Path
from collections import Counter
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

def collect_stats(directory: str):
    """Collect formatting statistics."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset("standard")

    stats = {
        "total_files": 0,
        "files_with_changes": 0,
        "total_changes": 0,
        "rules_applied": Counter(),
        "issues": Counter(),
    }

    for md_file in Path(directory).rglob("*.md"):
        stats["total_files"] += 1

        content = md_file.read_text(encoding="utf-8")
        result = engine.format(content, **config)

        if result.has_changes:
            stats["files_with_changes"] += 1
            stats["total_changes"] += len(result.changed_lines)

        for rule_id in result.applied_rules:
            stats["rules_applied"][rule_id] += 1

        for issue in result.lint_results:
            stats["issues"][issue.rule_id] += 1

    # Print report
    print(f"Total files: {stats['total_files']}")
    print(f"Files with changes: {stats['files_with_changes']}")
    print(f"Total lines changed: {stats['total_changes']}")
    print(f"\nRules applied:")
    for rule, count in stats["rules_applied"].most_common():
        print(f"  {rule}: {count}")
    print(f"\nIssues found:")
    for rule, count in stats["issues"].most_common():
        print(f"  {rule}: {count}")

if __name__ == "__main__":
    import sys
    collect_stats(sys.argv[1] if len(sys.argv) > 1 else ".")
```

---

## Error Handling

### Continue on Error

```bash
#!/bin/bash
# Continue even if some files fail

find . -name "*.md" | while read file; do
    echo "Formatting: $file"
    markdown-formatter format "$file" --preset standard || echo "Failed: $file"
done
```

---

### Log Errors

```python
#!/usr/bin/env python3
"""Log errors to file."""

import logging
from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

logging.basicConfig(
    filename="batch_format.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def batch_with_logging(directory: str):
    """Format with error logging."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset("standard")

    for md_file in Path(directory).rglob("*.md"):
        try:
            logging.info(f"Processing: {md_file}")
            content = md_file.read_text(encoding="utf-8")
            result = engine.format(content, **config)
            md_file.write_text(result.formatted, encoding="utf-8")

            if result.lint_results:
                logging.warning(f"{md_file}: {len(result.lint_results)} issues")

        except Exception as e:
            logging.error(f"{md_file}: {e}")

if __name__ == "__main__":
    import sys
    batch_with_logging(sys.argv[1] if len(sys.argv) > 1 else ".")
```

---

## Performance Tips

### Limit File Size

```python
MAX_SIZE = 1024 * 1024  # 1MB

for md_file in Path(".").rglob("*.md"):
    if md_file.stat().st_size > MAX_SIZE:
        print(f"Skipping large file: {md_file}")
        continue
    # Process...
```

---

### Memory Efficient

```python
from pathlib import Path

def process_large_file(file_path: Path):
    """Process file without keeping all in memory."""
    engine = FormatEngine()
    register_all_rules(engine)

    # Read
    content = file_path.read_text(encoding="utf-8")

    # Process
    result = engine.format(content, **get_preset("standard"))

    # Write (don't keep both)
    file_path.write_text(result.formatted, encoding="utf-8")
    del content
    del result
```

---

## See Also

- [CLI Reference](../api/cli.md) - Command-line usage
- [Python API](../api/core.md) - Python interface
- [Technical Documentation](./technical-docs.md) - Documentation workflow
