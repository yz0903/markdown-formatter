---
preset: documentation
description: Full documentation preset with hierarchy validation and TOC
rules: 12
difficulty: intermediate
tags: [preset, documentation, toc, hierarchy]
---

# Documentation Preset Example

## Preset Description

The `documentation` preset is designed for comprehensive technical documentation. It includes all formatting rules from the `standard` preset plus additional rules for validating document structure.

## Enabled Rules

| Rule ID | Category | Description |
|---------|----------|-------------|
| trailing-spaces | whitespace | Remove trailing spaces |
| eof-newline | whitespace | Ensure file ends with newline |
| consecutive-blanks | whitespace | Limit blank lines to 1 |
| heading-space | heading | Ensure space after # |
| heading-blank-lines | heading | Standardize blank lines around headings |
| **heading-hierarchy** | heading | **Validate heading level jumps** |
| **heading-toc** | heading | **Generate table of contents** |
| list-marker-style | list | Unify list markers to `-` |
| **list-indent** | list | **Standardize list indentation** |
| blockquote-space | blockquote | Ensure space after > |
| code-fence-style | code | Unify code fence style |
| code-fence-spacing | code | Add blank lines around code blocks |
| **unwrapped-code** | code | **Detect code needing blocks** |

## Differences from Standard

| Feature | standard | documentation |
|---------|----------|---------------|
| TOC generation | ✅ | ✅ |
| List indentation | ❌ | ✅ |
| Heading hierarchy check | ❌ | ✅ |
| Unwrapped code detection | ❌ | ✅ |
| Max TOC depth | 3 | 3 |
| Blank lines limit | 1 | 1 |

## Input Example

```markdown
# API Documentation

## Overview

This API provides access to the data.

### Authentication

#### Required

All requests need authentication.

##### Bearer Token

Use JWT tokens.

## Endpoints

### GET /users

List users.

### POST /users

Create user.

```python
def create_user():
    return User()
```

Run command curl command to test.
```

## Output Example

```markdown
# API Documentation

## Table of Contents

- [Overview](#overview)
- [Authentication](#authentication)
  - [Required](#required)
    - [Bearer Token](#bearer-token)
- [Endpoints](#endpoints)
  - [GET /users](#get-users)
  - [POST /users](#post-users)

## Overview

This API provides access to the data.

## Authentication

### Required

All requests need authentication.

#### Bearer Token

Use JWT tokens.

## Endpoints

### GET /users

List users.

### POST /users

Create user.

```python
def create_user():
    return User()
```

⚠️ Line 27: Possible unwrapped command

## Configuration

```python
{
    "enabled_rules": [
        "trailing-spaces",
        "eof-newline",
        "consecutive-blanks",
        "heading-space",
        "heading-blank-lines",
        "heading-hierarchy",
        "heading-toc",
        "list-marker-style",
        "list-indent",
        "blockquote-space",
        "code-fence-style",
        "code-fence-spacing",
        "unwrapped-code"
    ],
    "list_marker": "-",
    "list_indent_size": 2,
    "toc_min_headings": 3,
    "toc_max_depth": 3,
    "toc_style": "simple"
}
```

## Use Cases

- **API Documentation**: REST/GraphQL API docs
- **Technical Guides**: Step-by-step tutorials
- **Software Manuals**: User guides and manuals
- **Internal Docs**: Team documentation
- **Knowledge Bases**: Company wikis

## When to Use

- Writing comprehensive technical documentation
- Need hierarchical structure validation
- Want consistent list formatting
- Need TOC generation
- Detecting missing code blocks

## Best Practices

1. **Heading Hierarchy**: Use proper heading levels (H1 → H2 → H3)
2. **List Indentation**: Use 2-space indentation for nested lists
3. **Code Blocks**: Always wrap code in appropriate blocks
4. **TOC Position**: Place TOC after first heading for better UX

## Related Presets

- [standard](./01_standard.md) - Simpler, without hierarchy checks
- [github](./03_github.md) - Optimized for GitHub/GitLab
- [strict](./06_strict.md) - All formatting rules, no checks
