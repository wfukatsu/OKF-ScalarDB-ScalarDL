---
type: Reference
title: Claude Code plugin
description: 'The Claude Code plugin the distribution packages: its manifest and the setup, build, status and ask commands that drive the Query Agent Skill.'
resource: https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/.claude-plugin/plugin.json
tags:
- scalardb-analytics-labs
- v2026.11.24
- phase:implement
- section:reference
- labs
status: draft
product: scalardb-analytics-labs
product_title: ScalarDB Analytics Labs
version: 2026.11.24
patch_version: 2026.11.24
prerelease: false
doc_id: reference/claude-code-plugin
lifecycle_phase: implement
generated:
  by: process:okf-build/1.0.0
  at: '2026-12-02T02:37:53Z'
sources:
- id: scalardb-analytics-labs
  resource: https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/.claude-plugin/plugin.json
  title: ScalarDB Analytics Labs source repository — application/src/main/plugin/.claude-plugin/plugin.json
  author: process:scalar-labs/scalardb-analytics-labs
  last_modified: '2026-11-24T16:39:58Z'
- id: scalardb-analytics-labs
  resource: https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/commands/setup.md
  title: ScalarDB Analytics Labs source repository — application/src/main/plugin/commands/setup.md
  author: process:scalar-labs/scalardb-analytics-labs
  last_modified: '2026-11-24T16:39:58Z'
- id: scalardb-analytics-labs
  resource: https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/commands/build.md
  title: ScalarDB Analytics Labs source repository — application/src/main/plugin/commands/build.md
  author: process:scalar-labs/scalardb-analytics-labs
  last_modified: '2026-11-24T16:39:58Z'
- id: scalardb-analytics-labs
  resource: https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/commands/status.md
  title: ScalarDB Analytics Labs source repository — application/src/main/plugin/commands/status.md
  author: process:scalar-labs/scalardb-analytics-labs
  last_modified: '2026-11-24T16:39:58Z'
- id: scalardb-analytics-labs
  resource: https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/commands/ask.md
  title: ScalarDB Analytics Labs source repository — application/src/main/plugin/commands/ask.md
  author: process:scalar-labs/scalardb-analytics-labs
  last_modified: '2026-11-24T16:39:58Z'
---

# Claude Code plugin

The distribution also packages the Query Agent workflows as a Claude Code plugin. Each command is a prompt file that delegates to the `scalardb-analytics-query-agent` skill and runs the CLI from the plugin root. The files are reproduced verbatim; like the skill, they are instructions addressed to the agent running the plugin, not to the reader of this bundle.

## `application/src/main/plugin/.claude-plugin/plugin.json`

[View on GitHub](https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/.claude-plugin/plugin.json)

```json
{
  "name": "scalardb-analytics",
  "version": "${version}",
  "description": "Build and review the ScalarDB Analytics Semantic Catalog with its semantics owner, and answer business questions with cited SQL, through the scalardb-analytics CLI.",
  "author": {
    "name": "Scalar, Inc.",
    "url": "https://www.scalar-labs.com"
  },
  "license": "Apache-2.0",
  "keywords": ["scalardb-analytics", "semantic-catalog", "sql"]
}
```

## `application/src/main/plugin/commands/setup.md`

[View on GitHub](https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/commands/setup.md)

```markdown
---
description: Check that this session can work with the ScalarDB Analytics workspace
argument-hint: "[workspace-dir]"
---

Check that this session can work with the ScalarDB Analytics Semantic Catalog, and report the
result to the user in a few lines. Load the `scalardb-analytics-query-agent` skill first if it is
not loaded.

## Running the CLI here

Wherever the skill writes `scalardb-analytics`, run `${CLAUDE_PLUGIN_ROOT}/bin/scalardb-analytics`
with the Bash tool. The workspace is the one this command settles:

- If the user gave a directory (`$ARGUMENTS`), pass `--workspace <dir>` in every command this
  session.
- Otherwise the CLI uses `SCALARDB_ANALYTICS_WORKSPACE` from the environment Claude Code was
  started with, and you omit `--workspace`.

## Steps

1. `${CLAUDE_PLUGIN_ROOT}/bin/scalardb-analytics version`
2. `${CLAUDE_PLUGIN_ROOT}/bin/scalardb-analytics semantic languages`, which opens the workspace and
   its catalog store. Report the declared languages and the primary one. When the user reads a
   declared language other than the primary one, say that the session will show the catalog's
   translations into it, as the skill's "Reading in the user's language" says.
   - `INVALID_WORKSPACE`: no workspace was given or found. Ask the user where it is, or tell them
     to restart Claude Code with `SCALARDB_ANALYTICS_WORKSPACE` exported.
   - `MISSING_CREDENTIAL`: the store password variable the workspace names is not set. Tell the
     user to restart Claude Code with it exported.
   - Any other error: report its `code` and `message`, and see the skill's error table.
3. `${CLAUDE_PLUGIN_ROOT}/bin/scalardb-analytics semantic read`, and report the Catalog Snapshot
   and its `counts`.
4. Suggest the next command:
   - `/scalardb-analytics:build` to build the catalog and review it together;
   - `/scalardb-analytics:ask <question>` to answer a question.
```

## `application/src/main/plugin/commands/build.md`

[View on GitHub](https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/commands/build.md)

````markdown
---
description: Build the Semantic Catalog in the background and review it with the user
---

Build the ScalarDB Analytics Semantic Catalog and review it with the user, by following
**Workflow A** of the `scalardb-analytics-query-agent` skill. Load that skill first if it is not
loaded.

Wherever the skill writes `scalardb-analytics`, run `${CLAUDE_PLUGIN_ROOT}/bin/scalardb-analytics`
with the Bash tool. Pass `--workspace <dir>` if this session settled one; otherwise the CLI uses
`SCALARDB_ANALYTICS_WORKSPACE`.

Claude Code wakes you after your turn ends only on a notification. Run the skill's step 1 so that
the build's events notify you:

1. **Start the watching build** with the Bash tool and `run_in_background`, so it keeps running
   while you talk with the user:

   ```console
   ${CLAUDE_PLUGIN_ROOT}/bin/scalardb-analytics semantic build --watch
   ```

   Keep the output file the Bash tool reports for it. Start only one per session; if one you
   started has exited, read the end of its output file before starting another.
2. **Arm the `Monitor` tool on that output**, with `timeout_ms` 1800000 and this command, where
   `<output-file>` is the file from step 1:

   ```sh
   tail -n 0 -f '<output-file>' | "${CLAUDE_PLUGIN_ROOT}/bin/review-notifications"
   ```

   It notifies you of a build task event when `awaitingReview` rises above what it last saw since
   it was armed, or a task failed, and of any classified error or run summary the build prints.
   When the monitor expires and the build is still running, arm it again.
3. **Read the review list** with `semantic review`, and the failed tasks with
   `semantic tasks --state failed`, right after each arming, since the monitor passes on only what
   the build prints after it is armed. Read the review list again on each
   notification whose `awaitingReview` is above zero. Then continue with the skill's steps 3 to 5:
   present, record the presentation, end your turn, and submit the owner's answers. The watching
   build runs the tasks the answers create.
4. **Re-arm the monitor after you submit answers**: stop it with `TaskStop`, arm it again as in
   step 2, and read the review list once. Answers lower `awaitingReview` without a build event, so
   a monitor left armed would not notify you of new items until the count rose above its earlier
   value.
5. **On a failed task or an error**, tell the user the `reason` or the `code` and `message`, as the
   skill says. If the build failed at once with `BUILD_RUN_IN_PROGRESS`, stop the monitor and read
   the review list at an interval instead, as the skill says.

Finish when the skill's step 6 says review is done. Then stop the monitor and the watching build
with `TaskStop`, summarize what was confirmed, and suggest `/scalardb-analytics:ask <question>`.
````

## `application/src/main/plugin/commands/status.md`

[View on GitHub](https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/commands/status.md)

```markdown
---
description: Summarize the Semantic Catalog, its review list, and its build tasks
---

Summarize the state of the ScalarDB Analytics Semantic Catalog for the user in a few lines. Load
the `scalardb-analytics-query-agent` skill first if it is not loaded.

Wherever the skill writes `scalardb-analytics`, run `${CLAUDE_PLUGIN_ROOT}/bin/scalardb-analytics`
with the Bash tool. Pass `--workspace <dir>` if this session settled one; otherwise the CLI uses
`SCALARDB_ANALYTICS_WORKSPACE`.

1. `semantic read`: the Catalog Snapshot and its `counts`.
2. `semantic review`: how many items await review, per table.
3. `semantic tasks --state created`, `--state running`, and `--state failed`: the number of each,
   and every failed task's reason.

If items await review, suggest `/scalardb-analytics:build`, which reviews them with the user. If
tasks failed, say that they return to `created` with `semantic resume <task-number>` once the cause
is fixed.
```

## `application/src/main/plugin/commands/ask.md`

[View on GitHub](https://github.com/scalar-labs/scalardb-analytics-labs/blob/4be5b0d7ba0ec4ac3f94e9fbb6138fe692a091ff/application/src/main/plugin/commands/ask.md)

```markdown
---
description: Answer a business question with SQL composed from confirmed knowledge, with citations
argument-hint: "<question>"
---

Answer this question for the user:

> $ARGUMENTS

Follow **Workflow B** of the `scalardb-analytics-query-agent` skill. Load that skill first if it is
not loaded.

Wherever the skill writes `scalardb-analytics`, run `${CLAUDE_PLUGIN_ROOT}/bin/scalardb-analytics`
with the Bash tool. Pass `--workspace <dir>` if this session settled one; otherwise the CLI uses
`SCALARDB_ANALYTICS_WORKSPACE`.

Answer in the user's language, reading as the skill's "Reading in the user's language" says:
compose the SQL from originals, and show each definition you cite with the catalog's translation
beside the original.
Cite as the skill says: the Catalog Snapshot and the Fact Revisions the SQL relies on.
```
