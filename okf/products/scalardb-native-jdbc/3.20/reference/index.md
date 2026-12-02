---
type: Documentation Section
title: ScalarDB Native JDBC 3.20 — Reference
description: Directory listing for the `reference` section of the ScalarDB Native JDBC 3.20 documentation.
resource: https://github.com/scalar-labs/scalardb-native-jdbc/tree/c022dbce3ca8e052ae224e1615affe3fc67edc1a
tags:
- scalardb-native-jdbc
- v3.20
- index
status: stable
product: scalardb-native-jdbc
version: '3.20'
generated:
  by: process:okf-build/1.0.0
  at: '2026-12-02T02:38:50Z'
---

# Reference

ScalarDB Native JDBC 3.20 reference material generated from the files that define the contract in the source repository.

## Concepts

- [ScalarDB Native JDBC concepts](./concepts.md) — The terms the ScalarDB Native JDBC documentation uses: ScalarDB table, layout, in flight, catalog, the setup, read view, passthrough and SNAPSHOT.
- [ScalarDB Native JDBC configuration](./configuration.md) — The driver's connection URLs and properties, passthrough, and the database settings and users the driver needs.
- [ScalarDB Native JDBC errors](./errors.md) — The SQLStates the driver returns and what to do about each.
- [ScalarDB Native JDBC SQL support](./sql-support.md) — What the driver runs and what it refuses on ScalarDB tables, per database engine, and how passthrough behaves.
- [snsql, the interactive shell](./snsql.md) — This page describes snsql, the driver's interactive shell: installing it, connecting, its commands, and transactions and passthrough in it.
- [Transactions and isolation levels](./transactions.md) — This page describes how transactions through the driver behave beside ScalarDB transactions on the same tables: which isolation level to use and the ScalarDB settings that must match it, conflicts and retries, read-only transactions, and...
