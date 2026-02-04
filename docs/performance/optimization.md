# Performance Optimization

Techniques for optimizing markdown-formatter performance.

## Overview

This guide covers optimization techniques for improving markdown-formatter performance in various scenarios.

## Code-Level Optimizations

### 1. Pre-Compile Regex Patterns

```python
class MyRule(BaseRule):
    def __init__(self):
        super().__init__(...)
        # Pre-compile regex (faster on repeated use)
        self._pattern = re.compile(r"^#+\s+(.+)$")

    def fix(self, content: str, options: RuleOptions) -> str:
        # Use pre-compiled pattern
        for line in content.split("\n"):
            match = self._pattern.match(line)
            # ...
```

**Impact:** 10-30% faster for regex-heavy rules.

---

### 2. Avoid String Concatenation in Loops

```python
# Slow
def fix(self, content: str, options: RuleOptions) -> str:
    result = ""
    for line in content.split("\n"):
        result += fixed_line + "\n"  # Creates new string each time
    return result

# Fast
def fix(self, content: str, options: RuleOptions) -> str:
    lines = content.split("\n")
    for i, line in enumerate(lines):
        lines[i] = self._fix_line(line)
    return "\n".join(lines)
```

**Impact:** 50-70% faster for line-by-line processing.

---

### 3. Use List Comprehensions

```python
# Slower
result = []
for line in lines:
    result.append(self._fix(line))
fixed = "\n".join(result)

# Faster
fixed = "\n".join(self._fix(line) for line in lines)
```

**Impact:** 10-20% faster.

---

### 4. Minimize String Copies

```python
# Creates multiple copies
def fix(self, content: str, options: RuleOptions) -> str:
    step1 = self._process1(content)  # New string
    step2 = self._process2(step1)    # Another new string
    return self._process3(step2)     # Yet another new string

# Reuses same string when possible
def fix(self, content: str, options: RuleOptions) -> str:
    lines = content.split("\n")
    # Modify in-place
    for i, line in enumerate(lines):
        if self._needs_fix(line):
            lines[i] = self._fix_line(line)
    return "\n".join(lines)
```

**Impact:** 30-50% faster for multi-step processing.

---

### 5. Lazy Load Expensive Dependencies

```python
class EnglishSpellingRule(BaseRule):
    def __init__(self):
        super().__init__(...)
        self._spell_checker = None  # Lazy load

    def _get_spell_checker(self, options: RuleOptions):
        """Lazy-load spell checker."""
        if self._spell_checker is None:
            try:
                from spellchecker import SpellChecker
                self._spell_checker = SpellChecker()
            except ImportError:
                self._spell_checker = "not_installed"
        return self._spell_checker if self._spell_checker != "not_installed" else None
```

**Impact:** Faster import, lower memory when rule not used.

---

## Algorithm Optimizations

### 1. Single Pass Processing

```python
# Multiple passes (slow)
def fix(self, content: str, options: RuleOptions) -> str:
    content = self._remove_trailing(content)
    content = self._fix_headings(content)
    content = self._normalize_lists(content)
    return content

# Single pass (fast)
def fix(self, content: str, options: RuleOptions) -> str:
    lines = content.split("\n")
    for i, line in enumerate(lines):
        # Apply all fixes in one pass
        line = self._remove_trailing_line(line)
        line = self._fix_heading_line(line)
        line = self._normalize_list_line(line)
        lines[i] = line
    return "\n".join(lines)
```

**Impact:** 2-3x faster for multi-rule processing.

---

### 2. Early Exit

```python
# Always processes everything
def fix(self, content: str, options: RuleOptions) -> str:
    lines = content.split("\n")
    result = []
    for line in lines:
        result.append(self._process(line))
    return "\n".join(result)

# Exits early when possible
def fix(self, content: str, options: RuleOptions) -> str:
    # Quick check: if content doesn't match pattern, skip
    if not self._quick_check(content):
        return content
    # Only then process
    return self._full_process(content)
```

**Impact:** 10-50% faster when rule doesn't apply.

---

### 3. Use Sets for Lookups

```python
# Slow (linear search)
def _is_enabled(self, rule_id: str, enabled_rules: list) -> bool:
    return rule_id in enabled_rules  # O(n)

# Fast (constant time)
def _is_enabled(self, rule_id: str, enabled_rules: set) -> bool:
    return rule_id in enabled_rules  # O(1)
```

**Impact:** Significant for many rules/frequent lookups.

---

### 4. Cache Computed Results

```python
class HeadingTreeRule(BaseRule):
    def __init__(self):
        super().__init__(...)
        self._tree_cache = {}  # Cache for heading trees

    def _get_tree(self, content: str):
        """Get or compute heading tree."""
        if content not in self._tree_cache:
            self._tree_cache[content] = self._build_tree(content)
        return self._tree_cache[content]
```

**Impact:** Faster for repeated processing of same content.

---

## I/O Optimizations

### 1. Batch File Reading

```python
# Slower: Multiple reads
def check_files(paths):
    results = []
    for path in paths:
        with open(path) as f:
            content = f.read()
            results.append(check(content))
    return results

# Faster: Read all at once
def check_files(paths):
    contents = []
    for path in paths:
        with open(path) as f:
            contents.append(f.read())

    # Process all contents
    return [check(c) for c in contents]
```

**Impact:** Reduces I/O overhead.

---

### 2. Use Encoding Parameter

```python
# Explicit encoding (faster, no detection)
content = Path(file).read_text(encoding="utf-8")
Path(file).write_text(content, encoding="utf-8")

# Not specified (slower, may try to detect)
content = Path(file).read_text()
```

---

### 3. Buffer File Writes

```python
# For very large outputs
with open(output, "w", buffering=8192) as f:
    f.write(large_content)
```

---

## Memory Optimizations

### 1. Process Incrementally

```python
# Keeps everything in memory
def process_large_file(path: str):
    content = Path(path).read_text()  # Large file
    result = engine.format(content)    # More memory
    return result  # Peak: 3x file size

# Releases memory sooner
def process_large_file(path: str):
    content = Path(path).read_text()
    result = engine.format(content)
    # Save and release
    Path(path).write_text(result.formatted)
    del content
    del result
```

---

### 2. Use Generators for Large Lists

```python
# Builds list in memory
def get_all_files(dir: str) -> list:
    return [f for f in Path(dir).rglob("*.md")]  # All in memory

# Yields items on demand
def get_all_files(dir: str):
    yield from Path(dir).rglob("*.md")  # Generator
```

---

### 3. Limit Lint Results

```python
def lint(self, content, options, changed_lines=None):
    results = []

    # Filter early to reduce memory
    if changed_lines:
        # Only check specified lines
        for i, line in enumerate(content.split("\n")):
            if (i + 1) not in changed_lines:
                continue
            # ... check ...
    else:
        # Check all
        pass

    return results
```

---

## Concurrency

### 1. Multi-Processing

```python
from multiprocessing import Pool, cpu_count

def format_file(args):
    path, preset = args
    engine = FormatEngine()
    register_all_rules(engine)
    config = get_preset(preset)

    content = Path(path).read_text(encoding="utf-8")
    result = engine.format(content, **config)

    Path(path).write_text(result.formatted, encoding="utf-8")
    return path

def batch_format(paths, preset="standard"):
    workers = min(cpu_count(), 8)

    args = [(p, preset) for p in paths]

    with Pool(workers) as pool:
        results = pool.map(format_file, args)

    return results
```

**Impact:** Near-linear speedup for multiple files.

---

### 2. Async I/O (for network operations)

```python
import asyncio
import aiofiles

async def format_file_async(path: str):
    async with aiofiles.open(path, encoding="utf-8") as f:
        content = await f.read()

    result = engine.format(content, **get_preset("standard"))

    async with aiofiles.open(path, "w", encoding="utf-8") as f:
        await f.write(result.formatted)

async def batch_format_async(paths):
    tasks = [format_file_async(p) for p in paths]
    await asyncio.gather(*tasks)
```

---

## Caching Strategies

### 1. Rule Result Cache

```python
from functools import lru_cache

class CachedEngine:
    def __init__(self):
        self.engine = FormatEngine()
        register_all_rules(self.engine)

    @lru_cache(maxsize=128)
    def format_cached(self, content_hash: str, content: str, preset: str):
        """Format with caching."""
        return self.engine.format(content, **get_preset(preset))

    def format(self, content: str, preset: str = "standard"):
        import hashlib
        content_hash = hashlib.md5(content.encode()).hexdigest()
        return self.format_cached(content_hash, content, preset)
```

---

### 2. Config Cache

```python
# Cache preset configs
from functools import lru_cache

@lru_cache(maxsize=16)
def get_preset_cached(name: str) -> dict:
    """Get preset with caching."""
    return get_preset(name)
```

---

## Profiling and Analysis

### Profile Code

```python
import cProfile
import pstats

def profile_format(content: str):
    """Profile formatting."""
    pr = cProfile.Profile()
    pr.enable()

    result = engine.format(content, **get_preset("standard"))

    pr.disable()

    # Print statistics
    stats = pstats.Stats(pr)
    stats.sort_stats('cumulative')
    stats.print_stats(20)
```

---

### Identify Bottlenecks

```python
import time

def time_rules(content: str):
    """Time each rule individually."""
    engine = FormatEngine()
    register_all_rules(engine)

    timings = {}
    for rule in engine.get_rules():
        start = time.perf_counter()
        rule.fix(content, RuleOptions())
        elapsed = time.perf_counter() - start
        timings[rule.id] = elapsed * 1000

    # Sort and display
    for rule_id, ms in sorted(timings.items(), key=lambda x: x[1], reverse=True):
        print(f"{rule_id:25} {ms:6.2f}ms")
```

---

## Optimization Checklist

Before optimizing:

- [ ] Profile first - identify actual bottlenecks
- [ ] Set measurable goals
- [ ] Test optimization doesn't break functionality

During optimization:

- [ ] Make one change at a time
- [ ] Measure impact
- [ ] Keep code readable

After optimization:

- [ ] Verify correctness
- [ ] Update tests if needed
- [ ] Document trade-offs

---

## Trade-offs

### Speed vs Memory

```python
# Fast but uses more memory
lines = content.split("\n")  # All lines in memory

# Slower but uses less memory
# (streaming - not currently implemented)
for line in content.split("\n"):
    process(line)
```

### Accuracy vs Speed

```python
# Accurate but slower (proper code block detection)
protected = protector.extract(content)

# Faster but less accurate (simple regex)
# May miss edge cases
```

---

## See Also

- [Benchmarks](./benchmarks.md) - Performance data
- [Large Files](./large-files.md) - Handling large files
- [Code Style](../development/code-style.md) - Performance guidelines
