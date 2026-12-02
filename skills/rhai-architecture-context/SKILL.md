---
name: rhai-architecture-context
description: The RHAI group's architecture context — the pinned component documents and repository data the resolver cites as evidence. Declares and loads the source.
source:
  id: architecture
  url: https://github.com/opendatahub-io/architecture-context
  ref: main
  paths:
    - architecture/rhoai-3.6/
    - overlays/
  role: architecture
---

# RHAI architecture context

The source behind every repository assignment: the pinned snapshot of
[opendatahub-io/architecture-context](https://github.com/opendatahub-io/architecture-context)
that the resolver cites as evidence. Nothing else justifies an assignment.

## What it holds

- `architecture/rhoai-3.6/` — one document per component, named by
  repository key, plus `component-map.json`, the repository data
  (key → namespace, name, fork lineage).
- `overlays/` — dated corrections layered on the version folders.

## How to read it

- The **repository key** is the vocabulary: component documents, the
  component map, and resolution results all speak in keys.
- `component-map.json` is where repository details come from — never
  build a namespace or URL from memory.
- Each entry's `lineage` is the fork chain, origin first. The resolver
  publishes the **contribution** level (the `opendatahub-io` entry when
  one exists, otherwise the origin), never the product fork.
- The source's own root files (`AGENT_USAGE.md`, `INDEX.md`) come along
  with the snapshot as reading guidance; this skill's description
  supersedes them where they disagree.

## Loading

```bash
python3 skills/rhai-architecture-context/scripts/load.py --out <dir>
```

The declared `ref` is `main`: each load resolves whatever `main` points
at **right then**, so every run gets the latest content of the pinned
version folder — upstream fixes are picked up with no one intervening.
The resolved commit is recorded in the manifest, so each run's evidence
is attributable to exactly what it read.

The loader snapshots the declared paths from git objects (never a
working tree), hashes every file, and writes `<dir>/manifest.json`.
Loading is deterministic — no model. The loading rules are the
repository-resolution skill's; this skill carries only the declaration
and the description.
