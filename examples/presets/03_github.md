---
preset: github
description: GitHub Flavored Markdown style
rules: 10
difficulty: basic
tags: [preset, github, gfm]
---

# GitHub Preset Example

## Preset Description

The `github` preset is optimized for GitHub Flavored Markdown (GFM). It includes essential formatting rules without table of contents generation, making it ideal for README files and GitHub-hosted documentation.

## Enabled Rules

| Rule ID | Category | Description |
|---------|----------|-------------|
| trailing-spaces | whitespace | Remove trailing spaces |
| eof-newline | whitespace | Ensure file ends with newline |
| consecutive-blanks | whitespace | Limit blank lines to 1 |
| heading-space | heading | Ensure space after # |
| heading-blank-lines | heading | Standardize blank lines around headings |
| list-marker-style | list | Unify list markers to `-` |
| list-indent | list | Standardize list indentation |
| blockquote-space | blockquote | Ensure space after > |
| code-fence-style | code | Unify code fence style |
| code-fence-spacing | code | Add blank lines around code blocks |

## Differences from Standard

| Feature | standard | github |
|---------|----------|--------|
| TOC generation | ✅ | ❌ (GitHub generates its own) |
| List indentation | ❌ | ✅ (GitHub-specific) |
| Heading hierarchy | ❌ | ❌ |
| Blank lines limit | 1 | 1 |

## Input Example

```markdown
# Project Name

A great project.

## Features

* Feature one
+ Feature two
- Feature three

### Details

#### Subdetails

## Installation

```bash
npm install
```

## Usage

>Important note
Follow steps:
1. Step one
2. Step two
```

## Output Example

```markdown
# Project Name

A great project.

## Features

- Feature one
- Feature two
- Feature three

### Details

#### Subdetails

## Installation

```bash
npm install
```

## Usage

> Important note
> Follow steps:

1. Step one
2. Step two

```

## GitHub-Specific Features

### Task Lists

```markdown
- [x] Completed task
- [ ] Pending task
- [ ] Another task
```

### Tables

```markdown
| Header 1 | Header 2 |
|----------|----------|
| Data 1   | Data 2   |
```

### Alerts

```markdown
> [!NOTE]
> Useful information

> [!WARNING]
> Warning message
```

### Emoji Support

```
:rocket: :sparkles: :book:
```

## Configuration

```python
{
    "enabled_rules": [
        "trailing-spaces",
        "eof-newline",
        "consecutive-blanks",
        "heading-space",
        "heading-blank-lines",
        "list-marker-style",
        "list-indent",
        "blockquote-space",
        "code-fence-style",
        "code-fence-spacing"
    ],
    "list_marker": "-",
    "list_indent_size": 2,
    "code_fence_style": "```"
}
```

## Use Cases

- **README Files**: Project landing pages
- **GitHub Wikis**: Collaborative documentation
- **Pull Request Descriptions**: Clear PR communication
- **Issue Templates**: Structured issue reporting
- **GitHub Actions Documentation**: Workflow docs

## When to Use

- Writing GitHub-hosted documentation
- Creating README files
- Want GitHub-compatible formatting
- Don't need TOC generation
- Collaborating on GitHub/GitLab

## Best Practices

1. **No TOC Needed**: GitHub's automatic TOC is sufficient
2. **Relative Links**: Use `./path/to/file` for internal links
3. **Code Blocks**: Specify language for syntax highlighting
4. **Task Lists**: Use checkboxes for progress tracking
5. **Tables**: Keep tables simple (GitHub limits)

## Related Presets

- [standard](./01_standard.md) - Similar but with TOC
- [documentation](./02_documentation.md) - More comprehensive
- [strict](./06_strict.md) - All rules enabled
