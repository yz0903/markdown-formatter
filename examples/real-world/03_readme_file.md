---
scenario: readme-file
preset: github
difficulty: basic
tags: [readme, github, project]
---

# Real-World Scenario: README File

## Context

A README file for an open-source project, optimized for GitHub rendering.

## Input (Before Formatting)

```markdown
# Awesome Project

A brief description.



## Features

* Feature one
+ Feature two
- Feature three



## Installation

npm install awesome-project



## Usage

```javascript
const awesome = require('awesome-project');

awesome.doSomething();
```



## Configuration

Create a config file:

```json
{
  "option": "value"
}
```



## Contributing

Pull requests welcome!



## License

MIT
```

## Output (After Formatting with github preset)

```markdown
# Awesome Project

A brief description.

## Features

- Feature one
- Feature two
- Feature three

## Installation

```bash
npm install awesome-project
```

## Usage

```javascript
const awesome = require('awesome-project');

awesome.doSomething();
```

## Configuration

Create a config file:

```json
{
  "option": "value"
}
```

## Contributing

Pull requests welcome!

## License

MIT
```

## Applied Rules

| Rule | Effect |
|------|--------|
| trailing-spaces | Removed trailing spaces |
| eof-newline | Added newline at end |
| consecutive-blanks | Reduced multiple blank lines to 1 |
| heading-space | Ensured `#` has space after |
| heading-blank-lines | Added blank lines around headings |
| list-marker-style | Unified list markers to `-` |
| list-indent | Standardized list indentation |
| code-fence-style | Ensured ``` style |
| code-fence-spacing | Added blank lines around code blocks |

## GitHub-Specific Features

### Task Lists

```markdown
## Roadmap

- [x] Initial release
- [ ] Add new features
- [ ] Write documentation
```

### Tables

```markdown
## Version Compatibility

| Node Version | Support |
|--------------|---------|
| 14.x | ✅ Tested |
| 16.x | ✅ Tested |
| 18.x | ✅ Tested |
```

### Alerts

```markdown
## Migration Guide

> [!IMPORTANT]
> Breaking changes in v2.0

> [!NOTE]
> Backup before migrating
```

### Emoji

```markdown
## Features

🚀 Fast performance
🔧 Easy configuration
📖 Well documented
```

### Relative Links

```markdown
## Documentation

- [Getting Started](docs/getting-started.md)
- [API Reference](docs/api.md)
- [Contributing](CONTRIBUTING.md)
```

## README Best Practices

1. **Project Name**: Clear, descriptive title
2. **Badges**: Build status, version, license
3. **Short Description**: What it does, why use it
4. **Installation**: Quick start commands
5. **Usage**: Basic examples
6. **Screenshots**: Visual demonstration
7. **Links**: Docs, issues, license, contributing

## Template Structure

```markdown
# [Project Name]

[![Build Status](badge.svg)]
[![Version](badge.svg)]

> Short description

## Features

- Feature 1
- Feature 2

## Installation

```bash
command here
```

## Usage

```javascript
// code here
```

## API

See [API.md](API.md)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md)

## License

MIT © [Your Name]
```

## Common Sections

- Title + Badges
- Short description
- Table of Contents (for long READMEs)
- Features
- Installation
- Usage
- Configuration
- API/CLI docs
- Examples
- Contributing
- Tests
- License
- Changelog
- Contact/Acknowledgments

## Length Guidelines

| README Size | Sections |
|--------------|----------|
| Small (plugins) | Title, Description, Install, Usage, License |
| Medium (libraries) | + Features, Configuration, API |
| Large (frameworks) | + TOC, Architecture, Contributing, Changelog |

## Related Examples

- [Technical Blog Post](./01_technical_blog_post.md)
- [API Documentation](./02_api_documentation.md)
