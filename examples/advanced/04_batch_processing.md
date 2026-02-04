---
scenario: batch-processing
difficulty: advanced
tags: [advanced, batch, automation]
---

# Advanced Usage: Batch Processing

## Overview

Process multiple Markdown files efficiently with parallel execution and progress tracking.

## Basic Batch Processing

```python
from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

def batch_format(directory: Path, pattern: str = "*.md", preset: str = "standard"):
    """Format all matching files in directory."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset(preset)

    results = {}

    for md_file in directory.rglob(pattern):
        print(f"Processing: {md_file}")

        try:
            content = md_file.read_text(encoding="utf-8")
            result = engine.format(content, **config)

            if result.has_changes:
                md_file.write_text(result.formatted, encoding="utf-8")
                print(f"  ✅ Formatted: {len(result.changed_lines)} lines changed")
            else:
                print(f"  ✓ Already formatted")

            results[md_file] = result

        except Exception as e:
            print(f"  ❌ Error: {e}")
            results[md_file] = None

    return results

# Usage
results = batch_format(Path("docs"))
```

## Parallel Processing

### Using multiprocessing

```python
from pathlib import Path
from multiprocessing import Pool, cpu_count
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset

def process_file(args):
    """Process a single file."""
    file_path, preset = args

    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset(preset)

    try:
        content = file_path.read_text(encoding="utf-8")
        result = engine.format(content, **config)

        if result.has_changes:
            file_path.write_text(result.formatted, encoding="utf-8")

        return {
            "file": str(file_path),
            "success": True,
            "changed": result.has_changes,
            "lines_changed": len(result.changed_lines),
            "issues": len(result.lint_results)
        }
    except Exception as e:
        return {
            "file": str(file_path),
            "success": False,
            "error": str(e)
        }

def batch_format_parallel(directory: Path, preset: str = "standard", workers: int = None):
    """Format files in parallel."""
    if workers is None:
        workers = max(1, cpu_count() - 1)

    md_files = list(directory.rglob("*.md"))
    args_list = [(f, preset) for f in md_files]

    print(f"Processing {len(md_files)} files with {workers} workers...")

    with Pool(workers) as pool:
        results = pool.map(process_file, args_list)

    # Print summary
    success = sum(1 for r in results if r["success"])
    failed = len(results) - success
    changed = sum(1 for r in results if r.get("changed", False))

    print(f"\nSummary:")
    print(f"  Total: {len(results)}")
    print(f"  Success: {success}")
    print(f"  Failed: {failed}")
    print(f"  Changed: {changed}")

    return results

# Usage
results = batch_format_parallel(Path("docs"))
```

### Using concurrent.futures

```python
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import register_all_rules, get_preset
from tqdm import tqdm  # pip install tqdm

def batch_format_with_progress(
    directory: Path,
    preset: str = "standard",
    max_workers: int = 4
):
    """Format with progress bar."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset(preset)

    md_files = list(directory.rglob("*.md"))

    results = {}

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all tasks
        future_to_file = {}
        for md_file in md_files:
            future = executor.submit(
                process_single_file,
                md_file,
                engine,
                config
            )
            future_to_file[future] = md_file

        # Process with progress bar
        with tqdm(total=len(md_files), desc="Formatting") as pbar:
            for future in as_completed(future_to_file):
                md_file = future_to_file[future]
                try:
                    result = future.result()
                    results[md_file] = result
                    if result["changed"]:
                        pbar.set_postfix(f"✅ {md_file.name}")
                    else:
                        pbar.set_postfix(f"✓ {md_file.name}")
                except Exception as e:
                    pbar.write(f"❌ Error processing {md_file}: {e}")
                pbar.update(1)

    return results

def process_single_file(file_path, engine, config):
    """Process one file (for thread pool)."""
    content = file_path.read_text(encoding="utf-8")
    result = engine.format(content, **config)

    if result.has_changes:
        file_path.write_text(result.formatted, encoding="utf-8")

    return {
        "changed": result.has_changes,
        "lines_changed": len(result.changed_lines),
        "issues": len(result.lint_results)
    }

# Usage
results = batch_format_with_progress(Path("docs"))
```

## Filter and Select

### By File Pattern

```python
def batch_format_specific(directory: Path):
    """Format specific file types."""

    # Only README files
    for readme in directory.rglob("README.md"):
        print(f"Formatting README: {readme}")

    # Only documentation (exclude examples)
    for doc in directory.rglob("*.md"):
        if "examples" not in str(doc):
            print(f"Formatting: {doc}")

    # Only in specific paths
    for guide in directory.glob("guides/**/*.md"):
        print(f"Formatting guide: {guide}")
```

### By Change Detection

```python
from datetime import datetime, timedelta

def format_recent_files(directory: Path, hours: int = 24):
    """Only format files modified recently."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset("standard")

    cutoff = datetime.now() - timedelta(hours=hours)

    for md_file in directory.rglob("*.md"):
        mtime = datetime.fromtimestamp(md_file.stat().st_mtime)

        if mtime > cutoff:
            print(f"Recent: {md_file}")
            content = md_file.read_text(encoding="utf-8")
            result = engine.format(content, **config)

            if result.has_changes:
                md_file.write_text(result.formatted, encoding="utf-8")
```

## Report Generation

### Summary Report

```python
def generate_batch_report(results: dict, output_file: Path):
    """Generate summary report from batch results."""

    total = len(results)
    success = sum(1 for r in results.values() if r and r.get("success", False))
    changed = sum(1 for r in results.values() if r and r.get("changed", False))
    total_issues = sum(r.get("issues", 0) for r in results.values() if r)

    report = []
    report.append("# Markdown Formatting Report")
    report.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("\n## Summary")
    report.append(f"- Total files: {total}")
    report.append(f"- Successfully processed: {success}")
    report.append(f"- Files changed: {changed}")
    report.append(f"- Total issues found: {total_issues}")

    if changed > 0:
        report.append("\n## Changed Files")
        for file_path, result in sorted(results.items()):
            if result and result.get("changed"):
                report.append(f"- `{file_path}` ({result['lines_changed']} lines)")

    errors = [(f, r) for f, r in results.items() if r and not r.get("success")]
    if errors:
        report.append("\n## Errors")
        for file_path, result in errors:
            report.append(f"- `{file_path}`: {result.get('error')}")

    output_file.write_text("\n".join(report), encoding="utf-8")
    print(f"Report saved to: {output_file}")

# Usage
results = batch_format(Path("docs"))
generate_batch_report(results, Path("formatting-report.md"))
```

### JSON Report

```python
import json

def generate_json_report(results: dict, output_file: Path):
    """Generate JSON report for programmatic access."""

    report_data = {
        "timestamp": datetime.now().isoformat(),
        "summary": {
            "total": len(results),
            "success": sum(1 for r in results.values() if r and r.get("success")),
            "changed": sum(1 for r in results.values() if r and r.get("changed"))
        },
        "files": []
    }

    for file_path, result in sorted(results.items()):
        if result:
            report_data["files"].append({
                "path": str(file_path),
                "success": result.get("success", False),
                "changed": result.get("changed", False),
                "lines_changed": result.get("lines_changed", 0),
                "issues": result.get("issues", 0)
            })

    output_file.write_text(json.dumps(report_data, indent=2), encoding="utf-8")
```

## Error Handling

### Robust Batch Processing

```python
def batch_format_safe(directory: Path, preset: str = "standard", on_error: str = "continue"):
    """
    Batch format with error handling.

    Args:
        directory: Directory to process
        preset: Preset to use
        on_error: "continue", "stop", or "raise"
    """
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset(preset)

    results = {"success": [], "failed": []}

    for md_file in directory.rglob("*.md"):
        try:
            content = md_file.read_text(encoding="utf-8")
            result = engine.format(content, **config)

            if result.has_changes:
                md_file.write_text(result.formatted, encoding="utf-8")

            results["success"].append({
                "file": str(md_file),
                "changed": result.has_changes,
                "lines": len(result.changed_lines)
            })

        except UnicodeDecodeError as e:
            results["failed"].append({
                "file": str(md_file),
                "error": "Encoding error - skipping"
            })
            if on_error == "raise":
                raise

        except Exception as e:
            results["failed"].append({
                "file": str(md_file),
                "error": str(e)
            })
            if on_error == "stop":
                print(f"Stopping due to error: {e}")
                break
            elif on_error == "continue":
                continue

    # Print summary
    print(f"\nBatch complete:")
    print(f"  Success: {len(results['success'])}")
    print(f"  Failed: {len(results['failed'])}")

    if results["failed"]:
        print("\nFailed files:")
        for f in results["failed"]:
            print(f"  - {f['file']}: {f.get('error', 'Unknown error')}")

    return results
```

## Watch Mode

### Real-time Formatting

```python
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class MarkdownFormatHandler(FileSystemEventHandler):
    def __init__(self, engine: FormatEngine, config: dict):
        self.engine = engine
        self.config = config
        self.debounce = {}

    def on_modified(self, event):
        if event.src_path.endswith('.md'):
            file_path = Path(event.src_path)

            # Debounce rapid changes
            now = time.time()
            if file_path in self.debounce and now - self.debounce[file_path] < 1:
                return
            self.debounce[file_path] = now

            print(f"Formatting: {file_path}")

            try:
                content = file_path.read_text(encoding="utf-8")
                result = self.engine.format(content, **self.config)

                if result.has_changes:
                    file_path.write_text(result.formatted, encoding="utf-8")
                    print(f"  ✓ Formatted")
                else:
                    print(f"  - No changes")
            except Exception as e:
                print(f"  ✗ Error: {e}")

def watch_and_format(directory: Path, preset: str = "standard"):
    """Watch directory and auto-format on changes."""
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset(preset)

    event_handler = MarkdownFormatHandler(engine, config)
    observer = Observer()
    observer.schedule(event_handler, path=str(directory), recursive=True)
    observer.start()

    print(f"Watching {directory} for changes...")
    print("Press Ctrl+C to stop")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\nStopped watching")

# Usage
watch_and_format(Path("docs"))
```

## Performance Comparison

```python
import time
from pathlib import Path

def benchmark_processing(directory: Path, workers: list):
    """Benchmark different worker counts."""
    md_files = list(directory.rglob("*.md"))

    print(f"Processing {len(md_files)} files...\n")

    for w in workers:
        start = time.time()

        results = batch_format_parallel(
            directory,
            preset="standard",
            workers=w
        )

        elapsed = time.time() - start
        success = sum(1 for r in results if r["success"])

        print(f"Workers: {w:2d} | Time: {elapsed:5.2f}s | Files: {success:3d}")

# Usage
benchmark_processing(Path("docs"), workers=[1, 2, 4, 8])
```

## See Also

- [Python API Usage](./02_python_api_usage.md)
- [Custom Rules](./01_custom_rules.md)
- [CI Integration](./03_ci_integration.md)
