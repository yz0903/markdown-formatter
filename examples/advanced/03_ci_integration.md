---
scenario: ci-integration
difficulty: advanced
tags: [advanced, ci-cd, automation]
---

# Advanced Usage: CI/CD Integration

## Overview

Integrate markdown-formatter into your CI/CD pipeline for automated quality checks.

## GitHub Actions

### Basic Check

```yaml
# .github/workflows/markdown-check.yml
name: Markdown Check

on:
  push:
    branches: [main, develop]
  pull_request:

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install markdown-formatter
        run: pip install markdown-formatter

      - name: Check Markdown formatting
        run: |
          markdown-formatter format **/*.md --check --preset standard

      - name: Comment PR with results
        if: github.event_name == 'pull_request'
        uses: actions/github-script@v6
        with:
          github-token: ${{ secrets.GITHUB_TOKEN }}
          script: |
            # Read check results and comment on PR
            gh pr comment ${{ github.event.pull_request.number }} --body "Formatting check completed."
```

### Auto-Format and Commit

```yaml
# .github/workflows/auto-format.yml
name: Auto-Format Markdown

on:
  push:
    branches: [main]

jobs:
  format:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install markdown-formatter
        run: pip install markdown-formatter

      - name: Format all Markdown
        run: markdown-formatter format **/*.md --preset standard

      - name: Commit changes
        run: |
          git config --local user.name 'GitHub Actions'
          git config --local user.email 'actions@github.com'
          git add **/*.md
          git diff --staged --quiet || exit 0  # Exit if no changes
          git commit -m "Auto-format Markdown [skip ci]"
          git push
```

### Quality Report

```yaml
# .github/workflows/quality-report.yml
name: Markdown Quality Report

on:
  pull_request:
    types: [opened, synchronize]

jobs:
  quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install markdown-formatter
        run: pip install markdown-formatter

      - name: Generate quality report
        run: |
          markdown-formatter format **/*.md \
            --check \
            --preset quality \
            --format markdown \
            --output quality-report.md

      - name: Upload report
        uses: actions/upload-artifact@v3
        with:
          name: quality-report
          path: quality-report.md

      - name: Comment on PR
        uses: actions/github-script@v6
        with:
          github-token: ${{ secrets.GITHUB_TOKEN }}
          script: |
            report=$(cat quality-report.md)
            gh pr comment ${{ github.event.pull_request.number }} --body "$report"
```

## GitLab CI

### Basic Pipeline

```yaml
# .gitlab-ci.yml
stages:
  - test
  - format

markdown:format:
  stage: format
  image: python:3.11
  script:
    - pip install markdown-formatter
    - markdown-formatter format **/*.md --preset standard
  only:
    - merge_requests
    - main

markdown:check:
  stage: test
  image: python:3.11
  script:
    - pip install markdown-formatter
    - markdown-formatter format **/*.md --check --preset standard
  allow_failure: false
```

### Auto-Merge Pipeline

```yaml
# .gitlab-ci.yml
stages:
  - lint
  - format
  - test

lint:markdown:
  stage: lint
  image: python:3.11
  script:
    - pip install markdown-formatter
    - markdown-formatter format **/*.md --check --preset quality
  artifacts:
    reports:
      format: markdown-formatter-report.json

format:markdown:
  stage: format
  image: python:3.11
  script:
    - pip install markdown-formatter
    - markdown-formatter format **/*.md --preset standard
    - git add **/*.md
    - |
      git diff --staged --quiet || exit 0
      git commit -m "Auto-format Markdown"
      git push origin $CI_COMMIT_BRANCH
  only:
    - main
  when: on_success
```

## Pre-commit Hooks

### Local Setup

```bash
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/your-org/markdown-formatter
    rev: v1.0.0
    hooks:
      - id: markdown-formatter
        name: Format Markdown
        entry: markdown-formatter format **/*.md --preset standard
        language: python
        additional_dependencies:
          - markdown-formatter
```

### Manual Hook Script

```bash
# .git/hooks/pre-commit
#!/bin/bash

# Auto-format markdown files
echo "Checking Markdown formatting..."

# Check formatting
markdown-formatter format **/*.md --check --preset standard

if [ $? -ne 0 ]; then
    echo "❌ Markdown formatting issues found!"
    echo "Run: markdown-formatter format **/*.md --preset standard"
    exit 1
fi

echo "✅ Markdown formatting OK"
exit 0
```

```bash
# Make executable
chmod +x .git/hooks/pre-commit
```

## Docker Integration

### Dockerfile

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "-m", "markdown_formatter", "format", "**/*.md", "--check", "--preset", "standard"]
```

### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  markdown-check:
    build: .
    volumes:
      - .:/docs
    command: markdown-formatter format **/*.md --check --preset quality
```

### Running

```bash
# Build and run
docker-compose up --build

# Check formatting
docker-compose run markdown-formatter format **/*.md --check
```

## Jenkins Pipeline

### Declarative Pipeline

```groovy
// Jenkinsfile
pipeline {
    agent any

    stages {
        stage('Check Markdown') {
            steps {
                sh 'pip install markdown-formatter'
                sh 'markdown-formatter format **/*.md --check --preset standard'
            }
        }

        stage('Generate Report') {
            steps {
                sh '''
                  markdown-formatter format **/*.md \
                    --preset quality \
                    --format markdown \
                    --output markdown-report.md
                '''
                archiveArtifacts 'markdown-report.md'
            }
        }
    }

    post {
        always {
            cleanWs()
        }
    }
}
```

## Azure Pipelines

```yaml
# azure-pipelines.yml
trigger:
- main

pr:
- main

pool:
  vmImage: 'ubuntu-latest'

steps:
- task: UsePythonVersion@0
  inputs:
    versionSpec: '3.11'

- script: |
    pip install markdown-formatter
  displayName: 'Install markdown-formatter'

- script: |
    markdown-formatter format **/*.md --check --preset standard
  displayName: 'Check Markdown formatting'

- script: |
    markdown-formatter format **/*.md \
      --preset quality \
      --format markdown \
      --output $(Build.ArtifactStagingDirectory)/quality-report.md
  displayName: 'Generate quality report'

- publish: $(Build.ArtifactStagingDirectory)/quality-report.md
  artifact: markdown-quality-report
```

## CircleCI

```yaml
# .circleci/config.yml
version: 2.1

orbs:
  python: circleci/python@2.0.6

jobs:
  check-markdown:
    docker:
      - image: cimg/python:3.11

    steps:
      - checkout

      - run:
          name: Install markdown-formatter
          command: |
            pip install markdown-formatter

      - run:
          name: Check formatting
          command: |
            markdown-formatter format **/*.md --check --preset standard

      - store_test_results:
          path: test-results

      - store_artifacts:
          path: markdown-report.md
          destination: markdown-quality
```

## Travis CI

```yaml
# .travis.yml
language: python

python:
  - '3.11'

install:
  - pip install markdown-formatter

script:
  - markdown-formatter format **/*.md --check --preset standard

after_success:
  - markdown-formatter format **/*.md --preset documentation
  - |
    if [ "$TRAVIS_PULL_REQUEST" = "false" ]; then
      git commit -am "Auto-format Markdown [skip ci]"
      git push
    fi
```

## Bitbucket Pipelines

```yaml
# bitbucket-pipelines.yml
image: python:3.11

pipelines:
  branches:
    main:
      - step:
          name: Check Markdown
          script:
            - pip install markdown-formatter
            - markdown-formatter format **/*.md --check --preset standard

      - step:
          name: Auto-format (on main only)
          script:
            - markdown-formatter format **/*.md --preset standard
            - git add **/*.md
            - |
              git diff --staged --quiet || exit 0
              git commit -m "Auto-format Markdown"
              git push
          condition:
            changesets:
              compareType: SOURCE
```

## Quality Gates

### Failing the Build

All CI systems will fail the build if issues are found:

```bash
# Exit code is non-zero if issues found
markdown-formatter format **/*.md --check

# In CI, this fails the pipeline
if [ $? -ne 0 ]; then
    exit 1
fi
```

### Allowing Some Rules

```bash
# Check but don't fail on spelling
markdown-formatter format **/*.md \
  --enable heading-depth \
  --enable long-paragraph \
  --enable english-spelling || true  # Don't fail on spelling
```

## Best Practices

1. **Check Mode**: Use `--check` in CI, don't modify files
2. **Separate Job**: Format in one job, check in another
3. **Presets**: Use appropriate preset (quality, strict, academic)
4. **Reports**: Generate reports for review
5. **Auto-fix**: Only auto-fix on main branch, not on PRs

## Troubleshooting

### CI Fails Locally But Passes in CI

```bash
# Check local version
markdown-formatter --version

# Check CI environment
python --version
pip list | grep markdown-formatter
```

### Performance Issues

```bash
# Limit files checked
markdown-formatter format docs/**/*.md --check

# Or use specific directories
markdown-formatter format docs/guide/ docs/api/ --check
```

### See Also

- [Python API Usage](./02_python_api_usage.md)
- [Batch Processing](./04_batch_processing.md)
- [Custom Rules](./01_custom_rules.md)
