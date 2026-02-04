# CI/CD Integration

Guide to integrating markdown-formatter into CI/CD pipelines.

## Overview

markdown-formatter integrates seamlessly with CI/CD pipelines to:
- Check documentation formatting
- Enforce style consistency
- Generate SARIF reports
- Prevent formatting issues from reaching production

## GitHub Actions

### Basic Workflow

```yaml
name: Lint Markdown

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install markdown-formatter
        run: pip install markdown-formatter

      - name: Check Markdown formatting
        run: |
          markdown-formatter format **/*.md --check --preset standard

      - name: Upload SARIF
        if: always()
        run: |
          markdown-formatter format **/*.md --format sarif --output results.sarif

      - name: Upload to GitHub Security
        uses: github/codeql-action/upload-sarif@v2
        with:
          sarif_file: results.sarif
```

---

### With Auto-Fix

```yaml
name: Format and Check Markdown

on:
  push:
    branches: [main]

jobs:
  format:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install markdown-formatter
        run: pip install markdown-formatter

      - name: Format Markdown files
        run: |
          markdown-formatter format **/*.md --preset standard

      - name: Commit formatted files
        run: |
          git config --local user.email "action@github.com"
          git config --local user.name "GitHub Action"
          git add **/*.md
          git diff --quiet && git diff --staged --quiet || git commit -m "style: format markdown"

      - name: Push changes
        uses: ad-m/github-push-action@master
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
```

---

### Documentation Check

```yaml
name: Check Documentation

on: [push, pull_request]

jobs:
  docs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install markdown-formatter
        run: pip install markdown-formatter

      - name: Check documentation formatting
        run: |
          markdown-formatter format docs/**/*.md --check --preset documentation

      - name: Check README
        run: |
          markdown-formatter format README.md --check --preset github
```

---

### Academic Paper Check

```yaml
name: Validate Paper

on: [push, pull_request]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install markdown-formatter
        run: pip install markdown-formatter

      - name: Validate IEEE paper
        run: |
          markdown-formatter format papers/ieee-paper.md --check --preset ieee

      - name: Validate APA paper
        run: |
          markdown-formatter format papers/apa-paper.md --check --preset apa
```

---

## GitLab CI

### Basic Pipeline

```yaml
# .gitlab-ci.yml
lint:
  image: python:3.11
  script:
    - pip install markdown-formatter
    - markdown-formatter format **/*.md --check --preset standard
  allow_failure: false

lint:docs:
  image: python:3.11
  script:
    - pip install markdown-formatter
    - markdown-formatter format docs/**/*.md --check --preset documentation

format:
  image: python:3.11
  script:
    - pip install markdown-formatter
    - markdown-formatter format **/*.md --preset standard
    - git add **/*.md
    - git diff --quiet && git diff --staged --quiet || git commit -m "style: format markdown"
  only:
    - main
```

---

### With SARIF Upload

```yaml
lint:
  image: python:3.11
  script:
    - pip install markdown-formatter
    - markdown-formatter format **/*.md --format sarif --output results.sarif
  artifacts:
    reports:
      sast: results.sarif
    paths:
      - results.sarif
```

---

## Pre-commit Hooks

### Install Pre-commit

```bash
pip install pre-commit
```

---

### Configuration

Create `.pre-commit-config.yaml`:

```yaml
repos:
  - repo: https://github.com/your-org/markdown-formatter
    rev: v0.1.0
    hooks:
      - id: markdown-formatter
        name: Format Markdown (standard)
        files: \.md$
        args: [--preset, standard]

      - id: markdown-formatter
        name: Check Markdown (quality)
        files: (README|CHANGELOG)\.md$
        args: [--check, --preset, quality]

      - id: markdown-formatter
        name: Format Documentation
        files: ^docs/.*\.md$
        args: [--preset, documentation]
```

---

### Install Hooks

```bash
pre-commit install
```

---

### Run Manually

```bash
# Run on all files
pre-commit run --all-files

# Run on specific files
pre-commit run README.md
```

---

## Concourse CI

### Basic Pipeline

```yaml
resources:
  - name: repo
    type: git
    source:
      uri: https://github.com/your-org/repo.git

jobs:
  - name: lint
    public: true
    plan:
      - get: repo
        trigger: true
      - task: lint-markdown
        config:
          platform: linux
          image_resource:
            type: registry-image
            source:
              repository: python
              tag: "3.11"
          inputs:
            - name: repo
          run:
            path: repo
            dir: repo
          params:
            COMMAND: markdown-formatter format **/*.md --check
          args:
            - pip install markdown-formatter
            - markdown-formatter format **/*.md --check
```

---

## Azure Pipelines

### Basic Pipeline

```yaml
trigger:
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
      markdown-formatter format **/*.md --format sarif --output results.sarif
    displayName: 'Generate SARIF'
    condition: always()

  - publish: results.sarif
    artifact: sarif
    displayName: 'Publish SARIF'
```

---

## CircleCI

### Basic Config

```yaml
version: 2.1

jobs:
  lint:
    docker:
      - image: python:3.11
    steps:
      - checkout
      - run:
          name: Install markdown-formatter
          command: pip install markdown-formatter
      - run:
          name: Check Markdown
          command: markdown-formatter format **/*.md --check --preset standard
      - store_artifacts:
          path: results.sarif
          destination: sarif-results

workflows:
  lint-workflow:
    jobs:
      - lint
```

---

## Jenkins

### Jenkinsfile

```groovy
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh 'pip install markdown-formatter'
            }
        }

        stage('Lint') {
            steps {
                sh 'markdown-formatter format **/*.md --check --preset standard'
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'results.sarif', allowEmptyArchive: true
        }
    }
}
```

---

## SARIF Integration

### What is SARIF?

SARIF (Static Analysis Results Interchange Format) is a standard format for static analysis tool results. GitHub, GitLab, and Azure DevOps support SARIF uploads.

---

### Generate SARIF

```bash
markdown-formatter format **/*.md --format sarif --output results.sarif
```

---

### GitHub Security Tab

Automatically upload to GitHub Security tab:

```yaml
- name: Generate SARIF
  run: markdown-formatter format **/*.md --format sarif --output results.sarif

- name: Upload to GitHub Security
  uses: github/codeql-action/upload-sarif@v2
  with:
    sarif_file: results.sarif
```

Results appear in your repo's Security tab:

![Security Tab](https://github.com/your-org/repo/security)

---

### GitLab Security

```yaml
lint:
  script:
    - markdown-formatter format **/*.md --format sarif --output gl-sast-report.json
  artifacts:
    reports:
      sast: gl-sast-report.json
```

---

### Azure DevOps

```yaml
- script: |
    markdown-formatter format **/*.md --format sarif --output results.sarif
  displayName: 'Generate SARIF'

- publish: results.sarif
  artifact: sarif
  displayName: 'Publish SARIF'

- task: PublishBuildArtifacts@1
  inputs:
    PathtoPublish: results.sarif
    ArtifactName: sarif
```

---

## Docker Integration

### Dockerfile

```dockerfile
FROM python:3.11

RUN pip install markdown-formatter

WORKDIR /docs

COPY . .

# Check formatting
RUN markdown-formatter format **/*.md --check --preset documentation

# Default command
CMD ["markdown-formatter", "format", "**/*.md", "--preset", "documentation"]
```

---

### Docker Compose

```yaml
version: '3.8'

services:
  lint:
    build: .
    volumes:
      - .:/docs
    command: markdown-formatter format **/*.md --check --preset documentation
```

---

### Run

```bash
# Build and run
docker-compose up

# Or directly
docker build -t markdown-lint .
docker run -v $(pwd):/docs markdown-lint
```

---

## Kubernetes

### CronJob for Periodic Checks

```yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: markdown-lint
spec:
  schedule: "0 0 * * *"  # Daily at midnight
  jobTemplate:
    spec:
      template:
        spec:
          containers:
          - name: markdown-lint
            image: python:3.11
            command:
            - /bin/sh
            - -c
            - |
              pip install markdown-formatter
              markdown-formatter format **/*.md --check --preset standard
            volumeMounts:
            - name: repo
              mountPath: /repo
          volumes:
          - name: repo
            configMap:
              name: repo-content
          restartPolicy: OnFailure
```

---

## Advanced Patterns

### Monorepo with Multiple Presets

```yaml
name: Lint All Markdown

on: [push, pull_request]

jobs:
  lint:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        preset:
          - { name: docs, preset: documentation, path: docs/**/*.md }
          - { name: blog, preset: standard, path: blog/**/*.md }
          - { name: papers, preset: ieee, path: papers/**/*.md }
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: '3.11'
      - run: pip install markdown-formatter
      - name: Lint with ${{ matrix.preset.name }}
        run: |
          markdown-formatter format ${{ matrix.preset.path }} --check --preset ${{ matrix.preset.preset }}
```

---

### Conditional Formatting

```yaml
- name: Check if Markdown changed
  id: changed
  run: |
    if git diff --name-only HEAD~1 | grep -q '\.md$'; then
      echo "changed=true" >> $GITHUB_OUTPUT
    fi

- name: Format Markdown
  if: steps.changed.outputs.changed == 'true'
  run: |
    markdown-formatter format **/*.md --preset standard
```

---

### Parallel Linting

```yaml
jobs:
  lint:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        file:
          - README.md
          - CONTRIBUTING.md
          - docs/**/*.md
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
      - run: pip install markdown-formatter
      - name: Lint ${{ matrix.file }}
        run: markdown-formatter format ${{ matrix.file }} --check
```

---

## See Also

- [CLI Reference](../api/cli.md) - Command-line options
- [Exporters API](../api/exporters.md) - Export formats
- [Technical Documentation](./technical-docs.md) - Documentation workflow
