---
scenario: technical-blog-post
preset: standard
difficulty: intermediate
tags: [blog, technical, tutorial]
---

# Real-World Scenario: Technical Blog Post

## Context

A technical blog post about a programming topic, formatted for web publication with clear structure and code examples.

## Input (Before Formatting)

```markdown
# Building a REST API with Python

Writing APIs is fun.



## Introduction

REST APIs are everywhere. This tutorial shows how to build one.

## Prerequisites

* Python 3.8+
* Flask installed
+ Basic Python knowledge



## Setup

Install Flask:

```bash
pip install flask
```

Create app.py:


```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/users', methods=['GET'])
def get_users():
    users = [
        {'id': 1, 'name': 'Alice'},
        {'id': 2, 'name': 'Bob'}
    ]
    return jsonify(users)

if __name__ == '__main__':
    app.run(debug=True)
```

Run the server:

python app.py

## Testing

Use curl to test:

curl http://localhost:5000/api/users

Or use Postman.

## Conclusion

Building APIs is fun!
```

## Output (After Formatting)

```markdown
# Building a REST API with Python

## Table of Contents

- [Introduction](#introduction)
- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Testing](#testing)
- [Conclusion](#conclusion)

## Introduction

REST APIs are everywhere. This tutorial shows how to build one.

## Prerequisites

- Python 3.8+
- Flask installed
- Basic Python knowledge

## Setup

Install Flask:

```bash
pip install flask
```

Create `app.py`:

```python
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/users', methods=['GET'])
def get_users():
    users = [
        {'id': 1, 'name': 'Alice'},
        {'id': 2, 'name': 'Bob'}
    ]
    return jsonify(users)

if __name__ == '__main__':
    app.run(debug=True)
```

Run the server:

```bash
python app.py
```

## Testing

Use `curl` to test:

```bash
curl http://localhost:5000/api/users
```

Or use Postman.

## Conclusion

Building APIs is fun!
```

## Applied Rules

| Rule | Effect |
|------|--------|
| trailing-spaces | Removed trailing spaces |
| eof-newline | Added newline at end |
| consecutive-blanks | Reduced multiple blank lines to 1 |
| heading-space | Ensured `#` has space after |
| heading-blank-lines | Added blank lines around headings |
| heading-toc | Generated table of contents |
| list-marker-style | Unified list markers to `-` |
| code-fence-style | Ensured ``` code fences |
| code-fence-spacing | Added blank lines around code blocks |
| unwrapped-code | ⚠️ Detected inline code needing backticks |

## Fixing the Warnings

The formatter detected unwrapped code. Let's fix it:

```markdown
Run the server:

```bash
python app.py
```
```

## Best Practices for Blog Posts

1. **Clear Structure**: Use H1 for title, H2 for main sections
2. **Code Blocks**: Always specify language for syntax highlighting
3. **Inline Code**: Use backticks for commands, variables, file names
4. **Lists**: Use consistent markers (standard preset uses `-`)
5. **TOC**: Auto-generated TOC helps navigation

## Publishing Checklist

- [ ] All code in fenced blocks with language specified
- [ ] Inline code wrapped in backticks
- [ ] Commands and file paths formatted
- [ ] Consistent list formatting
- [ ] Appropriate heading levels
- [ ] TOC generated for longer posts
