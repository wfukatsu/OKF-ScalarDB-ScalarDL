---
type: Documentation Section
title: ScalarDB PostgreSQL Frontend 3.20 — Reference
description: Directory listing for the `reference` section of the ScalarDB PostgreSQL Frontend 3.20 documentation.
resource: https://github.com/scalar-labs/scalardb-postgres-frontend/tree/1efb637582802786b61ac1d70f6f48ec345b61a9
tags:
- scalardb-postgres-frontend
- v3.20
- index
status: stable
product: scalardb-postgres-frontend
version: '3.20'
generated:
  by: process:okf-build/1.0.0
  at: '2026-11-30T06:35:44Z'
---

# Reference

ScalarDB PostgreSQL Frontend 3.20 reference material generated from the files that define the contract in the source repository.

## Concepts

- [Declared types in the frontend's metadata table](./type-encoding.md) — ScalarDB has no decimal type, no type modifiers and no metadata a client can attach to a column. So when a PostgreSQL client declares a type ScalarDB cannot hold as is, the frontend stores the value in a form that keeps it exact, under the...
