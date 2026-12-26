# Cross-UI drift register

What differs between the four NodeKAT surfaces today. Each UI's `DESIGN.md` is authoritative
for its own system; this file exists so a template, token, or component is not copied across
surfaces without re-tokenizing it.

Snapshots: nodekatai-site (moved artifacts, no commit pinned), docs `7004e81`,
fluidrag-admin-ui `FluidRAG@ef38a687`, fluidchat `608a01e`.

## Theme and canvas

| UI | Default theme | Mechanism | Base canvas | Container / raised |
| --- | --- | --- | --- | --- |
| nodekatai-site | dark only in production | none in the app; `design-system.html` has a `[data-theme="light"]` specimen preview | `#1e2125` Infrastructure Slate, `#0a0a0b` Obsidian Void | glass `rgba(255,255,255,0.03)` |
| docs | light-first, default follows OS | `:root` light, `.dark` on `<html>`, next-themes `defaultTheme: 'system'` | light `#ffffff`, dark `#1e2125` | light `#fcfcfd` / `#ffffff`; dark `#17191c` / `#14161a` |
| fluidrag-admin-ui | dark (store default) | `.dark` on `<html>` via Pinia theme store; no pre-paint script, so auth routes can flash light | light `#ffffff`, dark `hsl(240 10% 4%)` ~ `#09090b` | dark card `hsl(240 10% 6%)` ~ `#0e0e11`; domain cards use `bg-card/30` to `/60` + blur |
| fluidchat | dark, plus authored light and compact density | `<html>` attributes: `.dark` + `data-theme="dark"` or `data-theme="light"`; `data-density="compact"`; pre-paint cookie script `fc_theme` / `fc_density` | dark `#272a2e` layout / `#1e2125` container / `#2f3236` elevated; light `#f1f5f9` / `#f8fafc` / `#ffffff` | background ladder, 1px hairlines |

Only `#1e2125` (dark canvas/container) and `#f8fafc` (light text/canvas) are shared across
surfaces. The admin UI does not use `#1e2125`.

## Accent and semantic color

| UI | Primary accent | Light variant | Notes |
| --- | --- | --- | --- |
| nodekatai-site | `#38bdf8` Blueprint Cyan | `#075985` in the specimen light preview | single signal accent; destructive crimson `oklch(0.58 0.22 27)` / text `#f87171`; no other chromatic accent |
| docs | dark `#38bdf8`; light `--nk-accent #0284c7` for marks, `--nk-accent-text #0369a1` for text | see left | two-tone azure split in light because `#0284c7` is 4.1:1 on white; warn `#b45309`/`#f59e0b`, danger `#b91c1c`/`#f87171` |
| fluidrag-admin-ui | light `hsl(250 95% 65%)` ~ `#6d51fb`; dark `hsl(250 95% 70%)` ~ `#826afb` | source comment claims `#6366f1`, which is wrong | legacy Electric Indigo; `--accent` and `--ring` mirror `--primary`; hardcoded indigo/emerald/blue/purple/amber/red/rose/teal/yellow utilities used alongside tokens |
| fluidchat | dark `#59b9de`, light `#3d7287` | dark hover `#81d0e9`; light hover `#4b95b3` (UI/large only) | `#38bdf8` is wordmark literal only; cat glyph `#00a8ff`; full 10-step primary ramp and semantic token sets in both themes |

Consequence: there is no single "NodeKAT primary". Use the surface's own token, and do not copy
`#38bdf8`, `#0284c7`, `#59b9de`, or the admin indigo into another UI without an approved change.

## Typography

| UI | Body / UI | Display / accent | Mono |
| --- | --- | --- | --- |
| nodekatai-site | IBM Plex Sans | Audiowide wordmark at 2.5rem, 0.05em tracking | IBM Plex Mono |
| docs | IBM Plex Sans 400/500/600/700 | Audiowide wordmark at 18px only, 0.04em tracking | IBM Plex Mono 400/500/700 |
| fluidrag-admin-ui | Tailwind default system sans stack | none; system sans bold/black headings | Tailwind default mono stack for keys, IDs, hashes, secrets, raw errors |
| fluidchat | Montserrat variable 400-700, self-hosted | Audiowide 400 only: wordmark 20px, kicker 14px/0.14em, welcome accent, key highlights; never body/buttons/below 11px | system monospace stack |

Three different body families and three different Audiowide sizes across the brand system.
Marketing and docs share IBM Plex; FluidChat intentionally replaced NodeKAT_OD's Open Sans
with Montserrat (`R-FONT`). The admin UI ships no custom font and no wordmark.

## Shape and spacing

| UI | Radius set | Spacing / geometry notes |
| --- | --- | --- |
| nodekatai-site | `sm .375rem` (6), `md .5rem` (8), `lg .625rem` (10), `xl .75rem` (12), `2xl 1rem`, `3xl 1.5rem`, `full`; CTAs use 45-degree chamfers (10px primary, 8px outline) via `clip-path` | `xs 4`, `sm 8`, `md 16`, `lg 24`, `xl 32`, `2xl 48`, `3xl 80`, `4xl 112` px; full-width section bands, `-2deg` skew dividers |
| docs | `sm 4`, `md 6`, `lg 8`, `xl 12`, `full` | literal px spacing `2` to `96`; fixed shell: topbar 56, sidebar 280, TOC 224, measure 60rem (46rem at <=1023), sticky offset 88 |
| fluidrag-admin-ui | `--radius .75rem`; `sm 8`, `md 10`, `lg 12`, `xl` default 12 (same as `lg`), `2xl 16`, `3xl 24`, auth tiles 32, `full` | Tailwind 4px base; sidebar `16rem`, header `4rem`, main `p-6` (`1.5rem`), page stacks `space-y-6`/`space-y-8` |
| fluidchat | `xs 3`, `sm 7`, `base 10`, `lg 12`, pills `999`, circles `50%` | `4, 8, 12, 16, 20, 24, 32, 48` px default; compact `4, 8, 8, 12, 16, 16, 24, 32`; control heights `20/30/40/50` default, `14/21/28/35` compact |

No two surfaces share a radius scale. FluidChat comes closest to NodeKAT_OD; docs' 4/6/8/12
scale is unique; the admin UI's `--radius: 0.75rem` produces its own derived set.

## Elevation and surface language

- **nodekatai-site**: flat at rest, glass surfaces with `blur(10px)`, corner ticks on
  `PlateCard`/`SignatureFrame`, directional shadow on hover, cyan border shift.
- **docs**: flat at rest; sticky positioning, surface steps, 1px hairlines, 2px inset accent
  markers; `--nk-shadow-float` only on drawer, theme menu, TOC popover, search panel.
- **fluidrag-admin-ui**: glass content cards (`bg-card/30` to `/60` + `backdrop-blur-sm`),
  Tailwind default shadows plus `shadow-xl` panels and heavy auth shadow; hover lifts with
  `hover:shadow-md`/`lg`; gradient reveal bars on metrics/connectors.
- **fluidchat**: flat hairline-bordered surfaces layered by the background ladder; shadows are
  token-tinted and reserved for floating layers; evidence rail and sources stay in flow.

Do not reuse the admin UI's glass/blur recipe or the marketing site's corner ticks as a generic
NodeKAT card treatment. Each surface's card grammar is different.

## Component kits

| UI | Kit and location |
| --- | --- |
| nodekatai-site | custom React primitives in `nodekatai-site/site/src/components` (`PageHero`, `SectionHeader`, `ContrastMatrix`, `HairlineIndex`, `IconWell`, `FaqIndex`, `FaqGrid`, `LegalPage`, `PlateCard`, `PriceToggle`, `PricingTable`, `SignatureFrame`, `RefusalPlate`, `ConsentBanner`); authored icons `site/src/components/icons/assembly.tsx` via `index.ts` |
| docs | Fumadocs UI + Tailwind v4; `docs/components/nk/*` shell/search/toc/cards/steps/figure/landing/API; `docs/components/ui/*` callout/code-block/code-group/table; registration in `docs/components/mdx.tsx`; styles in `docs/app/styles/nk-*.css` |
| fluidrag-admin-ui | shadcn-vue/reka-ui wrappers in `FluidRAG/services/admin-ui/src/components/ui/*` with cva variants; domain components in `src/components/*.vue`; tokens in `src/style.css` + `tailwind.config.js`; no separate token module |
| fluidchat | no Tailwind; custom class system in `FluidChat/apps/web/src/styles/{app,chat,admin,settings,doc,share,graph-evidence,knowledge-base}.css` over `tokens/*.css`; components in `apps/web/src/components/*` |

## Theme, mode, and test gates

- **docs** gates contrast, copy, frontmatter, audience, links, and search index in
  `docs/scripts/check-*.mjs`; the contrast gate checks `--nk-bg` pairs only.
- **fluidchat** gates WCAG contrast pairs and dark-token fidelity in
  `apps/web/src/styles/tokens/tokens.contrast.test.ts` and `tokens.fidelity.test.ts`, and runs
  the shipped pre-paint theme script in `theme-boot.test.ts`.
- **fluidrag-admin-ui** has no theme, contrast, or motion gate; it has a Vitest suite only.
- **nodekatai-site** design work is governed by impeccable and `.impeccable/` artifacts; no
  automated design-token test was found.

## Voice and copy

- **nodekatai-site**: positioning and claims constrained by `nodekatai-site/PRODUCT.md` and
  `DESIGN.md`; outcome-led, no internal mechanics, no unverified metrics, no connector counts.
- **docs**: machine-checked reference voice in `docs/scripts/check-copy.mjs` and
  `docs/authoring/COPY-RULES.md`; public vs internal audience split; banned internal names,
  connectors, claims, and AI-slop terms; prose em dash banned on all pages; internal runbooks
  may use imperative steps.
- **fluidrag-admin-ui**: internal operator console; terse, literal, technical; connector names,
  config keys, and infrastructure terms are allowed; sentence-case headings; uppercase only for
  micro-kickers and status chips.
- **fluidchat**: customer-facing chat copy uses `NodeKAT`; `FluidChat`/`FluidRAG`/`Clerk`/`RAG`
  stay internal or are rewritten (`agentDisplayName('rag')` -> `Knowledge Base`); run-activity
  vocabulary and disclaimer punctuation are pinned by tests; internal admin surfaces may name
  connectors and diagnostics.

## Gotchas worth carrying across surfaces

- Design-system generation and enforcement are not shared across the four UI repos; this repo
  carries `scripts/validate_design_systems.py` and `scripts/sync_specimens.py`, while only the
  marketing site uses impeccable. There is no shared token pipeline between the four UI repos.
- Fonts are self-hosted in marketing, docs, and FluidChat; the admin UI relies on system fonts.
- Light-mode posture is bespoke per surface; there is no shared light-theme token set.
- Admin UI HSL variables are bare triplets: use `hsl(var(--primary) / alpha)`, never
  `rgba(var(--primary), ...)`; the `StatusBadge` healthy/info paths map to undefined Badge
  variants; `--accent` equals `--primary` so ghost/outline hover fills indigo; `rounded-lg` and
  `rounded-xl` both resolve to 12px.
- Docs maps only 16 Fumadocs `--color-fd-*` variables; overlay/info/warning/success/diff stay at
  Fumadocs defaults; the OpenAPI method badge `text-blue-600` utility is not emitted.
- FluidChat's `tokens.copilotkit.css` must load after CopilotKit's stylesheet; dark requires
  both `.dark` and `data-theme="dark"`; compact overrides spacing/control heights only;
  `--brand-font-size-xs` and `--brand-font-size-heading` are referenced but never defined.
- FluidChat's dark-token fidelity test reads `NodeKAT_OD/system/variables.css` by relative path
  from `apps/web/src/styles/tokens/`, so moving `NodeKAT_OD` breaks the gate.
