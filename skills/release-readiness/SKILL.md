---
name: release-readiness
description: Evaluate whether a software release candidate has enough evidence and documented limitations for a human release decision; do not publish or tag.
---

# Release readiness

## Workflow

- Identify the candidate version or immutable reference when provided. A changing working tree is not a fixed candidate.
- Summarize user-visible changes, compatibility impacts, migration requirements, and known limitations.
- Map the critical paths to verification evidence; separate passed, failed, and not tested environments.
- Identify recovery options and ownership, based on actual project documentation rather than promises.
- Prepare a readiness recommendation: ready for review, blocked, or insufficient evidence. Do not publish, tag, or deploy as part of this workflow.

## Example

A desktop release changes receipt formatting. Review an actual printable output and saved settings compatibility; mark unsupported printer models untested rather than guaranteeing them.

## Acceptance gate

Each blocker has an explicit reason, evidence or missing evidence, and a next step. The final release decision is distinct from test execution.
