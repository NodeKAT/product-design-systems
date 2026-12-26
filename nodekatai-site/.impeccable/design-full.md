---
name: NodeKAT
description: Sovereign AI Knowledge Engine — precision-engineered dark infrastructure for deterministic, cited institutional knowledge.
colors:
  blueprint-cyan: "#38bdf8"
  blueprint-cyan-tint: "rgba(56, 189, 248, 0.1)"
  blueprint-cyan-border: "rgba(56, 189, 248, 0.25)"
  infrastructure-slate: "#1e2125"
  obsidian-void: "#0a0a0b"
  footer-obsidian: "#070809"
  shader-midnight-steel: "#102d52"
  shader-deep-teal: "#0e4d64"
  sovereign-white: "#f8fafc"
  graphite-surface: "#374151"
  input-surface: "rgba(55, 65, 81, 0.5)"
  glass-surface: "rgba(255, 255, 255, 0.03)"
  glass-dropdown: "rgba(30, 33, 37, 0.96)"
  muted-slate: "#94a3b8"
  subtle-slate: "#64748b"
  hairline-border: "rgba(248, 250, 252, 0.1)"
  elevated-border: "rgba(248, 250, 252, 0.2)"
  destructive-crimson: "oklch(0.58 0.22 27)"
  destructive-text: "#f87171"
typography:
  wordmark:
    fontFamily: "Audiowide, cursive"
    fontSize: "2.5rem"
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: "0.05em"
  display:
    fontFamily: "IBM Plex Sans, sans-serif"
    fontSize: "3.75rem"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "IBM Plex Sans, sans-serif"
    fontSize: "2.25rem"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "-0.025em"
  title:
    fontFamily: "IBM Plex Sans, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 600
    lineHeight: 1.4
    letterSpacing: "-0.01em"
  body:
    fontFamily: "IBM Plex Sans, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.625
    letterSpacing: "0em"
  label:
    fontFamily: "IBM Plex Sans, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 700
    lineHeight: 1.33
    letterSpacing: "0.1em"
  mono:
    fontFamily: "IBM Plex Mono, ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: "0em"
rounded:
  sm: "0.375rem"
  md: "0.5rem"
  lg: "0.625rem"
  xl: "0.75rem"
  2xl: "1rem"
  3xl: "1.5rem"
  full: "9999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  2xl: "48px"
  3xl: "80px"
  4xl: "112px"
components:
  button-primary:
    backgroundColor: "{colors.blueprint-cyan}"
    textColor: "{colors.infrastructure-slate}"
    rounded: "chamfered 10px"
    padding: "13px 28px"
  button-outline:
    backgroundColor: "transparent"
    textColor: "{colors.sovereign-white}"
    rounded: "chamfered 8px"
    padding: "10px 20px"
  card-glass:
    backgroundColor: "{colors.glass-surface}"
    textColor: "{colors.sovereign-white}"
    rounded: "{rounded.sm}"
    padding: "24px 28px 20px"
  input-floating:
    backgroundColor: "{colors.input-surface}"
    textColor: "{colors.sovereign-white}"
    rounded: "{rounded.md}"
    padding: "20px 12px 8px 12px"
---

# Design System: NodeKAT

## Overview

**Creative North Star: "The Sovereign Assembly Blueprint"**

NodeKAT's visual system embodies precision-engineered dark infrastructure where scattered institutional knowledge locks into structured, cited nodes without visual noise. Designed with senior enterprise infrastructure, cloud, and cybersecurity gravitas, the interface pairs deep slate containment with luminous cyan telemetry to communicate deterministic accuracy and complete data sovereignty.

The aesthetic is engineered, restrained, and deterministic. Every surface is intentionally quiet at rest—dark slate canvases, hairline borders, and frosted glass panels—so that verified signals, numbers, and clear copy carry the weight. It explicitly rejects generic neon-purple AI hype, rainbow gradients, and noisy dashboard clutter.

**Key Characteristics:**
- **Sovereign Dark Canvas:** Deep slate and obsidian backgrounds anchor every page in calm, high-contrast authority.
- **Architectural Precision:** Crisp `1px` hairlines, `-2deg` skewed section dividers, and luminous cyan signals evoke structured infrastructure without decorative background grids.
- **Tonal Containment:** Depth is achieved through dark-to-deeper surface shifts and frosted glass layering rather than heavy drop shadows.
- **Zero-Fluff Restraint:** Visual hierarchy relies on crisp typography, generous breathing room, and disciplined use of a single primary accent.

## Colors

The palette is built around a quiet dark-slate foundation punctuated by a single, high-clarity cyan accent reserved for verified signals and primary actions.

### Primary
- **Blueprint Cyan** (`blueprint-cyan`): Signal-clear cyan used for the NodeKAT wordmark, primary CTA fills, active navigation indicators, focus rings, icon wells, and status badges. Its rarity is what gives it authority.
- **Blueprint Cyan Tint** (`blueprint-cyan-tint`): Low-opacity cyan wash used behind subtle hover highlights and back-to-top controls.
- **Blueprint Cyan Border** (`blueprint-cyan-border`): Translucent cyan stroke used on hovered cards, active pills, and icon-well rings.

### Neutral
- **Infrastructure Slate** (`infrastructure-slate`): The foundational page and section canvas, as well as the high-contrast text color on Blueprint Cyan buttons.
- **Obsidian Void** (`obsidian-void`): Deeper black-slate surface used for alternating sections, contact bands, gradient transitions, and the site footer.
- **Sovereign White** (`sovereign-white`): Crisp off-white used for primary headings, body foreground, and high-contrast text.
- **Graphite Surface** (`graphite-surface`): Secondary neutral fill used for muted badges, secondary buttons, and inactive icon containers.
- **Input Surface** (`input-surface`): Semi-translucent dark graphite fill for form inputs and textareas so fields sit cleanly inside glass containers.
- **Glass Surface** (`glass-surface`): Ultra-subtle translucent white fill paired with backdrop blur for elevated cards and modal containers.
- **Glass Dropdown** (`glass-dropdown`): High-opacity dark frosted surface used for floating navigation menus and mobile drawers to preserve legibility over scrolling content.
- **Muted Slate** (`muted-slate`): Mid-tone cool gray (~6.1:1 on `#1e2125`) for secondary descriptions, supporting paragraphs, and resting form labels.
- **Subtle Slate** (`subtle-slate`): Low-emphasis gray (~3.0:1 on `#1e2125`); use only for large text, icons, or non-essential legal metadata, never for small interactive labels.
- **Hairline Border** (`hairline-border`): Whisper-thin light stroke separating cards, inputs, and structural dividers without visual heaviness.
- **Elevated Border** (`elevated-border`): Slightly brighter hairline border used on dropdown panels, status badges, and hovered glass containers.

### Semantic
- **Destructive Crimson** (`destructive-crimson`): Reserved for invalid input borders and error surface washes.
- **Destructive Text** (`destructive-text`): High-contrast light crimson (~7.2:1 on `#1e2125`) reserved for inline form validation messages and error alerts.

### Named Rules
**The Signal-Only Cyan Rule.** Blueprint Cyan (`#38bdf8`) is reserved for primary actions, active states, focus rings, and key brand anchors—never use it for large background fills or decorative multi-color gradients.

**The Single-Accent Discipline Rule.** Do not introduce competing purple, magenta, or rainbow AI gradients anywhere on the site; multi-tone depth in the hero geometric wave shader stays strictly within Obsidian Void (`#0a0a0b`), Infrastructure Slate (`#1e2125`), Midnight Steel (`#102d52`), Deep Teal (`#0e4d64`), and Blueprint Cyan (`#38bdf8`).

## Typography

**Display Font:** IBM Plex Sans (with sans-serif fallback)
**Body Font:** IBM Plex Sans (with sans-serif fallback)
**Monospace Font:** IBM Plex Mono (tokens, telemetry tags, and code)
**Brand Wordmark Font:** Audiowide (with cursive fallback) — used strictly for the `NodeKAT` brand wordmark in the header, hero display lockup, and footer.

**Character:** Engineered, crisp grotesk clarity paired with a technical, precision-machined wordmark. IBM Plex Sans and IBM Plex Mono share matched x-heights and proportions so long technical explanations, tabular tokens, and telemetry tags scan effortlessly.

### Hierarchy
- **Display** (700 weight, `3.75rem` / 60px desktop scaling down to `2.25rem` / 36px mobile, 1.25 line-height): Hero titles and primary landing statements.
- **Headline** (600 weight, `2.25rem` / 36px desktop scaling from `1.875rem` / 30px, 1.25 line-height, `-0.025em` tracking): Section headings and subpage hero titles.
- **Title** (600 weight, `1.25rem` / 20px, 1.4 line-height): Card headings, feature titles, and form headers.
- **Body** (400 weight, `1rem` / 16px, 1.625 line-height): Standard narrative copy and descriptions, constrained to comfortable reading widths (`max-w-xl` to `max-w-2xl`).
- **Label** (700 weight, `0.75rem` / 12px, 1.33 line-height, `0.1em` tracking, uppercase): Status badges, footer column headers, uppercase header CTAs, and key labels inside tables and matrices.

### Named Rules
**The Wordmark Containment Rule.** Audiowide is reserved exclusively for the `NodeKAT` wordmark; never use it for section headings, body copy, or UI labels.

**The Scannable Measure Rule.** Narrative paragraphs and subheadings are constrained to `max-w-xl`–`max-w-2xl` so lines remain effortless to read across wide desktop viewports.

**The No-Kicker Rule.** A mono label never sits above a heading, at page, section, or card level. Labels live inside data: matrix columns and headers, table cells, footer groups, form fields, and status. The heading carries its own weight.

## Layout

The site uses a full-width dark section rhythm anchored by centered `container` / `max-w-6xl`–`max-w-7xl` content frames with `24px` (`1.5rem`) horizontal padding on desktop and `16px` (`1rem`) on mobile.

- **Section Cadence:** The hero closes with a flat `border-y` 3-column summary strip directly into Infrastructure Slate (`#1e2125`); lower bands alternate between Infrastructure Slate and Obsidian Void (`#0a0a0b`), separated by skewed (`-2deg`) `96px` (`6rem`) diagonal section dividers with generous bottom padding (`pb-36 md:pb-44`) above skew edges.
- **Grid Structure:** The hero centers display copy over a single Institutional Context Graph (`max-w-[640px]`); deployment cards use a 3-column grid (`gap-7`) and team workflows use a 2×2 hairline-divided index.
- **Hero Shader Layering:** The hero sits over a full-bleed WebGL geometric diagonal wave shader (`-28°` triangle-folded ridges) with a directional left-to-right scrim (`from-[#1e2125]/85`) for text legibility and `prefers-reduced-motion` freeze. Content bands use plain `Infrastructure Slate` or `Obsidian Void` canvases (`z-0`)—never tiled CSS grid-line backgrounds.

### Named Rules
**The Plain Canvas Rule.** Content sections rely on clean `Infrastructure Slate` / `Obsidian Void` tonal alternation, `-2deg` skewed dividers, and `1px` hairlines—never tiled CSS gradient grids or heavy decorative textures behind text.

## Elevation & Depth

This system uses **Tonal Containment & Precision Hairlines** rather than heavy structural drop shadows or neon halos. At rest, surfaces are flat and separated by dark-to-deeper background shifts and `1px` hairline borders. Depth is communicated through frosted translucency (`backdrop-filter: blur(10px)` on glass surfaces and `blur(32px)` on floating dropdowns), crisp `1px` inner top highlights on primary actions, and directional shadows on elevated menus.

### Shadow Vocabulary
- **Tactile Action Edge** (`box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.35), 0 1px 2px rgba(0, 0, 0, 0.4)` shifting to `0 6px 16px rgba(0, 0, 0, 0.55)` on hover): Crisp machined edge on primary Blueprint Cyan CTAs without zero-offset neon blur.
- **Surface Hover Depth** (`box-shadow: 0 8px 28px rgba(0, 0, 0, 0.45)`): Neutral directional elevation revealed on interactive card hover alongside a Blueprint Cyan border shift.
- **Dropdown Depth** (`box-shadow: 0 20px 40px -10px rgba(0, 0, 0, 0.7)`): Deep shadow used exclusively on floating navigation dropdowns and mobile menus so they separate cleanly from underlying content.

### Named Rules
**The Flat-At-Rest Rule.** Content cards and form containers carry zero drop shadow at rest; rely on hairline borders and glass translucency, revealing directional depth only on hover or focus.

### Motion
Motion is authored per surface, never applied as a section-wide entrance. Three devices exist today, all of them one-shot:
- **Spine reveal** (`500ms` exponential ease-out, `scaleY` from the top): the escalation path in a solution hero draws itself once on load.
- **Stop fade** (`400ms` ease-out, `opacity`, `90`–`110ms` stagger): the dots along a path appear in reading order, so the sequence is legible before the eye reaches the text.
- **Citation pulse** (`900ms`, background tint to `12%` Blueprint Cyan and back): fires once on the citation chip to say "this is the record the answer used".

**The One-Move Rule.** A section gets at most one authored motion. Never parallax, never scroll-jacking, never a loop in a content band, never the same entrance on every section. `prefers-reduced-motion: reduce` freezes every device at its final state, so nothing is lost when motion is off. Hover may add emphasis (a rule brightening to Blueprint Cyan, a label stepping up one slate) but it never reveals information that is hidden at rest.

## Shapes

The form language pairs crisp, engineered geometry with tight technical corners—avoiding soft SaaS pills and nested rounded boxes:
- **Buttons & Precision Controls:** Tight technical corners (`6px` radius, `sm`) for primary solid CTAs and compact header outline CTAs.
- **Inputs, Cards & Panels:** Engineered architectural corners (`6px`–`8px` radius) for feature frames, text fields, and glassmorphic form panels.
- **Floating Menus & Showcase Frames:** Medium-large curves (`12px`–`24px` radius) reserved for floating dropdowns and hero media frames.
- **Circular Indicators:** Full-pill (`9999px` radius) reserved strictly for `8px` status dots and the floating back-to-top control—never for buttons or eyebrow tags.

## Components

Components feel **precision-locked and tactile**: crisp `1px` hairline borders, floating-label inputs that snap to Blueprint Cyan on focus, and machined primary CTAs that lift subtly (`-1px`) on hover.

### Buttons
- **Shape:** Precision 45° chamfered corners (`10px` cut on top-right/bottom-left for primary CTAs; `8px` cut for compact header outline CTAs) via `clip-path`, giving CTAs an unmistakable machined blueprint silhouette rather than generic rounded rectangles.
- **Primary:** Blueprint Cyan fill (`#38bdf8`) with Infrastructure Slate bold text (`#1e2125`), `13px 28px` padding, and a monospace directional arrow (`→`) that shifts `3px` right on hover.
- **Hover / Focus:** Lifts `1px` upward (`translateY(-1px)`) over `180ms`; keyboard focus shows a `2px` solid Blueprint Cyan outline with `2px` offset.
- **Secondary / Outline:** Layered `1px` chamfered cyan border (`::before` + `::after` cutout), `10px 20px` padding, uppercase `13px` sans bold (`0.04em` tracking); fills solid Blueprint Cyan with high-contrast text on hover.

### Cards / Containers
- **Corner Style:** Precision architectural corners (`6px` radius) for feature frames; `24px` radius reserved for media showcase frames. Never nest bordered cards inside other bordered cards; use hairline dividers and open spacing for lists, rules, and guardrails.
- **Anatomy:** Compact inline icon paired with a left-aligned title, clear body copy, and a `1px` hairline-separated footer action row—no decorative eyebrow chips or `//` micro-labels above titles.
- **Edges:** A `1px` hairline on all four sides plus four `10px` corner ticks (Blueprint Cyan at 40%, inset `6px`). Never a `2px` colored top rule on a rounded frame.
- **Background:** Glass Surface (`rgba(255, 255, 255, 0.03)`) or subtle dark slate (`rgba(31, 41, 55, 0.3)`) with `10px` backdrop blur.
- **Shadow Strategy:** Flat at rest; transitions to neutral Surface Hover Depth (`0 8px 28px rgba(0, 0, 0, 0.45)`) and a Blueprint Cyan border shift on hover.
- **Internal Padding:** `24px` mobile, `28px` desktop.

### Inputs / Fields
- **Style:** Clean dark slate fill (`rgba(30, 33, 37, 0.8)`), `1px` Hairline Border (`rgba(248, 250, 252, 0.15)`), `4px` (`rounded-sm`) radius, `16px` (`text-base`) input text, and `12px` (`text-xs`) uppercase `IBM Plex Mono` labels positioned cleanly **above** each field (never tiny floating labels).
- **Focus:** Border transitions to solid Blueprint Cyan (`#38bdf8`) with a `2px` Blueprint Cyan focus ring.
- **Error / Disabled:** Invalid fields shift border to `destructive-crimson` (`oklch(0.58 0.22 27)`) with inline `12px` `destructive-text` (`#f87171`) alert text below and clear automatically as soon as valid input is entered; disabled fields reduce opacity to `50%` with `not-allowed` cursor.

### Navigation
- **Style & Typography:** Fixed top bar (`z-50`, `py-5`), transparent at scroll `0` and transitioning to Glass Surface (`blur(10px)`) after `50px` scroll. Links use `18px` (`text-lg`) semibold tracking with `32px` (`space-x-8`) horizontal spacing, paired with an enlarged `44px` emblem and `Audiowide` wordmark.
- **States:** Active route displays Blueprint Cyan text with a `2px` Blueprint Cyan bottom border (left border on mobile); dropdown panels use Glass Dropdown (`rgba(30, 33, 37, 0.96)`, `blur(32px)`) with `6px` (`rounded-md`) radius and Dropdown Depth shadow.
- **Mobile Treatment:** Collapses below `768px` into a hamburger toggle opening a full-width Glass Dropdown drawer with expandable accordion submenus and a chamfered `.nk-btn-outline` CTA.

### Page Composition Primitives
Shared building blocks extracted from the homepage, reused across all subpages:
- **SectionHeader:** Header row with an `h2` display, `max-w-2xl` lede, and right-aligned CTA in a `flex md:items-end justify-between` row.
- **ContrastMatrix:** 12-column hairline comparison table (mono uppercase header row, `divide-y divide-white/10`, mobile label re-injection) with an optional trailing edge column. The NodeKAT column is widest and cyan-titled; opposition columns stay muted.
- **HairlineIndex:** Border-divided 2-column index for workflows, surfaces, and routes. Rows carry a `2xl`–`3xl` title, description, and optional arrow link; no labels, no icons.
- **SpecIndex:** Border-divided index for short explanatory items, with a `44px` icon column, `20px` title, and `16px` description. No cards, no numbering, no hover chrome; 2 columns from `lg`, 3 from `xl`, stacking to one below that.
- **PlateCard:** Framed surface for content that needs edges (custody tiers, pricing tiers, connector marks, single-panel calls to action). Carries the hairline and corner ticks above; `PlateHeader` places a `52px` hairline icon square holding a `36px` mark beside the title. The `featured` variant reserves the raised fill (`5%` white) and the `40%` Blueprint Cyan hairline for the one recommended option in a set. Every pricing tier uses the same `nk-btn-outline` button at equal height; the featured card carries emphasis through fill and hairline, not through its action.
- **PriceToggle:** Two-segment `Annual` / `Monthly` slider centred above the tier grid. A `56px` hairline-framed track holds two equal segments; the active segment is marked by a chamfered slab (`8px` 45° cuts, Blueprint Cyan `45%` edge over a `12%` tint) that slides between halves over `200ms` with an exponential ease-out. Labels are `13px` IBM Plex Mono uppercase at `0.1em` tracking, Blueprint Cyan when active and Muted Slate otherwise. State is carried by `aria-pressed` on the buttons inside a `role="group"` labelled "Billing period", and the control defaults to annual. It slides; it is never a circular knob or a full-pill track.
- **PricingTable:** Grouped 5-column comparison matrix for tiers. Mono uppercase row-group headers, `16px` row labels, `14px` cells, cyan `✓` for included and a slate `—` for absent, with the recommended tier column raised (`rgba(255, 255, 255, 0.03)`) and cyan-titled. The label column sticks on horizontal scroll; below `lg` the table scrolls with snap points and a mono scroll hint.
- **SignatureFrame:** Hairline-framed diagram surface for the solution pages, with the same four corner ticks as `PlateCard`, a `3%` white fill, no radius and no shadow. Carries a mono caption beneath the frame. `compact` drops the caption and tightens padding for the `/solutions` index thumbnails. Everything inside is HTML and CSS; text is never set inside SVG.
- **Solution signature modules:** Four page-specific compositions on `SignatureFrame`. **Ledger** (Developer Onboarding) pairs each first-week question with the source type that answers it; **Ladder** (Support Escalation) runs three tier stops down a hairline spine into one cited resolution; **Clock** (Sales Engineering) puts four deal moments on a rule with the artifact each step needs; **Conflict** (Knowledge Management) shows three records answering one question beside the cited answer, and never claims the engine decides which record is authoritative. Hover brightens a rule or steps a label up one slate; it never reveals new text.
- **Question heading:** A solution band may open with the customer's repeated question as the `h2`, set at `text-3xl` → `text-5xl`. No label above it, no lede under it. The `ContrastMatrix` beneath is the answer.
- **RefusalPlate:** One shared plate carried identically by all four solution pages, closing the capability band before the call to action. `PlateCard` plus the `NkDecline` glyph and a single sentence about declining when the source is absent. Written once, never varied per page.
- **FaqIndex:** Contents for the FAQ. Four columns, one per question group, each headed by a mono uppercase group label, with every question numbered and linked to its anchor. Fills the content width and doubles as the page's navigation. Below `md` it collapses into a native `<details>` summary reading "All N questions"; no script is involved in either state.
- **FaqGrid:** The answers themselves, in one band rather than one band per group. Group titles are `h2`, each answer is a numbered block in a two-column grid from `lg` with a hairline top rule, the question at `text-lg`/`text-xl` and the answer at `text-base`. Numbers run continuously across groups so the contents and the page agree. Every block carries a stable slug id with `scroll-mt`, and a linked block marks itself with a `2px` inset Blueprint Cyan edge and a `4%` white wash. Answers are never collapsed: an answer a reader has to open is not answering anything. Blocks carry no hover state and no outbound link, because nothing about a block is clickable.
- **LegalPage:** Read-mode shell with sticky mono table of contents and a quiet contact footer carrying the entity line, effective date, and a link to the contact form instead of a sales CTA. The analytics preference control appears inline in the cookies section.
- **ConsentBanner:** Non-modal consent surface pinned bottom-right at `26rem`, full width less `16px` margins below `md`. Glass Dropdown fill, `1px` elevated hairline, `32px` blur, Dropdown Depth shadow, `rounded-sm` corners. Body copy at `16px` in Muted Slate, two equal-weight chamfered outline actions in a two-column grid, and a quiet Privacy policy link. One `240ms` rise on first appearance, suppressed under reduced motion; Escape declines, focus is never trapped, and the back-to-top control hides while it is open.

### Icons
- **Source:** An authored set in `site/src/components/icons/assembly.tsx`, imported only through `site/src/components/icons/index.ts`. Never import a glyph from its file directly.
- **Spec:** `24px` grid, `1.5px` stroke, square caps, miter joins, `currentColor`, `aria-hidden`. Six strokes maximum per glyph so it holds at `16px`. Rendered at `44px` in `SpecIndex` and `36px` inside a `PlateHeader` square; never smaller than `16px`.
- **Motif:** Every glyph carries one filled node dot as the assembly anchor, and at least one contour carries a 45° chamfer echoing the CTA silhouette.
- **Color:** Glyphs render in Blueprint Cyan at full strength inside `SpecIndex`, and as monochrome marks inside `PlateHeader`. Connector marks are monochrome brand marks (simple-icons, CC0); never brand colors.
- **Utility glyphs:** Lucide stays for affordances only—arrows, checks, chevrons, close, menu. It is never used for a concept or a connector.
- **Validation:** A new glyph must survive `16px` without interior fill-in and stay distinguishable from the rest of the set at `20px`. Preview all glyphs at `/icons` before they ship.

### Page Heroes
Subpage heroes are flat bands (Infrastructure Slate or Obsidian Void) with a left-aligned `h1` whose second line may render in Blueprint Cyan and a `max-w-2xl` lede. No eyebrow, no breadcrumb trail. No blur orbs, no tiled grid patterns, no pill badges.

The FAQ is the one subpage that centers its hero and lede. It is a reference surface whose job is lookup rather than persuasion, and the centered opening marks that difference before the contents band begins.

A solution hero may carry one signature module directly beneath the lede, at full content width. The text block keeps its `max-w-3xl` measure; the module does not widen it. This is the only hero variant that holds an object, and it belongs to the solutions surface alone.

## Do's and Don'ts

### Do:
- **Do** preserve the Infrastructure Slate (`#1e2125`) and Obsidian Void (`#0a0a0b`) alternating canvas rhythm with `-2deg` skewed section dividers (keeping the Hero-to-Band-2 transition flat below the Hero footer strip).
- **Do** reserve Blueprint Cyan (`#38bdf8`) for primary CTAs, active states, focus rings, the icon set, and verified signal indicators.
- **Do** use 1-color-per-line editorial contrast headings (`#f8fafc` on line 1, `#38bdf8` on line 2) and keep card body/list copy at `16px` (`text-base`) or larger.
- **Do** respect `prefers-reduced-motion: reduce` by freezing the hero shader and graph drift when reduced motion is requested.
- **Do** focus copy on business outcomes ("verified answers", "cites its source", "declines what it cannot verify") rather than internal technical mechanics.

### Don't:
- **Don't** mention connector counts, rollout week estimates, or internal search mechanics (e.g., "hybrid semantic + graph", "dynamic ontology") on the marketing homepage.
- **Don't** display unverifiable outcome-metric percentages (e.g., "50% fewer escalations" or "98.4% confidence") in stat cards, badges, or hero callouts.
- **Don't** combine `border-t-2` top accent borders with rounded media frames (`border-accent-on-rounded`), and never nest bordered cards inside other bordered cards.
- **Don't** use Audiowide for body text, section headings, or buttons—keep it strictly on the `NodeKAT` wordmark.
- **Don't** add heavy drop shadows to resting cards, generic purple/rainbow AI gradients to standard UI surfaces, or a mono label above any heading.
- **Don't** publish connector counts in copy or in a diagram, and don't put brand marks on a solution page.
- **Don't** claim the engine decides which source is authoritative. A cited answer shows the record it used; the reader compares the rest.
