---
name: domain-glossary
description: Resolve terms and roles used inconsistently in product requirements, schemas, and interfaces before choosing names or interpreting workflows.
---

# Domain glossary

## Workflow

- Extract terms from supplied product language and relevant implementation boundaries. Do not rename code merely to tidy the glossary.
- For each ambiguous term, capture preferred term, meaning, excluded meaning, and example.
- Distinguish roles, entities, states, and actions. Record unresolved synonyms as decisions, not facts.
- Check for language or regional differences. Confirm consequential interpretations against product evidence; when ambiguous, preserve alternatives.
- Reuse the glossary when drafting requirements, data contracts, or UI labels.

## Example

A subscription can be "expired" (end date passed), "suspended" (access manually disabled), or "canceled" (renewal stopped). They are not interchangeable.

## Acceptance gate

Each frequently used term has one defined meaning or a visible unresolved ambiguity. No undocumented semantic changes are introduced.
