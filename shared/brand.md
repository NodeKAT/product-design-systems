# NodeKAT shared brand foundations

These are the brand elements and copy constraints shared across NodeKAT product surfaces.
Each UI's own `DESIGN.md` is authoritative for its tokens, components, and layout; this file
does not override a surface's design system.

## Name and wordmark

- Product name: `NodeKAT` (Node Knowledge Assembly Tool).
- Wordmark font: `Audiowide`, reserved for the `NodeKAT` wordmark and a small number of
  high-emphasis accents where a surface explicitly allows it.
- Emblem and logos live in the UI repos, not here:
  - marketing site: `nodekatai-site/site/public/` (`NodeKAT-cat-blue.svg`, wordmark and raster assets)
  - FluidChat: `FluidChat/apps/web/src/assets/logo/` (`NodeKAT-cat-blue.svg`, `NodeKAT-cat.svg`,
    `NodeKAT-cat-inverted.svg`, `nodekat-email-logo.png`)
  - docs: `docs/public/brand/emblem.svg` and the `Emblem` component in
    `docs/components/nk/emblem.tsx` (sourced from the site mark)
  - FluidRAG admin UI: no NodeKAT mark is shipped in the admin UI source; the header reads
    `Admin Dashboard`

## Core palette

The shared slate foundation is stable across surfaces:

| Role | Value | Where it comes from |
| --- | --- | --- |
| Infrastructure slate | `#1e2125` | marketing site and docs dark canvas, FluidChat `--brand-color-bg-container` |
| Obsidian void | `#0a0a0b` | marketing site deep band |
| Sovereign white | `#f8fafc` | primary text in dark themes, light canvas in docs and FluidChat light |
| Muted slate | `#94a3b8` | secondary text in marketing site and docs dark |

The accent is **not** identical across surfaces. Each surface's `DESIGN.md` and
`shared/drift.md` define its actual accent; do not assume the marketing site's blueprint cyan
is the accent in every UI.

## Typography

| Surface | Body / UI | Accent / wordmark | Mono |
| --- | --- | --- | --- |
| Marketing site | IBM Plex Sans | Audiowide wordmark only | IBM Plex Mono |
| Docs | IBM Plex Sans | Audiowide wordmark and brand lockup | IBM Plex Mono |
| FluidRAG admin UI | Tailwind default sans stack (no custom font import) | none; system bold/semibold headings | Tailwind default mono stack |
| FluidChat | Montserrat (variable, self-hosted) | Audiowide (self-hosted, constrained use) | system monospace stack |

The custom fonts used in product surfaces are open-licensed (IBM Plex, Montserrat,
Audiowide). Fonts are vendored in the UI repos; do not add a runtime font CDN to an
air-gapped surface. The FluidRAG admin UI uses Tailwind's system sans/mono stacks and ships
no custom font.

## Voice and copy constraints

Across external surfaces (marketing site, docs, FluidChat):

- Clear, direct, zero-fluff, outcome-led. No generic AI hype, inflated verbs, or filler.
- Never name internal infrastructure or stack components in customer-facing copy. That includes
  `FluidRAG`, `FluidChat`, `FluidCode`, `Clerk`, `FalkorDB`, `Neon`, `R2`, `D1`, `config-api`,
  `Workers`, `Mode Two`, `tenant` vocabulary, and unshipped connectors.
- Do not claim unverifiable outcome-metric percentages, uptime/SLA promises, data export,
  self-serve document deletion, or self-serve SSO. Pricing is linked, not quoted.
- No prose em dashes on docs pages (enforced on public and internal pages); use commas, full
  stops, or parentheses.
- Keep product codenames out of customer-facing copy. `FluidChat` is an internal codename; the
  customer-facing product is NodeKAT.

Internal surfaces (FluidRAG admin UI) use dense operator language and may name connectors,
configuration keys, and infrastructure. They still follow the naming rules for any text that
leaves the operator console.

Machine-checked rules live in:
- `docs/scripts/check-copy.mjs` and `docs/authoring/COPY-RULES.md`
- `nodekatai-site/PRODUCT.md` for marketing claims and positioning
- `nodekatai-site/DESIGN.md` for marketing copy constraints

## Assets and fonts policy

- Assets and font binaries stay in their owning UI repo. This repo stores documentation,
  tokens, and specimens, not duplicate binaries.
- Air-gapped surfaces (FluidChat, hosted docs, marketing site) must self-host fonts and avoid
  runtime CDNs.
