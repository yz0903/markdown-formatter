# Rule Reference

Complete reference of all formatting and linting rules.

## Quick Reference

| Rule ID | Name | Type | Category | Default |
|---------|------|------|----------|---------|
| `trailing-spaces` | Trailing Spaces | Fix | Whitespace | ✅ |
| `eof-newline` | EOF Newline | Fix | Whitespace | ✅ |
| `consecutive-blanks` | Consecutive Blank Lines | Fix | Whitespace | ✅ |
| `heading-space` | Heading Space | Fix | Heading | ✅ |
| `heading-blank-lines` | Heading Blank Lines | Fix | Heading | ✅ |
| `heading-hierarchy` | Heading Hierarchy | Check | Heading | ❌ |
| `heading-toc` | Heading TOC | Fix | Heading | ✅ |
| `list-marker-style` | List Marker Style | Fix | List | ✅ |
| `list-indent` | List Indent | Fix | List | ❌ |
| `blockquote-space` | Blockquote Space | Fix | Blockquote | ✅ |
| `code-fence-style` | Code Fence Style | Fix | Code | ✅ |
| `code-fence-spacing` | Code Fence Spacing | Fix | Code | ✅ |
| `unwrapped-code` | Unwrapped Code | Check | Code | ✅ |
| `heading-depth` | Heading Depth | Check | Writing | ❌ |
| `long-paragraph` | Long Paragraph | Check | Writing | ❌ |
| `english-spelling` | English Spelling | Check | Writing | ❌ |
| `chinese-spelling` | Chinese Spelling | Check | Writing | ❌ |
| `heading-numbering` | Heading Numbering | Check | Academic | ❌ |
| `figure-caption-format` | Figure Caption Format | Check | Academic | ❌ |
| `table-caption-format` | Table Caption Format | Check | Academic | ❌ |
| `citation-format` | Citation Format | Check | Academic | ❌ |
| `reference-list-format` | Reference List Format | Check | Academic | ❌ |
| `figure-reference` | Figure Reference | Check | Academic | ❌ |
| `abstract-format` | Abstract Format | Check | Academic | ❌ |
| `keywords-format` | Keywords Format | Check | Academic | ❌ |

---

## Whitespace Rules

### trailing-spaces

**ID:** `trailing-spaces`
**Category:** WHITESPACE
**Type:** Fix
**Default:** ✅ Enabled

Remove trailing spaces and tabs from line endings.

**Fixes:**
- Spaces at end of lines
- Tabs at end of lines

**Example:**
```markdown
Input:  "Text with spaces   "
Output: "Text with spaces"
```

**Options:** None specific

**Related:** [Whitespace Rules](../rules/whitespace.md)

---

### eof-newline

**ID:** `eof-newline`
**Category:** WHITESPACE
**Type:** Fix
**Default:** ✅ Enabled

Ensure file ends with exactly one newline character.

**Fixes:**
- Missing final newline
- Multiple trailing newlines
- Empty files (adds single newline)

**Example:**
```markdown
Input:  "Text"
Output: "Text\n"
```

**Options:** None specific

**Related:** [Whitespace Rules](../rules/whitespace.md)

---

### consecutive-blanks

**ID:** `consecutive-blanks`
**Category:** WHITESPACE
**Type:** Fix
**Default:** ✅ Enabled

Limit consecutive blank lines to configured maximum (default: 1).

**Fixes:**
- Multiple consecutive blank lines
- Blank lines containing only whitespace

**Example:**
```markdown
Input:  "Line 1\n\n\n\nLine 2"
Output: "Line 1\n\nLine 2"  # max 1 blank
```

**Options:**
- `max_consecutive_blank_lines` (int, default: 1)

**Related:** [Whitespace Rules](../rules/whitespace.md)

---

## Heading Rules

### heading-space

**ID:** `heading-space`
**Category:** HEADING
**Type:** Fix
**Default:** ✅ Enabled

Ensure space exists between `#` and heading text.

**Fixes:**
- Missing space after `#`
- Multiple spaces collapsed to one

**Example:**
```markdown
Input:  "#Title"
Output: "# Title"
```

**Options:** None specific

**Related:** [Heading Rules](../rules/heading.md)

---

### heading-blank-lines

**ID:** `heading-blank-lines`
**Category:** HEADING
**Type:** Fix
**Default:** ✅ Enabled

Standardize blank lines before and after headings.

**Fixes:**
- Missing blank lines before headings
- Missing blank lines after headings
- Too many blank lines (respects max_consecutive_blank_lines)

**Example:**
```markdown
Input:  "Text\n#Heading\nMore text"
Output: "Text\n\n#Heading\n\nMore text"
```

**Options:**
- `heading_blank_lines_before` (int, default: 1)
- `heading_blank_lines_after` (int, default: 1)

**Related:** [Heading Rules](../rules/heading.md)

---

### heading-hierarchy

**ID:** `heading-hierarchy`
**Category:** HEADING
**Type:** Check
**Default:** ❌ Disabled

Validate heading level continuity.

**Checks:**
- First heading must be H1
- No level skipping (H1 → H3 invalid)
- Proper hierarchy

**Lint Messages:**
- `Line {n}: First heading should be H1, found H{n}`
- `Line {n}: Heading level skips from H{a} to H{b}`

**Options:**
- `hierarchy_strict` (bool, default: False)

**Related:** [Heading Rules](../rules/heading.md)

---

### heading-toc

**ID:** `heading-toc`
**Category:** HEADING
**Type:** Fix
**Default:** ✅ Enabled

Generate or update table of contents.

**Fixes:**
- Adds TOC when headings >= minimum
- Updates existing TOC
- Removes TOC when headings removed

**Lint Messages:**
- `Line 1: Document has multiple headings but no TOC`

**Options:**
- `toc_min_headings` (int, default: 3)
- `toc_max_depth` (int, default: 3)
- `toc_style` ("simple" | "numbered", default: "simple")
- `toc_title` (str, default: "## Table of Contents")
- `toc_position` ("start" | "after-first-heading", default: "start")
- `toc_include_links` (bool, default: True)

**Related:** [Heading Rules](../rules/heading.md)

---

## List Rules

### list-marker-style

**ID:** `list-marker-style`
**Category:** LIST
**Type:** Fix
**Default:** ✅ Enabled

Unify unordered list markers to consistent style.

**Fixes:**
- Converts `*` to target marker
- Converts `+` to target marker
- Preserves ordered lists

**Example:**
```markdown
Input:  "* Item 1\n+ Item 2"
Output: "- Item 1\n- Item 2"  # using default "-"
```

**Options:**
- `list_marker` ("-" | "*" | "+", default: "-")

**Related:** [List Rules](../rules/list.md)

---

### list-indent

**ID:** `list-indent`
**Category:** LIST
**Type:** Fix
**Default:** ❌ Disabled

Standardize list indentation.

**Fixes:**
- Sets consistent indent size
- Maintains nesting structure

**Example:**
```markdown
Input:  "- Item 1\n  - Nested\n    - Deep"
Output: "- Item 1\n  - Nested\n    - Deep"  # 2 space indent
```

**Options:**
- `list_indent_size` (int, default: 2)

**Related:** [List Rules](../rules/list.md)

---

## Blockquote Rules

### blockquote-space

**ID:** `blockquote-space`
**Category:** BLOCKQUOTE
**Type:** Fix
**Default:** ✅ Enabled

Ensure space after `>` in blockquotes.

**Fixes:**
- Adds space after `>,`
- Handles nested blockquotes

**Example:**
```markdown
Input:  ">Quote"
Output: "> Quote"
```

**Options:** None specific

**Related:** [Blockquote Rules](../rules/blockquote.md)

---

## Code Rules

### code-fence-style

**ID:** `code-fence-style`
**Category:** CODE
**Type:** Fix
**Default:** ✅ Enabled

Unify code fence style to backticks or tildes.

**Fixes:**
- Converts `~~~` to `` ` `` `` (or vice versa)
- Preserves language specifications

**Example:**
```markdown
Input:  "~~~python\ncode\n~~~"
Output: "```python\ncode\n```"
```

**Options:**
- `code_fence_style` ("```" | "~~~", default: "```")

**Related:** [Code Rules](../rules/code.md)

---

### code-fence-spacing

**ID:** `code-fence-spacing`
**Category:** CODE
**Type:** Fix
**Default:** ✅ Enabled

Add blank lines around code fences.

**Fixes:**
- Missing blank line before fence
- Missing blank line after fence

**Example:**
```markdown
Input:  "Text\n```python\ncode\n```\nMore"
Output: "Text\n\n```python\ncode\n```\n\nMore"
```

**Options:** None specific (uses general blank line settings)

**Related:** [Code Rules](../rules/code.md)

---

### unwrapped-code

**ID:** `unwrapped-code`
**Category:** CODE
**Type:** Check
**Default:** ✅ Enabled

Detect code lines that should be in code blocks.

**Detects:**
- Shell commands
- Python statements
- JavaScript/TypeScript code
- And more...

**Lint Messages:**
- `Line {n}: 此行看起来像代码但没有被代码块包裹`

**Options:**
- None specific

**Related:** [Code Rules](../rules/code.md)

---

## Writing Rules

### heading-depth

**ID:** `heading-depth`
**Category:** WRITING
**Type:** Check
**Default:** ❌ Disabled

Check that heading depth doesn't exceed maximum.

**Checks:**
- Headings deeper than max_heading_depth

**Lint Messages:**
- `Line {n}: Heading depth {d} exceeds maximum of {m}`

**Options:**
- `max_heading_depth` (int, default: 4)

**Related:** [Writing Rules](../rules/writing.md)

---

### long-paragraph

**ID:** `long-paragraph`
**Category:** WRITING
**Type:** Check
**Default:** ❌ Disabled

Check paragraph length.

**Checks:**
- Paragraphs exceeding max_paragraph_chars

**Lint Messages:**
- `Line {n}: Paragraph is {c} characters, exceeding maximum of {m}`

**Options:**
- `max_paragraph_chars` (int, default: 800)

**Related:** [Writing Rules](../rules/writing.md)

---

### english-spelling

**ID:** `english-spelling`
**Category:** WRITING
**Type:** Check
**Default:** ❌ Disabled

Check English spelling using pyspellchecker.

**Checks:**
- Misspelled English words
- Requires `spellchecker` package

**Lint Messages:**
- `Line {n}: Possible spelling error: '{word}'`

**Options:**
- `enable_english_spell` (bool, default: False)
- `english_spell_ignore` (list[str], default: [])
- `english_custom_dict` (str, default: None)
- `spell_check_code_blocks` (bool, default: False)
- `spell_min_word_length` (int, default: 3)

**Related:** [Writing Rules](../rules/writing.md)

---

### chinese-spelling

**ID:** `chinese-spelling`
**Category:** WRITING
**Type:** Check
**Default:** ❌ Disabled

Check Chinese spelling (错别字) using word-checker.

**Checks:**
- Common Chinese typos
- Requires `word-checker` package

**Lint Messages:**
- `Line {n}: Possible错别字: '{word}'`

**Options:**
- `enable_chinese_spell` (bool, default: False)
- `chinese_spell_ignore` (list[str], default: [])
- `spell_check_code_blocks` (bool, default: False)

**Related:** [Writing Rules](../rules/writing.md)

---

## Academic Rules

### heading-numbering

**ID:** `heading-numbering`
**Category:** ACADEMIC
**Type:** Check
**Default:** ❌ Disabled

Check heading numbering structure (I., 1., 1.1, etc.).

**Checks:**
- Numbering matches heading level
- Sequential numbering
- Proper hierarchy
- Consistent prefix

**Lint Messages:**
- `Line {n}: Heading numbering is missing or malformed`
- `Line {n}: Heading number should be {expected}`
- `Line {n}: Heading numbering depth should match heading level`

**Options:** None specific

**Related:** [Academic Rules](../rules/academic.md)

---

### figure-caption-format

**ID:** `figure-caption-format`
**Category:** ACADEMIC
**Type:** Check
**Default:** ❌ Disabled

Check figure caption format.

**Checks:**
- Caption label consistency
- Sequential numbering
- Proper punctuation
- Descriptive text present

**Lint Messages:**
- `Line {n}: Figure caption label is inconsistent`
- `Line {n}: Figure numbering should continue with {n}`
- `Line {n}: Figure caption should include descriptive text`

**Options:**
- `figure_format` (str, default: "Figure 1:")

**Related:** [Academic Rules](../rules/academic.md)

---

### table-caption-format

**ID:** `table-caption-format`
**Category:** ACADEMIC
**Type:** Check
**Default:** ❌ Disabled

Check table caption format.

**Checks:**
- Caption label consistency
- Sequential numbering
- Proper punctuation
- Descriptive text present

**Options:**
- `table_format` (str, default: "Table 1:")

**Related:** [Academic Rules](../rules/academic.md)

---

### citation-format

**ID:** `citation-format`
**Category:** ACADEMIC
**Type:** Check
**Default:** ❌ Disabled

Check citation format (IEEE/ACM/APA).

**Checks:**
- IEEE/ACM: Uses bracketed numeric `[1]`
- APA: Uses author-year `(Smith, 2024)`

**Lint Messages:**
- `Line {n}: Citations should use bracketed numeric style (e.g., [1])`
- `Line {n}: Citations should use APA author-year style`

**Options:**
- `citation_style` ("ieee" | "acm" | "apa", default: "ieee")

**Related:** [Academic Rules](../rules/academic.md)

---

### reference-list-format

**ID:** `reference-list-format`
**Category:** ACADEMIC
**Type:** Check
**Default:** ❌ Disabled

Check reference list format.

**Checks:**
- IEEE/ACM: Bracketed entries `[1]`
- APA: Author-year format
- Sequential numbering

**Options:**
- `citation_style` ("ieee" | "acm" | "apa", default: "ieee")

**Related:** [Academic Rules](../rules/academic.md)

---

### figure-reference

**ID:** `figure-reference`
**Category:** ACADEMIC
**Type:** Check
**Default:** ❌ Disabled

Check that figures are referenced after definition.

**Checks:**
- Figures defined before referenced
- Consistent numbering

**Lint Messages:**
- `Line {n}: Figure {n} is referenced before it is defined`
- `Line {n}: Figure {n} should be defined before it is referenced`

**Related:** [Academic Rules](../rules/academic.md)

---

### abstract-format

**ID:** `abstract-format`
**Category:** ACADEMIC
**Type:** Check
**Default:** ❌ Disabled

Check abstract section exists and has content.

**Checks:**
- Abstract section present
- Abstract has content

**Lint Messages:**
- `Line 1: Abstract section is missing`
- `Line {n}: Abstract section has no content`

**Related:** [Academic Rules](../rules/academic.md)

---

### keywords-format

**ID:** `keywords-format`
**Category:** ACADEMIC
**Type:** Check
**Default:** ❌ Disabled

Check keywords section exists and is valid.

**Checks:**
- Keywords section present
- Keywords formatted correctly
- Not too many keywords (< 12)

**Lint Messages:**
- `Line 1: Keywords section is missing`
- `Line {n}: Keywords section has no content`
- `Line {n}: Too many keywords; keep the list concise`

**Related:** [Academic Rules](../rules/academic.md)

---

## Preset Rule Mappings

### Standard (10 rules)

```
trailing-spaces
eof-newline
consecutive-blanks
heading-space
heading-blank-lines
heading-toc
list-marker-style
blockquote-space
code-fence-style
code-fence-spacing
```

### Documentation (12 rules)

```
(standard rules minus heading-toc)
heading-hierarchy
list-indent
unwrapped-code
```

### IEEE (18 rules)

```
All formatting rules
+ heading-numbering
+ figure-caption-format
+ table-caption-format
+ citation-format
+ reference-list-format
+ figure-reference
+ abstract-format
+ keywords-format
```

### Quality (7 rules)

```
trailing-spaces
eof-newline
heading-space
consecutive-blanks
heading-depth
long-paragraph
unwrapped-code
```

### Spellcheck (7 rules)

```
trailing-spaces
eof-newline
heading-space
consecutive-blanks
heading-depth
long-paragraph
english-spelling
chinese-spelling
```

---

## See Also

- [Rules Overview](../rules/overview.md) - Complete rules overview
- [Rules by Category](../rules/) - Category-specific documentation
- [API: Rules](../api/rules.md) - Rules programming interface
