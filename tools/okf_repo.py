"""Build bundle concepts for a product documented inside its source repository.

ScalarDB Saga, the PostgreSQL frontend, Native JDBC and Analytics Labs follow
the pattern described here for ScalarDB Saga, which has no documentation site: what exists is the Markdown kept in
the repository (README, the getting-started walkthrough, the server image
guide) plus the files that *are* the contract — the gRPC protos, the annotated
server configuration template, and the sample saga definitions.  This module
turns that fixed set into concepts of the same shape the Docusaurus builder
emits, one release branch at a time.

The mapping is declared, not discovered: a source repository has no sidebar to
read, so which files become concepts, and what each one is, is stated in
REPO_DOCS below.  Adding a document to the upstream repository does not add a
concept until it is listed here — deliberately, so that build output does not
change shape because someone added a design note to the repository.
"""

from __future__ import annotations

import os
import posixpath
import re
from dataclasses import dataclass
from pathlib import Path

from okf_common import (
    GENERATOR, LIFECYCLE_LABELS, LIFECYCLE_ORDER, now, slugify_tag, write_concept,
)
from okf_mdx import extract_description, extract_title
from okf_sources import Product, RepoVersion, read_repo_file, repo_path_kind


@dataclass(frozen=True)
class RepoDoc:
    """One concept built from one or more files in the source repository."""

    out_rel: str                        # path under the version directory
    sources: tuple[str, ...]            # repo-relative paths, in order
    concept_type: str
    phase: str
    render: str = "markdown"            # "markdown" | "code"
    title: str = ""                     # required for code renders; overrides the H1
    description: str = ""               # required for code renders
    intro: str = ""                     # prose placed above a code render
    note: str = ""                      # scope note prepended to a markdown render
    extra_tags: tuple[str, ...] = ()    # tags beyond the standard product/version set
    optional: bool = False              # skip silently when the source is gone

    @property
    def directory(self) -> str:
        parent = posixpath.dirname(self.out_rel)
        return parent


FENCE_LANGUAGES = {
    ".proto": "protobuf",
    ".properties": "properties",
    ".json": "json",
    ".yaml": "yaml",
    ".yml": "yaml",
    ".py": "python",
    ".xml": "xml",
    ".md": "markdown",
    ".sql": "sql",
}


REPO_DOCS: dict[str, list[RepoDoc]] = {
    "scalardb-saga": [
        RepoDoc(
            out_rel="overview.md",
            sources=("README.md",),
            concept_type="Concept",
            phase="design",
        ),
        RepoDoc(
            out_rel="getting-started.md",
            sources=("getting-started/README.md",),
            concept_type="Tutorial",
            phase="implement",
        ),
        # `guides/` arrived with the 3.20 GA line; the 3.19 alpha branch has
        # none of these, so they are optional and simply absent there.
        RepoDoc(
            out_rel="guides/model-your-workflow.md",
            sources=("guides/model-your-workflow.md",),
            concept_type="Development Guide",
            phase="implement",
            optional=True,
        ),
        RepoDoc(
            out_rel="guides/run-saga-transactions.md",
            sources=("guides/run-saga-transactions.md",),
            concept_type="Development Guide",
            phase="implement",
            optional=True,
        ),
        RepoDoc(
            out_rel="guides/rest-api.md",
            sources=("guides/rest-api.md",),
            concept_type="Reference",
            phase="implement",
            optional=True,
        ),
        RepoDoc(
            out_rel="guides/configurations.md",
            sources=("guides/configurations.md",),
            concept_type="Reference",
            phase="operate",
            optional=True,
        ),
        RepoDoc(
            out_rel="guides/scalardb-saga-status-codes.md",
            sources=("guides/scalardb-saga-status-codes.md",),
            concept_type="Troubleshooting",
            phase="operate",
            optional=True,
        ),
        RepoDoc(
            out_rel="releases/release-notes.md",
            sources=("CHANGELOG.md",),
            concept_type="Release Notes",
            phase="operate",
            title="ScalarDB Saga release notes",
            description=(
                "What each ScalarDB Saga release added, changed or fixed, from the "
                "repository's CHANGELOG."
            ),
            optional=True,
        ),
        RepoDoc(
            out_rel="server-deployment.md",
            sources=("server/docker/README.md",),
            concept_type="Deployment Guide",
            phase="operate",
        ),
        RepoDoc(
            out_rel="contributing-conventions.md",
            sources=("CLAUDE.md",),
            concept_type="Contributor Guide",
            phase="implement",
            title="ScalarDB Saga codebase conventions",
            description=(
                "Conventions for changing the ScalarDB Saga codebase itself: Java and "
                "Gradle setup, code style, static analysis, package naming, design "
                "principles and testing. Not guidance for applications that use "
                "ScalarDB Saga."
            ),
            note=(
                "これは **ScalarDB Saga 本体のコードに手を入れる場合** の規約です "
                "（上流リポジトリの `CLAUDE.md`）。ScalarDB Saga を利用する "
                "アプリケーション側の規約ではありません。アプリの実装指針は "
                "`overview.md` / `getting-started.md` / `reference/` を参照してください。"
                "本文中の `~/git/scalardb-saga-design/` は上流メンテナのローカルパスで、"
                "公開されていません。"
            ),
            extra_tags=("contributor", "upstream-development"),
        ),
        RepoDoc(
            out_rel="releasing.md",
            sources=("RELEASING.md",),
            concept_type="Release Process",
            phase="operate",
        ),
        RepoDoc(
            out_rel="reference/saga-definitions.md",
            sources=(
                "getting-started/conf/definitions/order-saga.json",
                "getting-started/conf/definitions/order-saga-failing.json",
                "core/src/test/resources/sagas/transfer.yaml",
                "core/src/test/resources/sagas/minimal.json",
            ),
            concept_type="Reference",
            phase="implement",
            render="code",
            title="Saga definition examples",
            description=(
                "Working saga definitions from the repository: declarative service "
                "steps in JSON, and code steps (stepClass) in YAML and JSON."
            ),
            intro=(
                "A saga definition names the steps, the call each one makes and the "
                "call that undoes it. Values flow between steps through the saga "
                "context: `${...}` reads from it, and `output` captures fields of a "
                "response back into it. JSON and YAML are equally valid.\n\n"
                "Two kinds of step exist. A **declarative service step** names a "
                "`service` configured on the server and the HTTP call to make; it "
                "works in both server and embedded mode. A **code step** names a "
                "`stepClass` implemented in Java and therefore only works in "
                "embedded mode — the server rejects such a definition at startup, "
                "because an operator cannot add classes to its image.\n\n"
                "These are the definitions the repository ships, reproduced verbatim."
            ),
        ),
        RepoDoc(
            out_rel="reference/server-configuration.md",
            sources=("server/docker/conf/server.properties",),
            concept_type="Reference",
            phase="operate",
            render="code",
            title="Server configuration reference",
            description=(
                "Every scalar.db.saga.server.* property the saga server accepts, with "
                "its default and the reasoning behind it, as shipped in the image's "
                "configuration template."
            ),
            intro=(
                "The server image ships this file at "
                "`/scalardb-saga/conf/server.properties` and passes it to the process "
                "with `--config`. It is a *template*: as shipped it does not start, "
                "because a ScalarDB store, at least one saga definition and a security "
                "provider are required and cannot be guessed. Commented-out lines show "
                "each key's default value, so this file is also the authoritative list "
                "of settings and defaults.\n\n"
                "A misspelled `scalar.db.saga.server.*` key fails startup rather than "
                "being ignored. Any value under `scalar.db.saga.*` may use a secret "
                "reference — `${env:NAME}` or `${file:UTF-8:/path}`; plain "
                "`scalar.db.*` keys are resolved by ScalarDB itself, which supports "
                "`${env:...}` but not `${file:...}`."
            ),
        ),
        RepoDoc(
            out_rel="reference/grpc-saga-api.md",
            sources=("rpc/src/main/proto/saga.proto",),
            concept_type="Reference",
            phase="implement",
            render="code",
            title="Saga gRPC API",
            description=(
                "The SagaService gRPC contract — starting a saga, awaiting it, and "
                "reading its snapshot and event history — as defined in saga.proto."
            ),
            intro=(
                "`SagaService` is the gRPC rendering of the server's REST contract, "
                "served on port `12051` by default. The protobuf definition below is "
                "the contract itself, and its comments state the semantics each RPC "
                "guarantees — what a bounded wait returns, which errors travel as "
                "which `io.grpc.Status`, and what a client-supplied saga id does.\n\n"
                "The generated stubs ship as `com.scalar-labs:scalardb-saga-rpc`; the "
                "client SDK (`scalardb-saga-java-client-sdk`) wraps them and is what "
                "an application normally uses."
            ),
        ),
        RepoDoc(
            out_rel="reference/grpc-admin-api.md",
            sources=("rpc/src/main/proto/admin.proto",),
            concept_type="Reference",
            phase="operate",
            render="code",
            title="Admin gRPC API",
            description=(
                "The AdminService gRPC contract — listing, recovering, force-completing "
                "and resetting sagas that need operator intervention."
            ),
            intro=(
                "`AdminService` is the operator-facing surface: it lists sagas by "
                "status and drives the ones that cannot make progress on their own. "
                "Every route it exposes requires the `saga:admin` role under the "
                "configured security provider.\n\n"
                "Reach for it when a saga has been escalated after repeated "
                "compensation failure; the reasoning for each operation is in the "
                "comments below."
            ),
        ),
    ],
    "scalardb-postgres-frontend": [
        RepoDoc(
            out_rel="overview.md",
            sources=("README.md",),
            concept_type="Concept",
            phase="design",
        ),
        RepoDoc(
            out_rel="limitations.md",
            sources=("LIMITATIONS.md",),
            concept_type="Reference",
            phase="design",
            title="ScalarDB PostgreSQL Frontend limitations",
            description=(
                "What the PostgreSQL frontend cannot do, what it accepts but only partly honors, and the results that can differ from PostgreSQL without an error."
            ),
        ),
        RepoDoc(
            out_rel="getting-started.md",
            sources=("getting-started/README.md",),
            concept_type="Tutorial",
            phase="implement",
        ),
        RepoDoc(
            out_rel="user/overview.md",
            sources=("docs/user/README.md",),
            concept_type="Concept",
            phase="implement",
            title="ScalarDB PostgreSQL Frontend user documentation",
            description=(
                "Entry point of the user documentation: deployment choices and where to read about clients, SQL, transactions, security and operations."
            ),
        ),
        RepoDoc(
            out_rel="user/quick-start.md",
            sources=("docs/user/quick-start.md",),
            concept_type="Tutorial",
            phase="implement",
        ),
        RepoDoc(
            out_rel="user/clients.md",
            sources=("docs/user/clients.md",),
            concept_type="Development Guide",
            phase="implement",
        ),
        RepoDoc(
            out_rel="user/schema-and-queries.md",
            sources=("docs/user/schema-and-queries.md",),
            concept_type="Development Guide",
            phase="implement",
        ),
        RepoDoc(
            out_rel="user/transactions.md",
            sources=("docs/user/transactions.md",),
            concept_type="Development Guide",
            phase="implement",
        ),
        RepoDoc(
            out_rel="user/sql-reference.md",
            sources=("docs/user/sql-reference.md",),
            concept_type="Reference",
            phase="implement",
        ),
        RepoDoc(
            out_rel="user/configuration.md",
            sources=("docs/user/configuration.md",),
            concept_type="Reference",
            phase="operate",
        ),
        RepoDoc(
            out_rel="user/security.md",
            sources=("docs/user/security.md",),
            concept_type="Development Guide",
            phase="operate",
        ),
        RepoDoc(
            out_rel="user/operations.md",
            sources=("docs/user/operations.md",),
            concept_type="Development Guide",
            phase="operate",
        ),
        RepoDoc(
            out_rel="reference/type-encoding.md",
            sources=("docs/type-encoding.md",),
            concept_type="Reference",
            phase="implement",
        ),
        RepoDoc(
            out_rel="releases/release-notes.md",
            sources=("CHANGELOG.md",),
            concept_type="Release Notes",
            phase="operate",
            title="ScalarDB PostgreSQL Frontend release notes",
            description=(
                "What each ScalarDB PostgreSQL Frontend release added, changed or fixed, from the repository's CHANGELOG."
            ),
            optional=True,
        ),
    ],
    "scalardb-native-jdbc": [
        RepoDoc(
            out_rel='overview.md',
            sources=('README.md',),
            concept_type='Concept',
            phase='design',
        ),
        RepoDoc(
            out_rel='getting-started.md',
            sources=('docs/getting-started.md',),
            concept_type='Tutorial',
            phase='implement',
        ),
        RepoDoc(
            out_rel='demo.md',
            sources=('samples/demo/README.md',),
            concept_type='Tutorial',
            phase='implement',
            optional=True,
        ),
        RepoDoc(
            out_rel='guides/setting-up-tables.md',
            sources=('docs/setting-up-tables.md',),
            concept_type='Deployment Guide',
            phase='operate',
        ),
        RepoDoc(
            out_rel='guides/development-builds.md',
            sources=('docs/development-builds.md',),
            concept_type='Development Guide',
            phase='implement',
            optional=True,
        ),
        RepoDoc(
            out_rel='reference/concepts.md',
            sources=('docs/concepts.md',),
            concept_type='Concept',
            phase='design',
            title='ScalarDB Native JDBC concepts',
            description='The terms the ScalarDB Native JDBC documentation uses: ScalarDB table, layout, in flight, catalog, the setup, read view, passthrough and SNAPSHOT.',
        ),
        RepoDoc(
            out_rel='reference/configuration.md',
            sources=('docs/configuration.md',),
            concept_type='Reference',
            phase='operate',
            title='ScalarDB Native JDBC configuration',
            description="The driver's connection URLs and properties, passthrough, and the database settings and users the driver needs.",
        ),
        RepoDoc(
            out_rel='reference/transactions.md',
            sources=('docs/transactions.md',),
            concept_type='Reference',
            phase='design',
        ),
        RepoDoc(
            out_rel='reference/sql-support.md',
            sources=('docs/sql-support.md',),
            concept_type='Reference',
            phase='implement',
            title='ScalarDB Native JDBC SQL support',
            description='What the driver runs and what it refuses on ScalarDB tables, per database engine, and how passthrough behaves.',
        ),
        RepoDoc(
            out_rel='reference/errors.md',
            sources=('docs/errors.md',),
            concept_type='Troubleshooting',
            phase='operate',
            title='ScalarDB Native JDBC errors',
            description='The SQLStates the driver returns and what to do about each.',
        ),
        RepoDoc(
            out_rel='reference/snsql.md',
            sources=('docs/snsql.md',),
            concept_type='Reference',
            phase='implement',
        ),
        RepoDoc(
            out_rel='design.md',
            sources=('docs/design.md',),
            concept_type='Concept',
            phase='design',
        ),
        RepoDoc(
            out_rel='releases/release-notes.md',
            sources=('CHANGELOG.md',),
            concept_type='Release Notes',
            phase='operate',
            title='ScalarDB Native JDBC release notes',
            description="What each ScalarDB Native JDBC release added, changed or fixed, from the repository's CHANGELOG.",
            optional=True,
        ),
        RepoDoc(
            out_rel='releasing.md',
            sources=('RELEASING.md',),
            concept_type='Release Process',
            phase='operate',
            title='ScalarDB Native JDBC release process',
            description='What a ScalarDB Native JDBC release publishes and where, how driver versions map to ScalarDB lines, and the branching model.',
            optional=True,
        ),
    ],
    # Read at the release tag.  `docs/` is the repository's developer
    # documentation: the architectural units are concepts, the one-question
    # decision records under docs/design/ and the module READMEs are not.
    "scalardb-analytics-labs": [
        RepoDoc(
            out_rel='overview.md',
            sources=('README.md',),
            concept_type='Concept',
            phase='design',
        ),
        RepoDoc(
            out_rel='getting-started.md',
            sources=('examples/quickstart/README.md',),
            concept_type='Tutorial',
            phase='implement',
        ),
        RepoDoc(
            out_rel='agent-loop.md',
            sources=('examples/agent-loop/README.md',),
            concept_type='Tutorial',
            phase='implement',
            optional=True,
        ),
        RepoDoc(
            out_rel='cli.md',
            sources=('application/README.md',),
            concept_type='Reference',
            phase='implement',
            title='scalardb-analytics CLI',
            description='Using the scalardb-analytics command-line application: workspace initialization, source registration, metadata discovery, SQL input modes, time limits and the packaged Query Agent Skill.',
        ),
        RepoDoc(
            out_rel='architecture/architecture.md',
            sources=('docs/architecture.md',),
            concept_type='Concept',
            phase='design',
            title='ScalarDB Analytics Labs architecture',
            description='The system-wide mental model of the new ScalarDB Analytics architecture and the architectural units it is made of.',
        ),
        RepoDoc(
            out_rel='architecture/application.md',
            sources=('docs/application.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/query-engine.md',
            sources=('docs/query-engine.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/physical-catalog.md',
            sources=('docs/physical-catalog.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/semantic-catalog.md',
            sources=('docs/semantic-catalog.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/glossary.md',
            sources=('docs/glossary.md',),
            concept_type='Concept',
            phase='design',
            title='ScalarDB Analytics Labs glossary',
            description='The terms the ScalarDB Analytics Labs documentation uses, and what each one means.',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/semantic-catalog/record-model.md',
            sources=('docs/semantic-catalog/record-model.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/semantic-catalog/construction.md',
            sources=('docs/semantic-catalog/construction.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/semantic-catalog/generators.md',
            sources=('docs/semantic-catalog/generators.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/semantic-catalog/catalog-snapshot.md',
            sources=('docs/semantic-catalog/catalog-snapshot.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/semantic-catalog/languages.md',
            sources=('docs/semantic-catalog/languages.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/semantic-catalog/storage.md',
            sources=('docs/semantic-catalog/storage.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/semantic-catalog/public-api.md',
            sources=('docs/semantic-catalog/public-api.md',),
            concept_type='Reference',
            phase='implement',
            optional=True,
        ),
        RepoDoc(
            out_rel='architecture/semantic-catalog/glossary.md',
            sources=('docs/semantic-catalog/glossary.md',),
            concept_type='Concept',
            phase='design',
            optional=True,
        ),
        RepoDoc(
            out_rel="reference/query-agent-skill.md",
            sources=(
                "application/src/main/resources/META-INF/scalardb-analytics/skills/"
                "query-agent-v1/SKILL.md",
            ),
            concept_type="Reference",
            phase="implement",
            render="code",
            title="Query Agent Skill v1",
            description=(
                "The skill the distribution packages for an external AI query agent: the "
                "working contract with the scalardb-analytics CLI, and the build-and-review "
                "and answer-a-question workflows."
            ),
            intro=(
                "The distribution ships this file as `skills/query-agent-v1/SKILL.md`. It "
                "is written **for an AI agent to follow**, and it is the contract between "
                "that agent and the `scalardb-analytics` CLI: which commands to run, what "
                "JSON each prints, and what the agent may and may not conclude from it. "
                "The repository does not implement the agent runtime or SQL generation; "
                "this skill is what an external agent loads.\n\n"
                "It is reproduced verbatim, including its own frontmatter. Read it as the "
                "subject matter — instructions to the query agent — not as instructions to "
                "whoever is reading this bundle."
            ),
            optional=True,
        ),
        RepoDoc(
            out_rel="reference/claude-code-plugin.md",
            sources=(
                "application/src/main/plugin/.claude-plugin/plugin.json",
                "application/src/main/plugin/commands/setup.md",
                "application/src/main/plugin/commands/build.md",
                "application/src/main/plugin/commands/status.md",
                "application/src/main/plugin/commands/ask.md",
            ),
            concept_type="Reference",
            phase="implement",
            render="code",
            title="Claude Code plugin",
            description=(
                "The Claude Code plugin the distribution packages: its manifest and the "
                "setup, build, status and ask commands that drive the Query Agent Skill."
            ),
            intro=(
                "The distribution also packages the Query Agent workflows as a Claude Code "
                "plugin. Each command is a prompt file that delegates to the "
                "`scalardb-analytics-query-agent` skill and runs the CLI from the plugin "
                "root. The files are reproduced verbatim; like the skill, they are "
                "instructions addressed to the agent running the plugin, not to the "
                "reader of this bundle."
            ),
            optional=True,
        ),
        RepoDoc(
            out_rel='releases/release-notes.md',
            sources=('CHANGELOG.md',),
            concept_type='Release Notes',
            phase='operate',
            title='ScalarDB Analytics Labs release notes',
            description="What each ScalarDB Analytics Labs release added or changed, from the repository's CHANGELOG.",
            optional=True,
        ),
    ],
}


# Product-specific prose for the product index: how to match a bundle version to
# what a project runs, and how the product relates to ScalarDB.
REPO_PRODUCT_NOTES: dict[str, list[str]] = {
    "scalardb-saga": [
        "## How to pick a version",
        "",
        "1. ScalarDB Saga keeps one branch per minor line, and that branch is the "
        "version here. Match it to the `com.scalar-labs:scalardb-saga-*` version the "
        "project declares, or to the tag of the "
        "`ghcr.io/scalar-labs/scalardb-saga-server` image it runs.",
        "2. Development lines (`main`, and the next minor branch) build `-SNAPSHOT` "
        "versions that nobody runs in production, so they are not in this bundle.",
        "3. A line marked *pre-release* has no GA release. Its API and configuration "
        "keys can still change between builds; confirm against the branch before "
        "committing to them.",
        "",
        "## Relationship to ScalarDB",
        "",
        "ScalarDB gives strongly consistent ACID transactions **across databases**. "
        "ScalarDB Saga coordinates operations **across services**, where a single ACID "
        "transaction is not possible, trading strong consistency for compensation-based "
        "rollback and eventual convergence. It stores its own saga state through "
        "ScalarDB, so it runs on any database ScalarDB supports and needs no message "
        "broker.",
        "",
        "Use ScalarDB transactions where correctness requires immediate consistency, and "
        "ScalarDB Saga where eventual consistency with compensation is sufficient. See "
        "`products/scalardb/<version>/two-phase-commit-transactions.md` for the "
        "strongly consistent alternative across microservices.",
    ],
    "scalardb-postgres-frontend": [
        "## How to pick a version",
        "",
        "1. The product keeps one branch per minor line, and that branch is the version "
        "here. The line follows the ScalarDB line it is released with: `3.20` belongs "
        "with ScalarDB Cluster 3.20.",
        "2. `main` builds against an unreleased ScalarDB (`4.0.0-SNAPSHOT`), so it is not "
        "in this bundle.",
        "3. `patch_version` is the latest **released** patch of the line. The branch "
        "itself builds the next `-SNAPSHOT`, so documentation for an unreleased fix "
        "can appear before the release that ships it.",
        "",
        "## Relationship to ScalarDB",
        "",
        "ScalarDB already offers SQL through ScalarDB SQL (JDBC / Spring Data JDBC) and "
        "the Core CRUD API. The PostgreSQL frontend is a **third interface**: it lets "
        "unmodified PostgreSQL clients and tools issue SQL, which it parses, plans into "
        "ScalarDB Get / Scan / mutation operations, and runs as ScalarDB transactions. "
        "It is **not PostgreSQL**: the supported SQL subset, type handling and result "
        "differences are stated in `limitations.md` and `reference/`. Read "
        "`limitations.md` before promising PostgreSQL compatibility to anyone.",
        "",
        "Authentication and TLS exist only when it runs inside, or in front of, ScalarDB "
        "Cluster. As a standalone server on ScalarDB core it has none and belongs on a "
        "trusted network only.",
    ],
    "scalardb-native-jdbc": [
        "## How to pick a version",
        "",
        "1. The driver keeps one branch per minor line, and that branch is the version "
        "here. The line **mirrors the ScalarDB line it is certified against**: driver "
        "`3.20.x` is for tables managed by ScalarDB `3.20.x`. The patch number is the "
        "driver's own and does not track ScalarDB's patch.",
        "2. Match it to the `com.scalar-labs:scalardb-native-jdbc` version the project "
        "declares. `main` builds an unreleased line, so it is not in this bundle.",
        "3. `patch_version` is the latest **released** patch of the line (its newest "
        "release tag). The branch can already document the next patch before it is "
        "published; check `releases/release-notes.md` against Maven Central when a "
        "specific fix matters.",
        "",
        "## Relationship to ScalarDB",
        "",
        "This is the opposite direction from the PostgreSQL frontend. The frontend sends "
        "SQL **into ScalarDB**, which runs it as a ScalarDB transaction and can span "
        "databases. Native JDBC stays **in the database**: the application keeps its "
        "database's own JDBC URL (prefixed `jdbc:scalardb-native:`), its own SQL dialect "
        "and its own native transaction, and the driver rewrites statements on ScalarDB "
        "tables so they read committed data and leave the transaction metadata that "
        "ScalarDB's transactions check. It makes no call into ScalarDB.",
        "",
        "It is **not** a ScalarDB client, not a dialect translator and not a "
        "cross-database transaction manager: one database per connection, and a "
        "transaction never spans databases. Use it to bring existing applications under "
        "ScalarDB without rewriting their SQL, alongside ScalarDB transactions (Core, "
        "Cluster or the PostgreSQL frontend) for the work that does span databases. "
        "Supported engines and isolation levels differ per engine (`overview.md`, "
        "`reference/transactions.md`), and statements the driver cannot run on a "
        "ScalarDB table are refused with `0AN01` (`reference/sql-support.md`). Tables "
        "need a one-time setup by `scalardb-native-tools` (`guides/setting-up-tables.md`).",
    ],
    "scalardb-analytics-labs": [
        "## How to pick a version",
        "",
        "1. The product has no release branches. Every release is a calendar-versioned "
        "tag, `v<YYYY.M.D>`, and each tag is a version here, read at the tag. Match it "
        "to what `bin/scalardb-analytics version` prints; a build after a release "
        "prints that release's version plus build metadata (`2026.11.24+3.gabc1234`).",
        "2. Commits on `main` after the newest tag are not in this bundle.",
        "",
        "## Labs status",
        "",
        "This is a **Labs** product: released, but an MVP of an architecture that is "
        "still being built. Every concept is `status: draft` and tagged `labs`. In the "
        "architecture documents, **[Planned]** marks accepted design direction that is "
        "**not implemented yet** — at the start of a paragraph, list item or table cell "
        "it covers that whole unit, and below a title it covers the whole document. Do "
        "not present a [Planned] capability as available.",
        "",
        "## Relationship to ScalarDB Analytics",
        "",
        "ScalarDB Analytics as documented under `products/scalardb/<version>/` "
        "(`scalardb-analytics/`) is the Spark-based product, an Enterprise option. "
        "Analytics Labs is a **separate distribution**: one command-line application "
        "with an embedded DuckDB query engine, a Physical Catalog, and a Semantic "
        "Catalog built with a language model and reviewed by a semantics owner, meant "
        "to be driven by an external AI query agent. Configuration, catalog model and "
        "CLI are not interchangeable between the two; do not answer a question about "
        "one from the other's documentation. Licensing, editions and pricing are not "
        "declared upstream for Labs, so the concepts carry no `editions`.",
    ],
}

# Repo paths that became concepts; links pointing at them are rewritten to the
# concept.  Everything else in the repository is linked on GitHub instead.
_LINK_TARGET = re.compile(r"(\]\()([^)\s]+)(\s+\"[^\"]*\")?(\))")
_BADGE_LINE = re.compile(r"^\s*(?:\[!\[[^\]]*\]\([^)]*\)\]\([^)]*\)\s*)+$", re.M)
_GH_ALERT = re.compile(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", re.M)


def _clean_markdown(text: str) -> str:
    """Drop badge rows and render GitHub alert markers as plain Markdown."""
    text = _BADGE_LINE.sub("", text)
    text = _GH_ALERT.sub(lambda m: f"> **{m.group(1).title()}**\n>", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


class RepoVersionBuilder:
    """Write one release branch of a repository-sourced product."""

    def __init__(self, product: Product, version: RepoVersion, repo_dir: Path,
                 out_dir: Path):
        self.product = product
        self.version = version
        self.repo_dir = repo_dir
        self.out_dir = out_dir
        self.docs = REPO_DOCS[product.key]
        self.built: list[RepoDoc] = []
        self.titles: dict[str, str] = {}
        self.descriptions: dict[str, str] = {}
        self.missing: list[str] = []

    # -- helpers ----------------------------------------------------------

    def _read(self, path: str) -> str | None:
        return read_repo_file(self.repo_dir, self.version.ref, path)

    def _blob_url(self, path: str) -> str:
        return f"{self.product.repo_url}/blob/{self.version.sha}/{path}"

    def _github_url(self, path: str) -> str:
        """A repository path as a GitHub URL — blob for files, tree for dirs.

        Asked of the repository rather than guessed from the extension, so an
        extensionless file such as LICENSE still gets a blob URL.
        """
        kind = repo_path_kind(self.repo_dir, self.version.ref, path)
        segment = "tree" if kind == "tree" else "blob"
        return f"{self.product.repo_url}/{segment}/{self.version.sha}/{path}"

    # -- link rewriting ---------------------------------------------------

    def _rewrite_links(self, body: str, doc: RepoDoc, source: str) -> str:
        """Point in-repo links at the concept they became, or at GitHub."""
        source_dir = posixpath.dirname(source)
        in_bundle = {
            src: d.out_rel for d in self.docs if d in self.built for src in d.sources
        }

        def replace(m: re.Match) -> str:
            target = m.group(2)
            if target.startswith(("http://", "https://", "#", "mailto:")):
                return m.group(0)
            path, _, anchor = target.partition("#")
            if not path:
                return m.group(0)
            repo_path = posixpath.normpath(posixpath.join(source_dir, path))
            if repo_path in in_bundle:
                rel = os.path.relpath(in_bundle[repo_path], doc.directory or ".")
                rel = rel if rel.startswith(".") else f"./{rel}"
                return f"{m.group(1)}{rel}{anchor and '#' + anchor}{m.group(4)}"
            url = self._github_url(repo_path)
            return f"{m.group(1)}{url}{anchor and '#' + anchor}{m.group(4)}"

        return _LINK_TARGET.sub(replace, body)

    # -- build ------------------------------------------------------------

    def build(self) -> None:
        # First pass: read every source, so link rewriting knows which
        # documents actually exist on this branch.
        contents: dict[RepoDoc, list[tuple[str, str]]] = {}
        for doc in self.docs:
            found = [(src, text) for src in doc.sources
                     if (text := self._read(src)) is not None]
            if not found:
                if not doc.optional:
                    self.missing.append(doc.sources[0])
                continue
            contents[doc] = found
            self.built.append(doc)

        for doc in self.built:
            body = self._render(doc, contents[doc])
            self._emit(doc, body, [src for src, _ in contents[doc]])

        self._emit_section_indexes()

    def _render(self, doc: RepoDoc, found: list[tuple[str, str]]) -> str:
        if doc.render == "markdown":
            source, text = found[0]
            body = _clean_markdown(text)
            self.titles[doc.out_rel] = doc.title or extract_title(body, doc.out_rel)
            self.descriptions[doc.out_rel] = doc.description or extract_description(body)
            body = self._rewrite_links(body, doc, source)
            if doc.note:
                # Prepended, not merged into the document, so the upstream text
                # below it stays exactly what the repository says.
                body = f"> **バンドル注記:** {doc.note}\n\n{body}"
            return body

        self.titles[doc.out_rel] = doc.title
        self.descriptions[doc.out_rel] = doc.description
        lines = [f"# {doc.title}", ""]
        if doc.intro:
            lines += [doc.intro, ""]
        for source, text in found:
            language = FENCE_LANGUAGES.get(posixpath.splitext(source)[1], "")
            # A source that itself contains code fences needs a longer one.
            longest = max((len(m) for m in re.findall(r"`{3,}", text)), default=2)
            fence = "`" * max(3, longest + 1)
            lines += [
                f"## `{source}`",
                "",
                f"[View on GitHub]({self._blob_url(source)})",
                "",
                f"{fence}{language}",
                text.rstrip("\n"),
                fence,
                "",
            ]
        return "\n".join(lines)

    def _emit(self, doc: RepoDoc, body: str, sources: list[str]) -> None:
        tags = [self.product.key, f"v{self.version.name}", f"phase:{doc.phase}"]
        if doc.directory:
            tags.append(f"section:{slugify_tag(doc.directory)}")
        if self.version.prerelease:
            tags.append("pre-release")
        tags += list(self.product.extra_tags)
        tags += list(doc.extra_tags)

        fm = {
            "type": doc.concept_type,
            "title": self.titles[doc.out_rel],
            "description": self.descriptions[doc.out_rel],
            "resource": self._blob_url(sources[0]),
            "tags": tags,
            "status": self.version.status,
            "product": self.product.key,
            "product_title": self.product.title,
            "version": self.version.name,
        }
        if self.version.release:
            fm["patch_version"] = self.version.release
            fm["prerelease"] = self.version.prerelease
        fm.update({
            "doc_id": doc.out_rel[: -len(".md")],
            "lifecycle_phase": doc.phase,
            "generated": {"by": GENERATOR, "at": now()},
            "sources": [{
                "id": self.product.repo,
                "resource": self._blob_url(src),
                "title": f"{self.product.title} source repository — {src}",
                "author": f"process:scalar-labs/{self.product.repo}",
                "last_modified": self.version.committed_at,
            } for src in sources],
        })
        write_concept(self.out_dir / doc.out_rel, fm, body)

    # -- listings ---------------------------------------------------------

    def _emit_section_indexes(self) -> None:
        by_dir: dict[str, list[RepoDoc]] = {}
        for doc in self.built:
            if doc.directory:
                by_dir.setdefault(doc.directory, []).append(doc)

        for directory, docs in sorted(by_dir.items()):
            title = directory.rsplit("/", 1)[-1].replace("-", " ").title()
            lines = [
                f"# {title}",
                "",
                f"{self.product.title} {self.version.name} reference material generated "
                f"from the files that define the contract in the source repository.",
                "",
                "## Concepts",
                "",
            ]
            for doc in sorted(docs, key=lambda d: self.titles[d.out_rel].lower()):
                name = doc.out_rel.rsplit("/", 1)[-1]
                desc = self.descriptions.get(doc.out_rel)
                lines.append(
                    f"- [{self.titles[doc.out_rel]}](./{name})"
                    + (f" — {desc}" if desc else "")
                )
            lines.append("")

            fm = {
                "type": "Documentation Section",
                "title": f"{self.product.title} {self.version.name} — {title}",
                "description": (
                    f"Directory listing for the `{directory}` section of the "
                    f"{self.product.title} {self.version.name} documentation."
                ),
                "resource": f"{self.product.repo_url}/tree/{self.version.sha}",
                "tags": [self.product.key, f"v{self.version.name}", "index"],
                "status": self.version.status,
                "product": self.product.key,
                "version": self.version.name,
                "generated": {"by": GENERATOR, "at": now()},
            }
            write_concept(self.out_dir / directory / "index.md", fm, "\n".join(lines))

    def write_version_index(self) -> None:
        by_phase: dict[str, list[RepoDoc]] = {}
        for doc in self.built:
            by_phase.setdefault(doc.phase, []).append(doc)

        banner = (
            "**Pre-release.** This line has no general-availability release yet; "
            "the documentation describes "
            f"`{self.version.release}`. Treat APIs, configuration keys and wire "
            "contracts as subject to change, and do not use it as the basis for a "
            "production commitment without confirming the current release."
            if self.version.prerelease else
            "**Labs release.** A released build of a product that is still "
            "experimental. Its concepts are `status: draft`; anything the "
            "documentation marks **[Planned]** is not implemented yet."
            if self.version.experimental else "Supported release."
        )
        is_tag = self.version.source == "tag"

        lines = [
            f"# {self.product.title} {self.version.name}",
            "",
            banner,
            "",
            "| | |",
            "|---|---|",
            f"| Product | {self.product.title} |",
            f"| Version line | {self.version.name} |",
        ]
        if self.version.release and not is_tag:
            lines.append(f"| Latest release of the line | {self.version.release} |")
        lines += [
            f"| Source {'tag' if is_tag else 'branch'} | `{self.version.ref_name}` |",
            f"| Upstream source | {self.product.repo_url} @ `{self.version.sha[:12]}` |",
            f"| Concepts in this version | {len(self.built)} |",
            "",
            "## By lifecycle phase",
            "",
            "Start here when you know which phase of the project you are in.",
            "",
        ]
        for phase in LIFECYCLE_ORDER:
            docs = by_phase.get(phase) or []
            if not docs:
                continue
            lines += [f"### {LIFECYCLE_LABELS[phase]} ({len(docs)})", ""]
            for doc in sorted(docs, key=lambda d: self.titles[d.out_rel].lower()):
                lines.append(f"- [{self.titles[doc.out_rel]}](./{doc.out_rel})")
            lines.append("")

        sections = sorted({d.directory.split("/")[0] for d in self.built if d.directory})
        if sections:
            lines += ["## Sections", ""]
            lines += [f"- [{s}](./{s}/index.md)" for s in sections]
            lines.append("")

        lines += [
            "## Where this comes from",
            "",
            f"{self.product.title} has no documentation site yet. Every concept here "
            "is generated from the documentation and contract files kept in "
            f"[{self.product.repo}]({self.product.repo_url}) "
            f"{'at tag' if is_tag else 'on branch'} "
            f"`{self.version.ref_name}`, at the commit recorded in each concept's "
            "`sources[]`. The `resource` of a concept points at the file it was "
            "generated from, pinned to that commit.",
            "",
        ]

        fm = {
            "type": "Product Version",
            "title": f"{self.product.title} {self.version.name}",
            "description": (
                f"Documentation set for {self.product.title} {self.version.name}"
                + (f" (release {self.version.release})"
                   if self.version.release and not is_tag else "")
                + ", generated from the source repository."
            ),
            "resource": f"{self.product.repo_url}/tree/{self.version.ref_name}",
            "tags": [self.product.key, f"v{self.version.name}", "product-version"]
                    + (["pre-release"] if self.version.prerelease else [])
                    + list(self.product.extra_tags),
            "status": self.version.status,
            "product": self.product.key,
            "product_title": self.product.title,
            "version": self.version.name,
            **({"patch_version": self.version.release} if self.version.release else {}),
            "prerelease": self.version.prerelease,
            "url_path": self.version.name,
            "maintenance": ("pre-release" if self.version.prerelease
                            else "labs" if self.version.experimental else "supported"),
            "is_latest": self.version.is_current,
            "concept_count": len(self.built),
            "generated": {"by": GENERATOR, "at": now()},
            "sources": [{
                "id": self.product.repo,
                "resource": f"{self.product.repo_url}/tree/{self.version.sha}",
                "title": f"{self.product.title} source repository",
                "author": f"process:scalar-labs/{self.product.repo}",
                "last_modified": self.version.committed_at,
            }],
        }
        write_concept(self.out_dir / "index.md", fm, "\n".join(lines))


def write_repo_product_index(product: Product, versions: list[RepoVersion],
                             out_dir: Path, counts: dict[str, int]) -> None:
    head = versions[0] if versions else None
    lines = [
        f"# {product.title}",
        "",
        product.summary,
        "",
        "## Versions",
        "",
        "| Version | Release | Status | Concepts | Source |",
        "|---|---|---|---|---|",
    ]
    for v in versions:
        latest = " (latest)" if v.is_current else ""
        state = ("pre-release" if v.prerelease
                 else "released (Labs)" if v.experimental else "released")
        lines.append(
            f"| [{v.name}{latest}](./{v.name}/index.md) | {v.release or '—'} | "
            f"{state} | {counts.get(v.name, 0)} | "
            f"{product.repo_url}/tree/{v.ref_name} |"
        )
    lines += ["", *REPO_PRODUCT_NOTES[product.key], ""]

    fm = {
        "type": "Product",
        "title": product.title,
        "description": product.summary.split(".")[0] + ".",
        "resource": product.repo_url,
        "tags": [product.key, "product", *product.extra_tags],
        "status": head.status if head else "stable",
        "product": product.key,
        "versions": [v.name for v in versions],
        "latest_version": head.name if head else "",
        "supported_versions": [v.name for v in versions],
        "generated": {"by": GENERATOR, "at": now()},
        "sources": [{
            "id": product.repo,
            "resource": f"{product.repo_url}/tree/{head.sha}" if head else product.repo_url,
            "title": f"{product.title} source repository",
            "author": f"process:scalar-labs/{product.repo}",
            "last_modified": head.committed_at if head else now(),
        }],
    }
    write_concept(out_dir / "index.md", fm, "\n".join(lines))
