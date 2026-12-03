# Operations Playbook

[![CI](https://github.com/EricChavy/operations-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/EricChavy/operations-playbook/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

A working toolkit for running a multi-project operation without the founder in the middle of it. It covers the SOPs, workflow diagrams, governance frameworks, templates and small automations I use to run a portfolio of 35+ concurrent client projects.

Everything here is **sanitised**: no client data, no pricing, no internal IDs. Names are replaced with placeholders such as `[CLIENT]` and `[VENDOR]`.

## Why this exists

Founder-led businesses hit the same wall. Every approval, every client email and every status check routes through one person. This playbook is the set of mechanisms that removes that dependency in stages, with a measurable path from "founder approves everything" to "founder approves exceptions."

## Contents

| Folder | What's inside |
|---|---|
| [`workflows/`](workflows) | Mermaid diagrams: project lifecycle, order-to-cash, procurement-to-PO, escalation, approval routing |
| [`sops/`](sops) | Step-level SOPs with owner, trigger, inputs, steps, exceptions and metrics |
| [`frameworks/`](frameworks) | 30/60/90 plan, delegation ladder, RACI, decision rights, operating cadence |
| [`templates/`](templates) | EOD update, project intake, weekly cash review, vendor scorecard, decision log |
| [`case-studies/`](case-studies) | Problem, approach, mechanism and result write-ups |
| [`automation/`](automation) | Python utilities with tests (project ID validation, EOD formatting, stale-project detection) |
| [`.github/`](.github) | CI: tests and Markdown link/lint checks |

## Quick start

1. Read the [operating cadence](frameworks/operating-cadence.md) to see how the pieces fit.
2. Walk the [project lifecycle](workflows/project-lifecycle.md) diagram.
3. Open any SOP in [`sops/`](sops) to see the level of execution detail.

```bash
# run the automation tests
cd automation
python -m pip install -r requirements.txt
python -m pytest -q
```

## Design principles

1. **One owner per step.** Shared ownership is no ownership.
2. **Trigger-based, not memory-based.** Every SOP starts with what fires it.
3. **Exceptions are documented.** The happy path is easy; the playbook earns its keep on edge cases.
4. **Each process has a metric.** If it can't be measured, it can't be improved.
5. **Approval thresholds are explicit.** Decisions below a threshold are delegated by default.

## Naming conventions

- Projects: `FF_[CLIENT]_[###]` style, i.e. `PREFIX_CLIENT_NNN` (validated in [`automation/project_ids.py`](automation/project_ids.py))
- SOPs: `[DOMAIN]-[NNN]` e.g. `SAL-001`, `FIN-003`, `PRC-001`
- Files: kebab-case, one SOP per file

## License

MIT. Use, adapt and fork freely. See [LICENSE](LICENSE).
