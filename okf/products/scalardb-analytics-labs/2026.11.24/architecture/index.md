---
type: Documentation Section
title: ScalarDB Analytics Labs 2026.11.24 — Architecture
description: Directory listing for the `architecture` section of the ScalarDB Analytics Labs 2026.11.24 documentation.
resource: https://github.com/scalar-labs/scalardb-analytics-labs/tree/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff
tags:
- scalardb-analytics-labs
- v2026.11.24
- index
status: draft
product: scalardb-analytics-labs
version: 2026.11.24
generated:
  by: process:okf-build/1.0.0
  at: '2026-12-02T02:37:53Z'
---

# Architecture

ScalarDB Analytics Labs 2026.11.24 reference material generated from the files that define the contract in the source repository.

## Concepts

- [Application](./application.md) — The application is what a user starts. It composes the Physical Catalog, the Semantic Catalog, the Query Engine, and connectors into one product in one user process, without a separate catalog process or product server. [Planned] It also...
- [Physical Catalog](./physical-catalog.md) — The Physical Catalog records which source databases are registered as logical data sources and what their schemas contain, so that a Query Engine can bind names and types without first connecting to each source. It holds only what query...
- [Query Engine](./query-engine.md) — The Query Engine embeds DuckDB in the application process and presents SQL execution as a product-owned capability. Its public data-plane contract is an Apache Arrow stream. The boundary keeps JDBC and DuckDB-specific types out of...
- [ScalarDB Analytics Labs architecture](./architecture.md) — The system-wide mental model of the new ScalarDB Analytics architecture and the architectural units it is made of.
- [ScalarDB Analytics Labs glossary](./glossary.md) — The terms the ScalarDB Analytics Labs documentation uses, and what each one means.
- [Semantic Catalog](./semantic-catalog.md) — The Semantic Catalog records the knowledge a Query Agent needs to combine data from different sources correctly, together with the material needed to judge whether that knowledge can be trusted. It builds that knowledge as candidates,...
