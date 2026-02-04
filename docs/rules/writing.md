# Writing Rules

Writing rules check document quality and readability.

## Overview

| Rule ID | Name | Type | Default |
|---------|------|------|---------|
| `heading-depth` | Heading Depth | Check | ❌ Disabled |
| `long-paragraph` | Long Paragraph | Check | ❌ Disabled |
| `english-spelling` | English Spelling | Check | ❌ Disabled |
| `chinese-spelling` | Chinese Spelling | Check | ❌ Disabled |

All writing rules are **check-only** (lint) rules that do not modify content.

---

## Heading Depth

**Rule ID:** `heading-depth`

Check that heading depth does not exceed a maximum.

### What it Checks

- Headings deeper than `max_heading_depth`
- Default maximum: 4 levels (H1-H4)

### Example Issues

**Too deep (default max=4):**
```markdown
# Title

## Section

### Subsection

#### Detail

##### Way too deep  # ⚠️ Warning: Heading depth 5 exceeds maximum of 4
```

**Acceptable:**
```markdown
# Title

## Section

### Subsection

#### Detail  # ✅ OK: Depth 4
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    enabled_rules=["heading-depth"],
    max_heading_depth=3,  # Only allow H1-H3
)
```

**Option:** `max_heading_depth`
- **Type:** `int`
- **Default:** `4`
- **Description:** Maximum heading depth allowed (1-6)

### Recommended Settings

- **Technical docs:** `max_heading_depth=4` (default)
- **Blog posts:** `max_heading_depth=3`
- **Short articles:** `max_heading_depth=3`
- **Complex docs:** `max_heading_depth=5` or `6`

### Lint Results

```python
result = engine.format(content)

for issue in result.lint_results:
    if issue.rule_id == "heading-depth":
        print(f"Line {issue.line}: {issue.message}")
        # "Heading depth 5 exceeds maximum of 4"
```

### Related

- [Heading Hierarchy](./heading.md#heading-hierarchy) - Check structure
- [Example: `01_heading_depth.md`](../../examples/writing/01_heading_depth.md)

---

## Long Paragraph

**Rule ID:** `long-paragraph`

Check that paragraphs do not exceed a character limit.

### What it Checks

- Paragraphs longer than `max_paragraph_chars`
- Default limit: 800 characters
- Counts actual text content (not markup)

### Example Issue

```markdown
This is a very long paragraph that goes on and on and on...
[800+ characters]
⚠️ Warning: Paragraph is 850 characters, exceeding maximum of 800
```

**Recommended fix:** Split into multiple paragraphs.

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    enabled_rules=["long-paragraph"],
    max_paragraph_chars=600,  # Shorter limit
)
```

**Option:** `max_paragraph_chars`
- **Type:** `int`
- **Default:** `800`
- **Description:** Maximum paragraph characters allowed

### Recommended Settings

- **Online reading:** `max_paragraph_chars=600` (shorter)
- **Print/academic:** `max_paragraph_chars=1000` (longer)
- **Technical docs:** `max_paragraph_chars=800` (default)
- **Blog posts:** `max_paragraph_chars=600` (readability)

### What Counts

Paragraph text is measured by joining consecutive text lines:

```markdown
Line one
Line two
Line three

→ Measured as: "Line one Line two Line three" (character count)
```

### What Doesn't Count

- Code blocks
- Headings
- Blank lines

### Lint Results

```python
result = engine.format(content)

for issue in result.lint_results:
    if issue.rule_id == "long-paragraph":
        print(f"Line {issue.line}: {issue.message}")
        # "Paragraph is 850 characters, exceeding maximum of 800"
```

### Related

- [Example: `02_long_paragraph.md`](../../examples/writing/02_long_paragraph.md)

---

## English Spelling

**Rule ID:** `english-spelling`

Check English spelling using pyspellchecker.

### What it Checks

- Misspelled English words
- Requires `spellchecker` package
- Skips code blocks, links, HTML
- Skips common technical terms

### Example Issue

```markdown
This is an exmple of a mispelled word.
⚠️ Warning: Possible spelling error: 'exmple'
⚠️ Warning: Possible spelling error: 'mispelled'
```

### Requirements

Install spell checker dependency:

```bash
pip install spellchecker
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    enabled_rules=["english-spelling"],
    enable_english_spell=True,  # Enable checking
    english_spell_ignore=["github", "markdown"],  # Custom ignore list
    spell_min_word_length=3,
    spell_check_code_blocks=False,
)
```

**Options:**

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `enable_english_spell` | bool | False | Enable English spell check |
| `english_spell_ignore` | list[str] | [] | Words to ignore |
| `spell_min_word_length` | int | 3 | Minimum word length |
| `spell_check_code_blocks` | bool | False | Check code blocks too |

### Built-in Ignored Words

Common technical terms are automatically ignored:

- `markdown`, `github`, `git`
- `http`, `https`, `url`
- `api`, `json`, `xml`, `html`, `css`
- `js`, `ts`, `pytest`
- `async`, `regex`, `cli`
- And more...

### Custom Dictionary

```python
# Create a custom dictionary file
# custom_dict.txt:
# customterm
# brandname
# jargon

engine = FormatEngine()
result = engine.format(
    content,
    enable_english_spell=True,
    english_custom_dict="custom_dict.txt",
)
```

### What's Checked

- Headings (text after `#`)
- Regular paragraphs
- List items
- Blockquotes

### What's Skipped

- Code blocks (configurable)
- Inline code (`` `code` ``)
- Links: `[text](url)` → checks `text`, skips `url`
- Images: `![alt](url)` → skips both
- HTML tags
- Short words (< 3 characters by default)

### Lint Results

```python
result = engine.format(content)

for issue in result.lint_results:
    if issue.rule_id == "english-spelling":
        print(f"Line {issue.line}: {issue.message}")
        # "Possible spelling error: 'exmple'"
```

### Related

- [Chinese Spelling](#chinese-spelling) - Chinese spell check
- [Example: `03_english_spelling.md`](../../examples/writing/03_english_spelling.md)

---

## Chinese Spelling

**Rule ID:** `chinese-spelling`

Check Chinese spelling using word-checker (错别字检测).

### What it Checks

- Common Chinese typos (错别字)
- Requires `word-checker` package
- Skips code blocks, links, HTML

### Example Issue

```markdown
这个成语用错了：迫不急待
⚠️ Warning: Possible错别字: '迫不急待'
```

**Correct:** 迫不及待

### Requirements

Install word checker dependency:

```bash
pip install word-checker
```

### Configuration

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(
    content,
    enabled_rules=["chinese-spelling"],
    enable_chinese_spell=True,  # Enable checking
    chinese_spell_ignore=["具体词汇"],  # Custom ignore list
    spell_check_code_blocks=False,
)
```

**Options:**

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `enable_chinese_spell` | bool | False | Enable Chinese spell check |
| `chinese_spell_ignore` | list[str] | [] | Words to ignore |
| `spell_check_code_blocks` | bool | False | Check code blocks too |

### What's Checked

- Chinese text segments
- Mixed Chinese-English content (Chinese portion)

### What's Skipped

- Code blocks
- Inline code
- Links and images
- HTML tags
- Pure English text

### Detection Method

Uses `word-checker` library's `isCorrect()` method:

```python
from word_checker import WordChecker

checker = WordChecker()
is_correct = checker.isCorrect("迫不急待")  # Returns False
```

### Lint Results

```python
result = engine.format(content)

for issue in result.lint_results:
    if issue.rule_id == "chinese-spelling":
        print(f"Line {issue.line}: {issue.message}")
        # "Possible错别字: '迫不急待'"
```

### Related

- [English Spelling](#english-spelling) - English spell check
- [Example: `04_chinese_spelling.md`](../../examples/writing/04_chinese_spelling.md)

---

## Preset Usage

### Quality Preset

```bash
markdown-formatter format doc.md --check --preset quality
```

Includes:
- ✅ `heading-depth`
- ✅ `long-paragraph`

### Spellcheck Preset

```bash
markdown-formatter format doc.md --check --preset spellcheck
```

Includes:
- ✅ `english-spelling` (requires `enable_english_spell=True`)
- ✅ `chinese-spelling` (requires `enable_chinese_spell=True`)

### English Spell Preset

```bash
markdown-formatter format doc.md --check --preset english-spell
```

Includes:
- ✅ `heading-depth`
- ✅ `long-paragraph`
- ✅ `english-spelling` (requires `enable_english_spell=True`)

---

## Python API Usage

```python
from markdown_formatter import FormatEngine
from markdown_formatter.rules.writing import writing_rules

engine = FormatEngine()

# Register all writing rules
engine.register_all(writing_rules)

# Or register specific rules
from markdown_formatter.rules.writing import (
    HeadingDepthRule,
    EnglishSpellingRule,
)
engine.register(HeadingDepthRule())
engine.register(EnglishSpellingRule())

# Format with spell check enabled
result = engine.format(
    content,
    enabled_rules=["heading-depth", "english-spelling"],
    max_heading_depth=3,
    enable_english_spell=True,
    spell_min_word_length=3,
)

# Check for issues
for issue in result.lint_results:
    print(f"Line {issue.line}: {issue.message}")
```

---

## Implementation Details

### Text Extraction

Both spelling rules extract text while excluding:

```python
def _extract_text_regions(self, content: str) -> List[Tuple[int, str]]:
    lines = content.split("\n")
    regions = []

    for i, line in enumerate(lines):
        # Skip code blocks
        if in_code_block:
            continue

        # Remove inline code
        line = re.sub(r"`[^`]+`", "", line)

        # Remove links and images
        line = re.sub(r"!\[([^\]]*)\]\([^)]+\)", "", line)
        line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)

        # Remove HTML tags
        line = re.sub(r"<[^>]+>", "", line)

        # Keep heading text (remove # symbols)
        heading_match = re.match(r"^(#+)\s+(.+)$", line)
        if heading_match:
            line = heading_match.group(2)

        regions.append((i + 1, line))

    return regions
```

### English Word Extraction

```python
def _extract_words(self, text: str) -> List[str]:
    # Find words (alphabetic with optional apostrophes/hyphens)
    words = re.findall(r"\b[a-zA-Z][a-zA-Z'-]*[a-zA-Z]\b|\b[a-zA-Z]\b", text)

    # Filter
    filtered = []
    for word in words:
        if len(word) >= min_length and word.lower() not in ignore_words:
            filtered.append(word.lower())

    return filtered
```

### Chinese Text Separation

```python
def _separate_chinese_english(self, text: str) -> Tuple[str, str]:
    # Chinese characters (including punctuation)
    chinese_pattern = r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]+"
    chinese_matches = re.findall(chinese_pattern, text)
    chinese_text = "".join(chinese_matches)

    # English words (for skipping)
    english_pattern = r"[a-zA-Z]+"
    english_matches = re.findall(english_pattern, text)

    return chinese_text, " ".join(english_matches)
```

### Execution Order

Writing rules execute in lint phase (after all fix rules):

1. Fix rules (heading, list, etc.)
2. `heading-depth` - Check heading depth
3. `long-paragraph` - Check paragraph length
4. `english-spelling` - Check English spelling
5. `chinese-spelling` - Check Chinese spelling

---

## Testing

```bash
# Test writing rules
pytest tests/test_rules/test_writing.py -v

# Test specific rule
pytest tests/test_rules/test_writing.py::test_heading_depth -v

# Test spelling (requires dependencies)
pytest tests/test_rules/test_writing.py::test_english_spelling -v
pytest tests/test_rules/test_writing.py::test_chinese_spelling -v
```

---

## Best Practices

### Heading Depth

- Keep documents shallow for better scannability
- Use H1 for document title only
- Consider splitting documents if depth exceeds 4-5 levels

### Paragraph Length

- Shorter paragraphs are easier to read online
- Break long paragraphs at logical transitions
- Use bullet points for lists

### Spell Checking

- Enable for documentation and blogs
- Use custom dictionaries for domain-specific terms
- Review warnings before accepting changes

---

## See Also

- [Rules Overview](./overview.md) - All rules
- [Academic Rules](./academic.md) - Academic paper checks
- [Quality Preset](../../examples/presets/04_quality.md) - Quality check example
