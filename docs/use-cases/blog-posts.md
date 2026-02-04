# Blog Posts

Guide to using markdown-formatter for blog posts and articles.

## Overview

Blog posts require consistent formatting but should preserve author style. The `standard` and `writing` presets are ideal for this use case.

## Quick Start

```bash
# Format blog post
markdown-formatter format post.md --preset standard

# Minimal formatting (preserve more style)
markdown-formatter format post.md --preset writing

# Generate TOC
markdown-formatter format post.md --preset standard --toc-style numbered
```

## Blog Post Presets

### Standard Preset

Best for most blog posts:

- ✅ Consistent spacing
- ✅ Heading formatting
- ✅ List normalization
- ✅ Code formatting
- ✅ TOC generation

```bash
markdown-formatter format post.md --preset standard
```

---

### Writing Preset

Minimal changes, preserves author style:

- ✅ Trailing spaces only
- ✅ EOF newline
- ✅ Basic heading spacing
- ✅ More lenient (2 blank lines allowed)

```bash
markdown-formatter format essay.md --preset writing
```

---

## Blog Post Structure

### Recommended Format

```markdown
# Post Title

Author: [Your Name]
Date: [Date]
Tags: [tag1, tag2, tag3]

## Introduction

Hook the reader...

## Main Content

### Subsection

Content here...

## Conclusion

Summary...

---

## Related Posts

- [Post 1](post1.md)
- [Post 2](post2.md)
```

---

## Best Practices

### 1. TOC for Long Posts

Generate TOC for posts with 3+ headings:

```bash
markdown-formatter format long-post.md --toc-style numbered
```

Result:

```markdown
# Long Post Title

## Table of Contents

1. [Introduction](#introduction)
2. [Main Content](#main-content)
    2.1. [Subsection](#subsection)
3. [Conclusion](#conclusion)

## Introduction

...
```

---

### 2. Code Blocks

Properly format code examples:

```markdown
To format content:

```bash
markdown-formatter format post.md
```

In Python:

```python
from markdown_formatter import FormatEngine

engine = FormatEngine()
result = engine.format(content)
```
```

The formatter ensures:
- Consistent fence style (backticks)
- Blank lines around code
- Proper spacing

---

### 3. Inline Code

Use inline code for:

- Command names: `` `markdown-formatter` ``
- File names: `` `post.md` ``
- Options: `` `--preset` ``
- Code snippets: `` `engine.format()` ``

```markdown
Use the `FormatEngine` class with the `format()` method.
```

---

### 4. Images and Figures

```markdown
![Alt text describing image](image.jpg)

**Figure 1:** Caption describing the image.
```

---

### 5. Quotes and Callouts

```markdown
> "Quote from someone."
> — Attribution

> **Note:** Important information for readers.

> **Pro Tip:** This is helpful advice.
```

---

### 6. Lists

Consistent list markers:

```markdown
## Key Points

- First point
- Second point
- Third point

## Steps

1. Do this first
2. Then this
3. Finally this
```

---

## Platform-Specific Tips

### GitHub Blog (Jekyll)

```bash
# Use GitHub preset (no TOC)
markdown-formatter format _posts/2024-01-01-post.md --preset github
```

Jekyll front matter:

```markdown
---
title: "Post Title"
date: 2024-01-01
tags: [tag1, tag2]
---

# Post Title

Content...
```

---

### Hugo

```bash
# Standard preset works well
markdown-formatter format content/post/post.md --preset standard
```

Hugo front matter:

```markdown
---
title: "Post Title"
date: 2024-01-01
tags: [tag1, tag2]
draft: false
---

# Post Title

Content...
```

---

### Ghost

```bash
# Standard preset
markdown-formatter format post.md --preset standard
```

Ghost markdown:

```markdown
# Post Title

Content...

![Image](image.jpg)

*Unsplash image*

> Quote for emphasis.
```

---

### Medium

Medium has its own editor. Format before pasting:

```bash
# Use writing preset (minimal changes)
markdown-formatter format article.md --preset writing
```

---

### WordPress

```bash
# Standard preset
markdown-formatter format post.md --preset standard
```

Then paste into WordPress editor with markdown plugin.

---

## Python API

### Batch Process Posts

```python
from pathlib import Path
from markdown_formatter import FormatEngine
from markdown_formatter.presets.definitions import get_preset, register_all_rules

engine = FormatEngine()
register_all_rules(engine)

config = get_preset("standard")

# Process all posts
for post_file in Path("_posts").glob("*.md"):
    content = post_file.read_text(encoding="utf-8")
    result = engine.format(content, **config)

    # Save formatted
    post_file.write_text(result.formatted, encoding="utf-8")

    print(f"Formatted {post_file.name}")
```

---

### Custom Blog Preset

```python
from markdown_formatter.presets.definitions import _create_preset

# Blog-specific preset
blog_preset = _create_preset(
    enabled_rules=[
        "trailing-spaces",
        "eof-newline",
        "heading-space",
        "heading-blank-lines",
        "heading-toc",
        "list-marker-style",
        "code-fence-style",
        "code-fence-spacing",
    ],
    toc_min_headings=3,
    toc_max_depth=3,
    toc_style="numbered",
    toc_title="## Contents",
    max_consecutive_blank_lines=2,  # More lenient
)

# Use it
result = engine.format(post_content, **blog_preset)
```

---

## Workflows

### Before Publishing

```bash
# 1. Check for issues
markdown-formatter format post.md --check --preset standard

# 2. Format
markdown-formatter format post.md --preset standard

# 3. Review changes
git diff post.md

# 4. Commit
git add post.md
git commit -m "blog: format post"
```

---

### Scheduled Publishing

```python
import datetime
from pathlib import Path

def create_post(title: str, content: str):
    """Create a new blog post with timestamp."""
    date = datetime.datetime.now()
    slug = title.lower().replace(" ", "-")
    filename = f"_posts/{date.strftime('%Y-%m-%d')}-{slug}.md"

    # Format content
    engine = FormatEngine()
    register_all_rules(engine)
    result = engine.format(content, **get_preset("standard"))

    # Write with Jekyll front matter
    front_matter = f"""---
title: "{title}"
date: {date.strftime('%Y-%m-%d')}
tags: []
---

"""
    Path(filename).write_text(front_matter + result.formatted)
    print(f"Created {filename}")

# Usage
create_post(
    "My New Post",
    "# My New Post\n\nContent here..."
)
```

---

## SEO Optimization

### Headings

```markdown
# Post Title (H1 - main title)

## Introduction (H2)

## Main Section (H2)

### Subsection (H3)

#### Detail (H4 - avoid going deeper)
```

---

### Meta Description

```markdown
---
title: "Post Title"
description: "Brief summary for SEO"
---

# Post Title
```

---

### URL Slugs

```markdown
---
slug: "my-post-url"
---

# Post Title
```

Use descriptive, URL-friendly slugs.

---

## Examples

### Tutorial Post

```markdown
# How to Use markdown-formatter

## Introduction

markdown-formatter is a tool for formatting...

## Prerequisites

- Python 3.11+
- pip

## Installation

```bash
pip install markdown-formatter
```

## Basic Usage

### Format a File

```bash
markdown-formatter format document.md
```

### Using Presets

```bash
markdown-formatter format document.md --preset standard
```

## Conclusion

Now you know how to use markdown-formatter!
```

---

### Listicle Post

```markdown
# 10 Tips for Better Markdown

## Introduction

Here are 10 tips...

## 1. Use Consistent Headings

Always use proper spacing...

## 2. Format Code Blocks

Use proper fence styles...

## 10. Check Your Work

Always validate...

## Conclusion

These tips will help...
```

---

## See Also

- [CLI Reference](../api/cli.md) - Command-line usage
- [Presets](../api/presets.md) - Preset configurations
- [Blog Post Example](../../examples/real-world/01_technical_blog_post.md) - Complete example
