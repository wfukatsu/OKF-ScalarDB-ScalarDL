---
type: Documentation Section
title: ScalarDB Analytics Labs 2026.11.24 — Semantic Catalog
description: Directory listing for the `architecture/semantic-catalog` section of the ScalarDB Analytics Labs 2026.11.24 documentation.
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

# Semantic Catalog

ScalarDB Analytics Labs 2026.11.24 reference material generated from the files that define the contract in the source repository.

## Concepts

- [Catalog Snapshot](./catalog-snapshot.md) — A Catalog Snapshot is what consumers read: the whole catalog of one domain as derived from the log up to one commit. This document explains which Facts it presents, how it selects one Fact per Fact Address, what the Query Agent receives...
- [Generators and generation strategy](./generators.md) — A Generator holds one interpretation or check rule and produces candidates, with validation results, from what it reads. The generation strategy decides what each run aims at and why construction stops. This document explains the contract...
- [Languages in the Semantic Catalog](./languages.md) — One Semantic Catalog serves a team whose members read different languages, such as a team that works mainly in Japanese with members who read only English. This document explains how language runs through the Semantic Catalog: what a...
- [Semantic Catalog construction](./construction.md) — Construction turns inputs into confirmed knowledge. An input arrives, Generators produce candidates, the Semantic Catalog accepts them, the user policy chooses a confirmation path, and the deciding party judges what the policy sends to a...
- [Semantic Catalog glossary](./glossary.md) — This glossary defines the terms used only inside the Semantic Catalog. Each entry names the document that explains the term in context.
- [Semantic Catalog public API](./public-api.md) — The public API is the set of operations and reads the semantic-catalog module exposes to the application. The application reaches it from the CLI, the Agent Skill, and later interfaces. The Query Agent never calls it directly, but what it...
- [Semantic Catalog record model](./record-model.md) — This document explains what the Semantic Catalog records: the structure of knowledge, the log, identity, Fact states, and validation results. Its terms are introduced in ../semantic-catalog.md. How the Catalog Snapshot is derived from...
- [Semantic Catalog storage](./storage.md) — This document explains where the Semantic Catalog keeps its records, how one domain's writes stay serializable, and how the log, the materialized records, and the records kept outside the log are laid out. It covers how the records of...
