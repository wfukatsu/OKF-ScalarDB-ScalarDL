---
type: Product
title: ScalarDB Native JDBC
description: JDBC driver that wraps a database's own JDBC driver so an application keeps using that database's native SQL and native transactions on tables ScalarDB also manages, while ScalarDB transactions on the same tables keep their guarantees.
resource: https://github.com/scalar-labs/scalardb-native-jdbc
tags:
- scalardb-native-jdbc
- product
status: stable
product: scalardb-native-jdbc
versions:
- '3.20'
latest_version: '3.20'
supported_versions:
- '3.20'
generated:
  by: process:okf-build/1.0.0
  at: '2026-12-02T02:38:50Z'
sources:
- id: scalardb-native-jdbc
  resource: https://github.com/scalar-labs/scalardb-native-jdbc/tree/c022dbce3ca8e052ae224e1615affe3fc67edc1a
  title: ScalarDB Native JDBC source repository
  author: process:scalar-labs/scalardb-native-jdbc
  last_modified: '2026-11-26T20:16:56Z'
---

# ScalarDB Native JDBC

JDBC driver that wraps a database's own JDBC driver so an application keeps using that database's native SQL and native transactions on tables ScalarDB also manages, while ScalarDB transactions on the same tables keep their guarantees. One database per connection; it makes no call into ScalarDB and is not a cross-database transaction manager. Ships with the snsql shell and scalardb-native-tools for table setup.

## Versions

| Version | Release | Status | Concepts | Source |
|---|---|---|---|---|
| [3.20 (latest)](./3.20/index.md) | 3.20.1 | released | 14 | https://github.com/scalar-labs/scalardb-native-jdbc/tree/3.20 |

## How to pick a version

1. The driver keeps one branch per minor line, and that branch is the version here. The line **mirrors the ScalarDB line it is certified against**: driver `3.20.x` is for tables managed by ScalarDB `3.20.x`. The patch number is the driver's own and does not track ScalarDB's patch.
2. Match it to the `com.scalar-labs:scalardb-native-jdbc` version the project declares. `main` builds an unreleased line, so it is not in this bundle.
3. `patch_version` is the latest **released** patch of the line (its newest release tag). The branch can already document the next patch before it is published; check `releases/release-notes.md` against Maven Central when a specific fix matters.

## Relationship to ScalarDB

This is the opposite direction from the PostgreSQL frontend. The frontend sends SQL **into ScalarDB**, which runs it as a ScalarDB transaction and can span databases. Native JDBC stays **in the database**: the application keeps its database's own JDBC URL (prefixed `jdbc:scalardb-native:`), its own SQL dialect and its own native transaction, and the driver rewrites statements on ScalarDB tables so they read committed data and leave the transaction metadata that ScalarDB's transactions check. It makes no call into ScalarDB.

It is **not** a ScalarDB client, not a dialect translator and not a cross-database transaction manager: one database per connection, and a transaction never spans databases. Use it to bring existing applications under ScalarDB without rewriting their SQL, alongside ScalarDB transactions (Core, Cluster or the PostgreSQL frontend) for the work that does span databases. Supported engines and isolation levels differ per engine (`overview.md`, `reference/transactions.md`), and statements the driver cannot run on a ScalarDB table are refused with `0AN01` (`reference/sql-support.md`). Tables need a one-time setup by `scalardb-native-tools` (`guides/setting-up-tables.md`).
