# Large File Handling

Guide to processing large Markdown files with markdown-formatter.

## Overview

Large Markdown files (> 1 MB) require special considerations for performance and memory usage. This guide covers best practices for handling large files.

## Current Limitations

### File Size

| Size | Performance | Notes |
|------|-------------|-------|
| < 100 KB | Excellent | No special handling needed |
| 100 KB - 1 MB | Good | Standard processing works well |
| 1 MB - 10 MB | Acceptable | May take 1-10 seconds |
| > 10 MB | Slow | Consider splitting file |

### Content Complexity

Performance also depends on content:

- **Simple text**: Faster to process
- **Many code blocks**: Slower (protection overhead)
- **Deep nesting**: Slower (complex tree building)
- **Many headings**: Slower (tree building for TOC)

## Memory Management

### Understanding Memory Usage

```python
content = file.read()           # 1x file size
result = engine.format(content) # +2x file size (original + formatted)
# Peak: ~3x file size
```

For a 10 MB file:
- **Peak memory**: ~30 MB
- **Acceptable** for most systems

### Memory-Safe Processing

```python
def process_large_file_safely(file_path: str):
    """Process large file with minimal memory retention."""
    # Read
    content = Path(file_path).read_text(encoding="utf-8")

    # Process
    engine = FormatEngine()
    register_all_rules(engine)
    result = engine.format(content, **get_preset("standard"))

    # Write immediately
    Path(file_path).write_text(result.formatted, encoding="utf-8")

    # Release memory
    del content
    del result
```

### Streaming (Future Enhancement)

Currently not supported, but planned:

```python
# Future API
for chunk in engine.format_stream(large_file):
    # Process incrementally
    pass
```

## Performance Tips

### Use Check Mode

```bash
# Faster (no write overhead)
markdown-formatter format large.md --check --preset standard
```

Check mode is ~20% faster for large files.

---

### Disable Expensive Rules

```python
# Create preset without expensive rules
custom_preset = _create_preset(
    enabled_rules=[
        "trailing-spaces",
        "eof-newline",
        "heading-space",
        # Skip: heading-toc (expensive for many headings)
        # Skip: english-spelling (very expensive)
    ],
)
```

---

### Process in Chunks

For extremely large files (> 10 MB), consider manual chunking:

```python
def split_and_process(file_path: str, chunk_size: int = 100000):
    """Split file into chunks and process separately."""
    content = Path(file_path).read_text(encoding="utf-8")

    # Split by double newlines (paragraphs)
    paragraphs = content.split("\n\n")

    chunks = []
    current_chunk = []
    current_size = 0

    for para in paragraphs:
        para_size = len(para.encode())
        if current_size + para_size > chunk_size and current_chunk:
            chunks.append("\n\n".join(current_chunk))
            current_chunk = [para]
            current_size = para_size
        else:
            current_chunk.append(para)
            current_size += para_size

    if current_chunk:
        chunks.append("\n\n".join(current_chunk))

    # Process chunks
    formatted_chunks = []
    engine = FormatEngine()
    register_all_rules(engine)

    for chunk in chunks:
        result = engine.format(chunk, **get_preset("standard"))
        formatted_chunks.append(result.formatted)

    # Combine
    return "\n\n".join(formatted_chunks)
```

## Large File Scenarios

### Scenario 1: Complete Book

**File size:** 5-10 MB
**Content:** Many chapters, code examples, references

**Recommendation:** Process as-is

```bash
# May take 5-10 seconds
markdown-formatter format book.md --preset standard
```

**Or split by chapters:**

```bash
# Split first (manual or automated)
# Then process
markdown-formatter format chapters/*.md --preset standard
```

---

### Scenario 2: API Documentation

**File size:** 1-3 MB
**Content:** Many endpoints, code examples

**Recommendation:** Use `documentation` preset

```bash
# Optimized for docs
markdown-formatter format api.md --preset documentation
```

---

### Scenario 3: Aggregated Docs

**File size:** 10+ MB
**Content:** Combined documentation from multiple sources

**Recommendation:** Keep separate

```bash
# Don't combine, process separately
markdown-formatter format docs/**/*.md --preset documentation
```

---

## Batch Processing Large Files

### Sequential Processing

```bash
# Process one at a time (safer)
for file in large_files/*.md; do
    echo "Processing $file..."
    markdown-formatter format "$file" --preset standard
done
```

---

### Parallel Processing

```bash
# Process in parallel (faster but uses more memory)
find large_files -name "*.md" | parallel -j 2 markdown-formatter format {} --preset standard
```

**Note:** Limit workers based on available RAM.

---

## Optimization Examples

### Example 1: Disable TOC for Large Files

TOC generation is expensive for files with many headings:

```python
# Disable heading-toc
config = get_preset("standard")
config["enabled_rules"].remove("heading-toc")

result = engine.format(large_content, **config)
```

---

### Example 2: Use Minimal Preset

```bash
# Use writing preset (minimal changes)
markdown-formatter format large.md --preset writing
```

---

### Example 3: Process Changed Sections Only

```python
def process_changed_sections(file_path: str, changed_lines: set):
    """Only process sections that changed."""
    content = Path(file_path).read_text(encoding="utf-8")

    # Split into sections
    lines = content.split("\n")
    sections = _split_into_sections(lines)

    # Process only changed sections
    for i, section in enumerate(sections):
        if _section_changed(section, changed_lines):
            sections[i] = _format_section(section)

    return "\n".join(lines)
```

---

## Monitoring

### Track Progress

```python
import sys
from pathlib import Path

def format_with_progress(file_path: str):
    """Format with progress indication."""
    size = Path(file_path).stat().st_size
    mb = size / (1024 * 1024)

    print(f"Processing: {file_path} ({mb:.1f} MB)...")

    content = Path(file_path).read_text(encoding="utf-8")
    result = engine.format(content, **get_preset("standard"))
    Path(file_path).write_text(result.formatted, encoding="utf-8")

    print(f"  Done! Modified {len(result.changed_lines)} lines")
```

---

### Estimate Time

```python
def estimate_time(file_path: str) -> float:
    """Estimate processing time based on file size."""
    size_mb = Path(file_path).stat().st_size / (1024 * 1024)

    # Rough estimates (from benchmarks)
    if size_mb < 0.1:
        return size_mb * 0.05  # ~50ms per MB
    elif size_mb < 1:
        return size_mb * 0.05   # ~50ms per MB
    elif size_mb < 10:
        return size_mb * 0.01   # ~10ms per MB
    else:
        return size_mb * 0.005  # ~5ms per MB (slower for very large)

# Usage
seconds = estimate_time("large.md")
print(f"Estimated time: {seconds:.1f}s")
```

---

## Error Handling

### Handle Memory Errors

```python
def safe_format(file_path: str):
    """Format with error handling."""
    try:
        content = Path(file_path).read_text(encoding="utf-8")
        result = engine.format(content, **get_preset("standard"))
        Path(file_path).write_text(result.formatted, encoding="utf-8")
        return True
    except MemoryError:
        print(f"Memory error processing {file_path}")
        print("Consider splitting the file or using a smaller preset")
        return False
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False
```

---

### Timeout Protection

```python
import signal
from contextlib import contextmanager

@contextmanager
def timeout(seconds):
    """Timeout context manager."""

    def timeout_handler(signum, frame):
        raise TimeoutError(f"Operation timed out after {seconds}s")

    old_handler = signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(seconds)
    try:
        yield
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)

# Usage
try:
    with timeout(30):  # 30 second timeout
        result = engine.format(large_content, **config)
except TimeoutError:
    print("Formatting took too long, consider splitting file")
```

---

## Best Practices

### 1. Know Your File

```bash
# Check size first
ls -lh large.md

# Count lines
wc -l large.md

# Count headings
grep -c "^#" large.md

# Count code blocks
grep -c "^```" large.md
```

---

### 2. Test on Subset

```bash
# Test first 1000 lines
head -n 1000 large.md > test.md
markdown-formatter format test.md --preset standard

# If OK, process full file
markdown-formatter format large.md --preset standard
```

---

### 3. Use Version Control

```bash
# Always backup before processing large files
cp large.md large.md.backup
markdown-formatter format large.md --preset standard

# Review changes
git diff large.md
```

---

## Limitations and Future Work

### Current Limitations

- No streaming support
- Entire file must fit in memory
- TOC generation can be slow for 1000+ headings

### Future Enhancements

- [ ] Streaming format for very large files
- [ ] Parallel section processing
- [ ] Incremental formatting (format only changed sections)
- [ ] Progress callbacks for long operations

---

## See Also

- [Benchmarks](./benchmarks.md) - Performance data
- [Optimization](./optimization.md) - Optimization techniques
- [Batch Processing](../use-cases/batch-processing.md) - Batch workflows
