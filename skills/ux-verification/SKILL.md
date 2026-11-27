---
name: ux-verification
description: Review an implemented user flow against observable interaction, accessibility and state requirements; use for focused product UX verification.
---

# UX verification

## Workflow

- Define the user's goal and the shortest representative path through the flow.
- Use actual observed screens and behavior, where available. Keep proposed design improvements separate from verified defects.
- Compare initial, loading, empty, success, and failure states if relevant; include keyboard navigation and textual feedback when present.
- Check preservation of entered data after a correctable failure. Consider labels, focus, readability, and layout at expected viewport sizes.
- Prioritize blockers before cosmetic issues. For each finding, state the observed result, expected result, and reproducible steps on the user-authorized product.

## Example

On an invoice form, a missing required date should highlight the field and keep the entered customer name and line items intact.

## Acceptance gate

Document actual path(s), tested screen or viewport, and checks not observed. A static mockup is not evidence that a live workflow succeeds.
