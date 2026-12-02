---
type: Troubleshooting
title: ScalarDL HashStore Error Codes
description: This page provides a list of error codes in ScalarDL HashStore.
resource: https://scalardl.scalar-labs.com/docs/3.12/scalardl-hashstore-status-codes/
tags:
- scalardl
- v3.12
- phase:operate
- section:troubleshoot
- edition:community
- edition:enterprise
status: stable
product: scalardl
product_title: ScalarDL
version: '3.12'
patch_version: 3.12.6
doc_id: scalardl-hashstore-status-codes
lifecycle_phase: operate
breadcrumb:
- Troubleshoot
editions:
- Community
- Enterprise
generated:
  by: process:okf-build/1.0.0
  at: '2026-12-02T02:37:48Z'
sources:
- id: docs-scalardl
  resource: https://github.com/scalar-labs/docs-scalardl/blob/13285c8a5ff48c89c31ac9142b0fafaf0fb10578/versioned_docs/version-3.12/scalardl-hashstore-status-codes.mdx
  title: ScalarDL documentation source (MDX)
  author: process:scalar-labs/docs-scalardl
  last_modified: '2026-12-01T16:52:08Z'
---

# ScalarDL HashStore Error Codes

This page provides a list of error codes in ScalarDL HashStore.

## Error code classes and descriptions

| Class                 | Description                        |
|:----------------------|:-----------------------------------|
| `DL-HASH-STORE-4xxxx` | Errors for the user error category |

## `DL-HASH-STORE-4xxxx` status codes

The following are status codes and messages for the user error category.

### `DL-HASH-STORE-414001`

**Message**

```markdown
The PUT operation for the mutable database must have a namespace and table.
```

**Solution**

```markdown
Provide both a namespace and table name for the PUT operation.
```

### `DL-HASH-STORE-414002`

**Message**

```markdown
An unsupported data type is specified in the PUT operation. Data type: %s
```

**Solution**

```markdown
Use a supported data type for the PUT operation. Check the documentation for valid data types.
```
