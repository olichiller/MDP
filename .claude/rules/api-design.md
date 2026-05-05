---
description: API design conventions
globs: ["src/api/**", "src/routes/**"]
alwaysApply: false
---

# API Design

> Placeholder.

- _e.g. REST endpoints use plural nouns: `/users`, not `/user`._
- _e.g. All responses wrap data in `{ data, error }` envelope._
- _e.g. Validate with zod at the boundary; trust the type system inside._
