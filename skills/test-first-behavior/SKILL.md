---
name: test-first-behavior
description: Define observable regression tests for software behavior changes and interpret results; use for fixes or features, not unrelated testing campaigns.
---

# Test-first behavior

## Workflow

- Translate the request to an input, observable output, and important invariant.
- Choose the lowest-cost test that exercises the actual boundary, not a mock that bypasses the behavior of interest.
- For defects, capture the failing case before implementing a fix when the environment permits. If it cannot be reproduced, record that explicitly.
- Include one nearby non-regression case and a boundary value if materially relevant.
- Inspect the result after the change. A test that never exercises the affected logic does not establish the fix.

## Example

A date filter should include records on its final date. Use records on the start date, end date, and the day after; expect the first two only. Retain a test for an empty result.

## Acceptance gate

Report failing-before/passing-after when observed, exact boundary covered, and checks not run. Do not infer platform compatibility from one environment.
