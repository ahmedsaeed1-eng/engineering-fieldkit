---
name: incremental-change
description: Plan and review a bounded software change when the request touches an existing behavior or regression; avoid broad rewrites.
---

# Incremental change review

## Workflow

- State the requested behavior, observed behavior, and invariant that must remain true. Point to evidence supplied or available in the project; mark assumptions.
- Trace the smallest actual entry point through its dependent behavior. Compare a localized edit with a broad refactor; choose the latter only when the boundary cannot reasonably support the requested change.
- Identify adjacent cases that could regress. Separate compatibility changes from implementation details.
- Describe the intended observable checks before changing behavior. Keep unrelated formatting and cleanup outside the change.
- At review, compare the final behavior and scope against the initial statement.

## Example

Requested: invoice export should include a discount column. Preserve the existing order and totals of other columns; locate the export adapter rather than rebuilding invoice storage. Test a discounted invoice and one without discounts.

## Acceptance gate

Provide changed behavior, boundary, relevant test evidence, and any unverified adjacent case. Do not present a diff as working behavior without execution evidence.
