# product-design-systems

Design systems for every NodeKAT product UI, one directory per surface.

| UI | Directory | Source repo | Package |
| --- | --- | --- | --- |
| Marketing site | `nodekatai-site/` | `nodekatai-site` | `DESIGN.md`, `design-system.html`, `.impeccable/` (moved canonical artifacts) |
| Documentation site | `docs/` | `docs` | `DESIGN.md`, `design-system.html`, `tokens.json` |
| FluidRAG admin config UI | `fluidrag-admin-ui/` | `FluidRAG/services/admin-ui` | `DESIGN.md`, `design-system.html`, `tokens.json` |
| FluidChat web chat UI | `fluidchat/` | `FluidChat/apps/web` | `DESIGN.md`, `design-system.html`, `tokens.json` |

Shared brand foundations and cross-UI differences live in `shared/`.

## What is in each directory

- `DESIGN.md` is the canonical written system for agents and reviewers. YAML frontmatter carries
  normative tokens; the prose carries the rules, component anatomy, states, themes, voice,
  gotchas, and exact source paths.
- `tokens.json` is the complete machine-readable token snapshot for the three UIs added here.
  It holds full theme maps, density/mode overrides, shadows, motion, and breakpoints that do not
  fit the DESIGN.md frontmatter. It records the source repo, commit, and files it was read from.
- `design-system.html` is a self-contained visual specimen that opens from disk with no build
  step. Use it to inspect palette, type, spacing, and component states.
- `nodekatai-site/` also carries the moved `.impeccable/` artifacts (`design.json`,
  `design-full.md`, `surfaces/`, and design-process files). The `nodekatai-site` repo keeps
  symlinks to these files plus its local hook config.

## Source of truth

The UI repo remains the build source of truth for tokens and components. This repo records
what those repos currently implement, with exact file paths in each `Source Map` section and a
snapshot commit in each `tokens.json`.

When a UI's tokens or components change:

1. Make and approve the change in the UI repo.
2. Update that UI's `DESIGN.md`, `tokens.json`, and `design-system.html` in the same change.
3. Update `shared/drift.md` if the change affects a cross-UI difference.

Design systems describe the UI as implemented. Intentional separation and legacy drift are
recorded as findings, not silently normalized. In particular, `fluidrag-admin-ui/` documents the
current legacy indigo/gradient/glass admin theme, not a target NodeKAT redesign.

## Reading order for an agent

1. `shared/brand.md` for brand, naming, and voice constraints that apply everywhere.
2. The UI's `DESIGN.md`.
3. `tokens.json` when an exact value is needed.
4. `shared/drift.md` before sharing a component or token across surfaces.

## nodekatai-site checkout contract

`nodekatai-site` keeps tracked symlinks into this repo for its canonical design artifacts
(`DESIGN.md`, `design-system.html`, `.impeccable/design-full.md`, `.impeccable/design.json`,
and `.impeccable/{surfaces,critique,mocks,questions,review}`). Those links resolve only when
both repos are checked out as siblings with this exact directory name:

```text
<workspace>/
├── nodekatai-site/
└── product-design-systems/
```

A standalone clone of `nodekatai-site` has dangling links, so impeccable context and the
design-system rules in `AGENTS.md` will not resolve. Clone this repo beside `nodekatai-site`
before working on site design. Do not replace the links with tracked copies.
`scripts/validate_design_systems.py` verifies the symlink targets when the sibling repo is
present.

## Conventions

- Do not invent tokens or components. Every value and rule must be traceable to source.
- Keep design-system docs free of runtime config and secrets.
- Do not duplicate source CSS token files here. `tokens.json` and the Source Map keep the
  snapshot and provenance without creating a second editable token source.
- Run `python3 scripts/validate_design_systems.py` after editing `DESIGN.md`, `tokens.json`,
  or the specimens. It checks colors, token references, radius consistency, and the site
  symlinks (requires PyYAML).
- Run `python3 scripts/sync_specimens.py --write` when FluidChat plan-card copy or period
  switch CSS, or the admin StatusBadge mapping, changes in the source repos. It regenerates
  those high-risk specimen sections from source (`--check` without the flag reports drift).
