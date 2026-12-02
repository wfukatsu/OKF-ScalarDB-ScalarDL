---
type: Product
title: ScalarDB Analytics Labs
description: Labs distribution of the new ScalarDB Analytics architecture as one command-line application.
resource: https://github.com/scalar-labs/scalardb-analytics-labs
tags:
- scalardb-analytics-labs
- product
- labs
status: draft
product: scalardb-analytics-labs
versions:
- 2026.11.24
latest_version: 2026.11.24
supported_versions:
- 2026.11.24
generated:
  by: process:okf-build/1.0.0
  at: '2026-12-02T02:37:53Z'
sources:
- id: scalardb-analytics-labs
  resource: https://github.com/scalar-labs/scalardb-analytics-labs/tree/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff
  title: ScalarDB Analytics Labs source repository
  author: process:scalar-labs/scalardb-analytics-labs
  last_modified: '2026-11-24T16:39:58Z'
---

# ScalarDB Analytics Labs

Labs distribution of the new ScalarDB Analytics architecture as one command-line application. The scalardb-analytics CLI runs read-only SQL across registered sources with an embedded DuckDB query engine and returns versioned JSON, and maintains a Physical Catalog and a reviewed Semantic Catalog that an external AI query agent uses to answer business questions with cited SQL. Separate from the Spark-based ScalarDB Analytics documented under the ScalarDB product.

## Versions

| Version | Release | Status | Concepts | Source |
|---|---|---|---|---|
| [2026.11.24 (latest)](./2026.11.24/index.md) | 2026.11.24 | released (Labs) | 21 | https://github.com/scalar-labs/scalardb-analytics-labs/tree/v2026.11.24 |

## How to pick a version

1. The product has no release branches. Every release is a calendar-versioned tag, `v<YYYY.M.D>`, and each tag is a version here, read at the tag. Match it to what `bin/scalardb-analytics version` prints; a build after a release prints that release's version plus build metadata (`2026.11.24+3.gabc1234`).
2. Commits on `main` after the newest tag are not in this bundle.

## Labs status

This is a **Labs** product: released, but an MVP of an architecture that is still being built. Every concept is `status: draft` and tagged `labs`. In the architecture documents, **[Planned]** marks accepted design direction that is **not implemented yet** — at the start of a paragraph, list item or table cell it covers that whole unit, and below a title it covers the whole document. Do not present a [Planned] capability as available.

## Relationship to ScalarDB Analytics

ScalarDB Analytics as documented under `products/scalardb/<version>/` (`scalardb-analytics/`) is the Spark-based product, an Enterprise option. Analytics Labs is a **separate distribution**: one command-line application with an embedded DuckDB query engine, a Physical Catalog, and a Semantic Catalog built with a language model and reviewed by a semantics owner, meant to be driven by an external AI query agent. Configuration, catalog model and CLI are not interchangeable between the two; do not answer a question about one from the other's documentation. Licensing, editions and pricing are not declared upstream for Labs, so the concepts carry no `editions`.
