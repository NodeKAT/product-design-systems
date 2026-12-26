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

<!-- impeccable:design-map -->
Name: NodeKAT
Colors: primary: blueprint-cyan #38bdf8; neutral: infrastructure-slate #1e2125; semantic: destructive-crimson oklch(0.58 0.22 27); primary: blueprint-cyan-tint rgba(56, 189, 248, 0.1) (+12 more in the sidecar)
Fonts: Audiowide (wordmark); IBM Plex Sans (display, headline, title, body, label); IBM Plex Mono (mono)
Type sizes: wordmark 2.5rem, display 3.75rem, headline 2.25rem, title 1.25rem, body 1rem, label 0.75rem, mono 0.875rem
Spacing: xs 4px, sm 8px, md 16px, lg 24px, xl 32px, 2xl 48px, 3xl 80px, 4xl 112px
Radius: sm 0.375rem, md 0.5rem, lg 0.625rem, xl 0.75rem, 2xl 1rem, 3xl 1.5rem, full 9999px
North Star: "The Sovereign Assembly Blueprint"
Rules:
- The Signal-Only Cyan Rule. Blueprint Cyan (`#38bdf8`) is reserved for primary actions, active states, focus rings, and key brand anchors—never use it for large background fills or decorative multi-color gradients.
- (+7 more)
Elevation:
- Tactile Action Edge: inset 0 1px 0 rgba(255, 255, 255, 0.35), 0 1px 2px rgba(0, 0, 0, 0.4)
- Surface Hover Depth: 0 8px 28px rgba(0, 0, 0, 0.45)
- Dropdown Depth: 0 20px 40px -10px rgba(0, 0, 0, 0.7)
- Spine reveal: 500ms
- Stop fade: 400ms
- Citation pulse: 900ms
Don't:
- Don't mention connector counts, rollout week estimates, or internal search mechanics (e.g., "hybrid semantic + graph", "dynamic ontology") on the marketing homepage.
- Don't display unverifiable outcome-metric percentages (e.g., "50% fewer escalations" or "98.4% confidence") in stat cards, badges, or hero callouts.
- Don't combine `border-t-2` top accent borders with rounded media frames (`border-accent-on-rounded`), and never nest bordered cards inside other bordered cards.
- Don't use Audiowide for body text, section headings, or buttons—keep it strictly on the `NodeKAT` wordmark.
- Don't add heavy drop shadows to resting cards, generic purple/rainbow AI gradients to standard UI surfaces, or a mono label above any heading.
- Don't publish connector counts in copy or in a diagram, and don't put brand marks on a solution page.
- Don't claim the engine decides which source is authoritative.
Components (20): Buttons, Navigation, Page Composition Primitives, Icons, Page Heroes, Primary CTA Button, Header Outline CTA, Feature Plate (PlateCard), Assembly Icon, Price Toggle, Pricing Table, Floating-Label Input, Top Navigation Bar, Signature Frame, Signature Ledger, Signature Ladder, Signature Clock, Signature Conflict, Question Heading (+1 more in DESIGN.md)
Map: site/src/components/icons/assembly.tsx
Map: site/src/components/icons/index.ts
Full: .impeccable/design-full.md (read a section when you need its detail)
