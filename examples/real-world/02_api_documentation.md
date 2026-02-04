---
scenario: api-documentation
preset: documentation
difficulty: advanced
tags: [api, documentation, technical]
---

# Real-World Scenario: API Documentation

## Context

API reference documentation for a REST API, requiring structured formatting, code examples, and proper hierarchy.

## Input (Before Formatting)

```markdown
# User Management API

API documentation for user endpoints.

## Overview

Base URL: https://api.example.com/v1

Authentication: Bearer token required

## Endpoints

### Get Users

List all users.

GET /users

Response:

```json
{
  "users": [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"}
  ]
}
```

### Create User

Create a new user.

POST /users

Request body:

{
  "name": "Charlie",
  "email": "charlie@example.com"
}

Response:

```json
{
  "id": 3,
  "name": "Charlie",
  "email": "charlie@example.com",
  "created_at": "2024-01-01T00:00:00Z"
}
```

### Get User by ID

Get a specific user.

GET /users/{id}

Path Parameters:

id - User ID (integer)

Response:

```json
{
  "id": 1,
  "name": "Alice",
  "email": "alice@example.com"
}
```

### Update User

Update user information.

PUT /users/{id}

Request body:

{
  "name": "Alice Updated",
  "email": "alice.new@example.com"
}

Response:

```json
{
  "id": 1,
  "name": "Alice Updated",
  "email": "alice.new@example.com",
  "updated_at": "2024-01-01T12:00:00Z"
}
```

### Delete User

Delete a user.

DELETE /users/{id}

Response:

204 No Content

## Error Responses

400 Bad Request
{
  "error": "Invalid input"
}

401 Unauthorized
{
  "error": "Missing or invalid token"
}

404 Not Found
{
  "error": "User not found"
}
```

## Output (After Formatting with documentation preset)

```markdown
# User Management API

## Table of Contents

- [Overview](#overview)
- [Endpoints](#endpoints)
  - [Get Users](#get-users)
  - [Create User](#create-user)
  - [Get User by ID](#get-user-by-id)
  - [Update User](#update-user)
  - [Delete User](#delete-user)
- [Error Responses](#error-responses)

## Overview

**Base URL**: `https://api.example.com/v1`

**Authentication**: Bearer token required

## Endpoints

### Get Users

List all users.

**Request**

```
GET /users
```

**Response**

```json
{
  "users": [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"}
  ]
}
```

### Create User

Create a new user.

**Request**

```
POST /users
```

```json
{
  "name": "Charlie",
  "email": "charlie@example.com"
}
```

**Response**

```json
{
  "id": 3,
  "name": "Charlie",
  "email": "charlie@example.com",
  "created_at": "2024-01-01T00:00:00Z"
}
```

### Get User by ID

Get a specific user.

**Request**

```
GET /users/{id}
```

**Path Parameters**

| Parameter | Type | Description |
|-----------|------|-------------|
| `id` | integer | User ID |

**Response**

```json
{
  "id": 1,
  "name": "Alice",
  "email": "alice@example.com"
}
```

### Update User

Update user information.

**Request**

```
PUT /users/{id}
```

```json
{
  "name": "Alice Updated",
  "email": "alice.new@example.com"
}
```

**Response**

```json
{
  "id": 1,
  "name": "Alice Updated",
  "email": "alice.new@example.com",
  "updated_at": "2024-01-01T12:00:00Z"
}
```

### Delete User

Delete a user.

**Request**

```
DELETE /users/{id}
```

**Response**

```
204 No Content
```

## Error Responses

| Status | Description | Response |
|--------|-------------|----------|
| `400` | Bad Request | `{"error": "Invalid input"}` |
| `401` | Unauthorized | `{"error": "Missing or invalid token"}` |
| `404` | Not Found | `{"error": "User not found"}` |

⚠️ Line 89: Possible unwrapped code (400 Bad Request)
```

## Applied Rules

| Rule | Effect |
|------|--------|
| heading-hierarchy | Validated proper heading structure |
| list-marker-style | Unified to `-` |
| list-indent | Standardized nested lists |
| code-fence-style | Ensured ``` style |
| code-fence-spacing | Added blank lines around code |
| unwrapped-code | Detected HTTP status codes needing formatting |

## API Documentation Best Practices

1. **Clear Structure**: Use consistent section organization
2. **Code Examples**: Show request/response in code blocks
3. **Tables**: Use tables for parameters and error codes
4. **Inline Code**: Format URLs, endpoints, HTTP methods
5. **TOC**: Auto-generated for navigation
6. **Hierarchy**: Proper H2/H3/H4 structure

## Recommended Fixes

Fix the unwrapped status codes:

```markdown
## Error Responses

| Status Code | Description | Example |
|-------------|-------------|---------|
| `400 Bad Request` | Invalid input | `{"error": "Invalid input"}` |
| `401 Unauthorized` | Missing/invalid token | `{"error": "Missing or invalid token"}` |
| `404 Not Found` | Resource not found | `{"error": "User not found"}` |
```

Or format as code:

```markdown
## Error Responses

### 400 Bad Request

Invalid request data.

```json
{
  "error": "Invalid input"
}
```

### 401 Unauthorized

Missing or invalid authentication token.

```json
{
  "error": "Missing or invalid token"
}
```
```

## Tools for API Docs

- **Swagger/OpenAPI**: Generate from OpenAPI specs
- **Slate**: Beautiful API documentation
- **Docusaurus**: Facebook's documentation platform
- **GitBook**: Collaborative documentation
