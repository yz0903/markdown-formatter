---
scenario: course-notes
preset: writing
difficulty: basic
tags: [education, notes, writing]
---

# Real-World Scenario: Course Notes

## Context

Lecture notes from a computer science course, focusing on content preservation with minimal formatting changes.

## Input (Before Formatting)

```markdown
# CS 101: Introduction to Programming

## Lecture 1: Course Overview



### What We'll Learn

This course covers:

- Variables and data types
* Control structures
+ Functions and modules
- Arrays and lists



### Why This Matters

Programming is a fundamental skill.



## Lecture 2: Variables



### Declaring Variables

In Python:

x = 5
name = "Alice"

In JavaScript:

let x = 5;
let name = "Alice";



### Naming Conventions

Use descriptive names:

Good:
user_age = 25
total_price = 99.99

Bad:
x = 25
y = 99.99



## Lecture 3: Control Flow



### If Statements

Conditional logic:

if condition:
    do_something()
else:
    do_something_else()



### Loops

For loops:

for i in range(10):
    print(i)



## Summary

Key takeaways:

1. Variables store data
2. Control flow directs execution
3. Loops repeat code

Next week: Functions
```

## Output (After Formatting with writing preset)

```markdown
# CS 101: Introduction to Programming

## Lecture 1: Course Overview

### What We'll Learn

This course covers:

- Variables and data types
* Control structures
+ Functions and modules
- Arrays and lists

### Why This Matters

Programming is a fundamental skill.

## Lecture 2: Variables

### Declaring Variables

In Python:

```python
x = 5
name = "Alice"
```

In JavaScript:

```javascript
let x = 5;
let name = "Alice";
```

### Naming Conventions

Use descriptive names:

**Good:**
- `user_age = 25`
- `total_price = 99.99`

**Bad:**
- `x = 25`
- `y = 99.99`

## Lecture 3: Control Flow

### If Statements

Conditional logic:

```python
if condition:
    do_something()
else:
    do_something_else()
```

### Loops

For loops:

```python
for i in range(10):
    print(i)
```

## Summary

Key takeaways:

1. Variables store data
2. Control flow directs execution
3. Loops repeat code

Next week: Functions
```

## Applied Rules (Minimal - writing preset)

| Rule | Effect |
|------|--------|
| trailing-spaces | Removed trailing spaces |
| eof-newline | Added newline at end |
| heading-space | Fixed `#` spacing |

## What Was NOT Changed

| Aspect | Original | Reason |
|--------|----------|--------|
| Multiple blank lines | Preserved (max 2) | Pacing for notes |
| List markers | Mixed `*`, `+`, `-` kept | Different sections |
| List indentation | Varied | Preference |
| Heading hierarchy | No TOC | Not needed |
| Code block style | Mixed, some not fenced | Quick notes |

## Course Notes Best Practices

1. **Preserve Author's Style**: Notes are personal
2. **Minimal Formatting**: Fix only clear errors
3. **Code Blocks**: For longer code snippets
4. **Structure**: Use consistent headings
5. **Examples**: Show both good and bad code

## When to Use Different Presets

| Scenario | Preset |
|----------|--------|
| Quick notes | `writing` |
| Study guide | `standard` |
| Public course material | `documentation` |
| Lab manual | `github` |
| Online tutorial | `quality` |

## Template

```markdown
# [Course Name]

## Lecture 1: [Topic]

### Overview

Brief description...

### Key Concepts

- Concept 1
- Concept 2

### Examples

```python
# Code example
```

### Practice Problems

1. Problem 1
2. Problem 2

## Lecture 2: [Topic]

...
```

## Organizing Large Note Sets

### By Lecture

```markdown
# Course Notes

## Week 1

## Lecture 1
## Lecture 2
## Lecture 3

## Week 2

## Lecture 4
## Lecture 5
```

### By Topic

```markdown
# Course Notes

## Variables

## Lecture 1: Intro
## Lecture 4: Advanced

## Functions

## Lecture 3: Basics
## Lecture 5: Recursion
```

## Export Options

### PDF for Printing

```bash
pandoc notes.md -o notes.pdf
```

### Slides

```bash
pandoc notes.md -t beamer -o slides.pdf
```

### HTML for Web

```bash
pandoc notes.md -o notes.html
```

## Related Examples

- [Technical Blog Post](./01_technical_blog_post.md) - More formal
- [Research Paper](./04_research_paper.md) - Academic style
