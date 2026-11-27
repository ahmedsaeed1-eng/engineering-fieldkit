---
name: engineering-handoff
description: Prepare an engineering handoff after a bounded task or investigation so another maintainer can continue without repeating verified work.
---

# Engineering handoff

## Workflow

- Summarize the original request, current outcome, and scope that remained untouched.
- List the files or components changed with reasons, not exhaustive incidental details.
- Record verification as observations: check, environment, result, and any failure or limitation.
- Write the next useful steps in dependency order with a concrete success condition.
- Preserve unresolved decisions and blockers. Avoid including secrets, personal information, or temporary environment details that are irrelevant to handoff.

## Example

"Export now includes discount; invoice totals unchanged. Two unit tests passed locally. Print preview not checked because printer unavailable. Next: verify one discounted receipt in preview."

## Acceptance gate

A maintainer can identify the current state, avoid repeating known checks, and pick the next meaningful action. No unsupported claim of completion.
