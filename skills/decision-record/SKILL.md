---
name: decision-record
description: Write a concise architectural or product decision record when a real tradeoff affects future implementation or maintenance.
---

# Decision record

## Workflow

- Identify the decision, relevant constraints, and why it matters now.
- List two or more genuinely feasible options when available. Explain what each gives up, not just what it adds.
- Select or record the chosen option separately from assumptions. Include contrary evidence that could reverse the decision.
- Record consequences, owner if known, decision date if supplied, and a trigger for reconsideration.
- Limit the record to the scope that will help future maintainers. Do not fabricate a prior decision.

## Example

For settings storage, record why a local JSON file is sufficient for one-user desktop use and when multi-user concurrent editing would require another design.

## Acceptance gate

A later reader can reconstruct the context, alternatives, decision, consequences, and revisit condition. Pending decisions are labeled pending.
