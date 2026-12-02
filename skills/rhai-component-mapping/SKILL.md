---
name: rhai-component-mapping
description: The RHAI group's component mapping — Jira component names to repository keys, the resolver's Phase 1 hints. Declares and loads the source.
source:
  id: mapping
  url: self
  ref: HEAD
  paths:
    - config/rhai/component-repositories.yaml
  role: mapping
---

# RHAI component mapping

Jira component names → repository keys, kept in this repository. Phase 1
of resolution turns a ticket's Jira components into repository-key hints
via this mapping; Phase 2 confirms or overrides every hint with
architecture evidence.

## What it holds

`config/rhai/component-repositories.yaml` — a `components:` table mapping
each Jira component name to one or more repository keys. Every key must
exist in the architecture context's component map, or the run stops at
load time.

## How to read it

- The keys are **hints only** — maintained by people, sometimes stale.
  The resolver treats them as starting points, never answers.
- An override recorded in a result is a signal this mapping may need
  maintenance.

## Loading

```bash
python3 skills/rhai-component-mapping/scripts/load.py --out <dir>
```

Snapshots the mapping at this repository's HEAD (a `self` source) and
records the commit in `<dir>/manifest.json`. Deterministic — no model.
The loading rules are the repository-resolution skill's; this skill
carries only the declaration and the description.
