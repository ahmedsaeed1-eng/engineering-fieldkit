![Engineering Fieldkit notebook](assets/fieldkit.svg)

# Engineering Fieldkit

Seven original, focused instruction packs for ordinary software-engineering work.
Use the relevant playbook to reduce rework, clarify decisions, and check
observable behavior. Each playbook is usable independently and requires no
integration, network or executable agent.

[![GitHub stars](https://img.shields.io/github/stars/ahmedsaeed1-eng/engineering-fieldkit?style=flat-square&color=e1a642)](https://github.com/ahmedsaeed1-eng/engineering-fieldkit/stargazers) [![Pack validation](https://github.com/ahmedsaeed1-eng/engineering-fieldkit/actions/workflows/ci.yml/badge.svg)](https://github.com/ahmedsaeed1-eng/engineering-fieldkit/actions/workflows/ci.yml)

| <img src="https://img.shields.io/badge/Fieldkit-7%20skills-78583e?style=for-the-badge" alt="Seven skills"> | <img src="https://img.shields.io/badge/Validator-offline-25857d?style=for-the-badge" alt="Offline validator"> | <img src="https://img.shields.io/badge/License-MIT-6758a6?style=for-the-badge" alt="MIT license"> | <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Optional validator requires Python 3.10+"> |
| :---: | :---: | :---: | :---: |

## Index cards

| When you are doing… | Read this card | Leave with… |
| :--- | :--- | :--- |
| A bounded bug fix or change | [Incremental change](skills/incremental-change/SKILL.md) | Scope and invariant |
| A new or corrected behavior | [Test-first behavior](skills/test-first-behavior/SKILL.md) | Observable checks |
| Ambiguous product terms | [Domain glossary](skills/domain-glossary/SKILL.md) | Definitions and ambiguities |
| A tradeoff with lasting consequences | [Decision record](skills/decision-record/SKILL.md) | Alternatives and revisit condition |
| Reviewing an actual user flow | [UX verification](skills/ux-verification/SKILL.md) | Evidence and expected behavior |
| Assessing a candidate release | [Release readiness](skills/release-readiness/SKILL.md) | Readiness recommendation |
| Passing work to another developer | [Engineering handoff](skills/engineering-handoff/SKILL.md) | Verified status and next steps |

## Use the pack

The Markdown cards use a small `SKILL.md` frontmatter convention (name and
description) followed by a workflow, concrete example, and acceptance gate.
Read one card at a time or attach its content to your own development request.
For example, provide the test-first card alongside a description of your broken
date filter and ask your assistant to use that workflow on the relevant files.

For clients such as Codex or Claude that support skill discovery, follow the
client's own instructions for importing a folder containing `SKILL.md`.
No automatic installation, invocation, or client-specific behavior is
guaranteed by this release. The files can also be used without any skill-aware
client as ordinary development checklists.

## Maintainer checks

Python 3.10+ is only required for the optional offline validator.
Run these from the project root:

```sh
python tools/validate_pack.py
python tools/validate_pack.py --json
python -m unittest discover -s tests -v
```

The validator checks the supplied pack's narrow frontmatter format, skill
folder naming, required sections, relative Markdown file links outside fenced code examples, and size.
It does not execute skills, inspect their behavior in an agent, assess
security, or claim compatibility with every client.

## Notes and license

These are independent workflow documents, not an automated engineering agent.
No automatic access, commands, or permissions are granted by a skill.
The pack is available under [MIT](LICENSE). See [credits](THIRD_PARTY.md).

For automation, `--json` emits schema version 1 with `valid` and a list of
`findings`. The exit status remains 0 for a valid pack and 1 for findings.
