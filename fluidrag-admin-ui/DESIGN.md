---
name: FluidRAG Admin UI
description: Internal operator console for FluidRAG configuration, connectors, ingestion, ontology, and audit. Legacy Deep Slate & Electric Indigo shadcn-vue theme with glass cards and dense utility styling; documented as implemented, not as a NodeKAT redesign.
colors:
  background-light: "hsl(0 0% 100%) · #ffffff"
  background-dark: "hsl(240 10% 4%) · ≈ #09090b"
  foreground-light: "hsl(240 10% 4%) · ≈ #09090b"
  foreground-dark: "hsl(0 0% 98%) · ≈ #fafafa"
  card-light: "hsl(0 0% 100%) · #ffffff"
  card-dark: "hsl(240 10% 6%) · ≈ #0e0e11"
  card-foreground-light: "hsl(240 10% 4%) · ≈ #09090b"
  card-foreground-dark: "hsl(0 0% 98%) · ≈ #fafafa"
  popover-light: "hsl(0 0% 100%) · #ffffff"
  popover-dark: "hsl(240 10% 6%) · ≈ #0e0e11"
  popover-foreground-light: "hsl(240 10% 4%) · ≈ #09090b"
  popover-foreground-dark: "hsl(0 0% 98%) · ≈ #fafafa"
  primary-light: "hsl(250 95% 65%) · ≈ #6d51fb (source comment says #6366f1)"
  primary-dark: "hsl(250 95% 70%) · ≈ #826afb"
  primary-foreground-light: "hsl(0 0% 100%) · #ffffff"
  primary-foreground-dark: "hsl(240 10% 4%) · ≈ #09090b"
  secondary-light: "hsl(240 5% 96%) · ≈ #f4f4f5"
  secondary-dark: "hsl(240 4% 15%) · ≈ #252528"
  secondary-foreground-light: "hsl(240 10% 4%) · ≈ #09090b"
  secondary-foreground-dark: "hsl(0 0% 98%) · ≈ #fafafa"
  muted-light: "hsl(240 5% 96%) · ≈ #f4f4f5"
  muted-dark: "hsl(240 4% 15%) · ≈ #252528"
  muted-foreground-light: "hsl(240 4% 46%) · ≈ #71717a"
  muted-foreground-dark: "hsl(240 5% 65%) · ≈ #a1a1aa"
  accent-light: "hsl(250 95% 65%) · ≈ #6d51fb"
  accent-dark: "hsl(250 95% 70%) · ≈ #826afb"
  accent-foreground-light: "hsl(0 0% 100%) · #ffffff"
  accent-foreground-dark: "hsl(240 10% 4%) · ≈ #09090b"
  destructive-light: "hsl(0 84% 60%) · ≈ #ef4343"
  destructive-dark: "hsl(0 62% 50%) · ≈ #cf3030"
  destructive-foreground-light: "hsl(0 0% 100%) · #ffffff"
  destructive-foreground-dark: "hsl(0 0% 98%) · ≈ #fafafa"
  success-light: "hsl(142 71% 45%) · ≈ #21c45d"
  success-dark: "hsl(142 70% 50%) · ≈ #26d968"
  success-foreground-light: "hsl(0 0% 100%) · #ffffff"
  success-foreground-dark: "hsl(240 10% 4%) · ≈ #09090b"
  warning-light: "hsl(38 92% 50%) · ≈ #f59f0a"
  warning-dark: "hsl(38 92% 55%) · ≈ #f6a823"
  warning-foreground-light: "hsl(0 0% 100%) · #ffffff"
  warning-foreground-dark: "hsl(240 10% 4%) · ≈ #09090b"
  info-light: "hsl(199 89% 48%) · ≈ #0da2e7"
  info-dark: "hsl(199 89% 55%) · ≈ #26b2f2"
  info-foreground-light: "hsl(0 0% 100%) · #ffffff"
  info-foreground-dark: "hsl(240 10% 4%) · ≈ #09090b"
  border-light: "hsl(240 6% 90%) · ≈ #e4e4e7"
  border-dark: "hsl(240 4% 20%) · ≈ #313135"
  input-light: "hsl(240 6% 90%) · ≈ #e4e4e7"
  input-dark: "hsl(240 4% 20%) · ≈ #313135"
  ring-light: "hsl(250 95% 65%) · ≈ #6d51fb"
  ring-dark: "hsl(250 95% 70%) · ≈ #826afb"
  badge-warning-yellow: "#eab308 (Tailwind yellow-500)"
  toast-warning-bg-light: "#fefce8 (yellow-50)"
  toast-warning-bg-dark: "#713f12 (yellow-900)"
  toast-warning-text-light: "#713f12 (yellow-900)"
  toast-warning-text-dark: "#fefce8 (yellow-50)"
  brand-indigo-400: "#818cf8 (Tailwind indigo-400)"
  brand-indigo-500: "#6366f1 (Tailwind indigo-500)"
  brand-indigo-600: "#4f46e5 (Tailwind indigo-600)"
  status-emerald-500: "#10b981 (Tailwind emerald-500)"
  status-teal-500: "#14b8a6 (Tailwind teal-500)"
  status-blue-500: "#3b82f6 (Tailwind blue-500)"
  status-purple-500: "#a855f7 (Tailwind purple-500)"
  status-amber-500: "#f59e0b (Tailwind amber-500)"
  status-red-500: "#ef4444 (Tailwind red-500)"
  status-rose-500: "#f43f5e (Tailwind rose-500)"
  overlay-scrim: "rgba(0, 0, 0, 0.8) (bg-black/80)"
typography:
  display-page:
    fontFamily: 'ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"'
    fontSize: "1.875rem"
    fontWeight: 700
    lineHeight: "2.25rem"
    letterSpacing: "-0.025em"
  display-auth:
    fontFamily: 'ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"'
    fontSize: "2.25rem"
    fontWeight: 900
    lineHeight: "2.5rem"
    letterSpacing: "-0.05em"
  section-title:
    fontFamily: 'ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"'
    fontSize: "1.25rem"
    fontWeight: 700
    lineHeight: "1.75rem"
    letterSpacing: "-0.025em"
  card-title:
    fontFamily: 'ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"'
    fontSize: "1.5rem"
    fontWeight: 600
    lineHeight: "1"
    letterSpacing: "-0.025em"
  body:
    fontFamily: 'ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"'
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: "1.5rem"
    letterSpacing: "0em"
  body-sm:
    fontFamily: 'ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"'
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: "1.25rem"
    letterSpacing: "0em"
  label:
    fontFamily: 'ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"'
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: "1"
    letterSpacing: "0em"
  badge:
    fontFamily: 'ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"'
    fontSize: "0.75rem"
    fontWeight: 600
    lineHeight: "1rem"
    letterSpacing: "0em"
  kicker:
    fontFamily: 'ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"'
    fontSize: "0.625rem"
    fontWeight: 900
    lineHeight: "1"
    letterSpacing: "0.1em"
  mono-key:
    fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace'
    fontSize: "0.75rem"
    fontWeight: 400
    lineHeight: "1rem"
    letterSpacing: "0em"
  mono-input:
    fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace'
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: "1.25rem"
    letterSpacing: "0em"
rounded:
  none: "0px"
  default: "0.25rem (Tailwind rounded)"
  sm: "calc(var(--radius) - 4px) = 0.5rem (8px)"
  md: "calc(var(--radius) - 2px) = 0.625rem (10px)"
  lg: "var(--radius) = 0.75rem (12px)"
  xl: "0.75rem (12px; Tailwind default, equals lg)"
  2xl: "1rem (16px)"
  3xl: "1.5rem (24px)"
  full: "9999px"
spacing:
  px: "1px"
  "0.5": "0.125rem (2px)"
  "1": "0.25rem (4px)"
  "1.5": "0.375rem (6px)"
  "2": "0.5rem (8px)"
  "2.5": "0.625rem (10px)"
  "3": "0.75rem (12px)"
  "3.5": "0.875rem (14px)"
  "4": "1rem (16px)"
  "5": "1.25rem (20px)"
  "6": "1.5rem (24px)"
  "7": "1.75rem (28px)"
  "8": "2rem (32px)"
  "9": "2.25rem (36px)"
  "10": "2.5rem (40px)"
  "11": "2.75rem (44px)"
  "12": "3rem (48px)"
  "14": "3.5rem (56px)"
  "16": "4rem (64px)"
  "20": "5rem (80px)"
  "24": "6rem (96px)"
  "28": "7rem (112px)"
  "32": "8rem (128px)"
  "40": "10rem (160px)"
  "48": "12rem (192px)"
  "64": "16rem (256px)"
components:
  button-default:
    backgroundColor: "hsl(var(--primary)) = {colors.primary-light} light / {colors.primary-dark} dark"
    textColor: "hsl(var(--primary-foreground)) = {colors.primary-foreground-light} light / {colors.primary-foreground-dark} dark"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0.5rem 1rem (py-2 px-4)"
    height: "2.5rem (h-10)"
  button-destructive:
    backgroundColor: "hsl(var(--destructive)) = {colors.destructive-light} light / {colors.destructive-dark} dark"
    textColor: "hsl(var(--destructive-foreground)) = {colors.destructive-foreground-light} light / {colors.destructive-foreground-dark} dark"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0.5rem 1rem (py-2 px-4)"
    height: "2.5rem (h-10)"
  button-outline:
    backgroundColor: "hsl(var(--background)) = {colors.background-light} light / {colors.background-dark} dark; hover hsl(var(--accent))"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark; hover hsl(var(--accent-foreground))"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0.5rem 1rem (py-2 px-4)"
    height: "2.5rem (h-10)"
  button-secondary:
    backgroundColor: "hsl(var(--secondary)) = {colors.secondary-light} light / {colors.secondary-dark} dark"
    textColor: "hsl(var(--secondary-foreground)) = {colors.secondary-foreground-light} light / {colors.secondary-foreground-dark} dark"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0.5rem 1rem (py-2 px-4)"
    height: "2.5rem (h-10)"
  button-ghost:
    backgroundColor: "transparent; hover hsl(var(--accent))"
    textColor: "currentColor; hover hsl(var(--accent-foreground))"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0.5rem 1rem (py-2 px-4)"
    height: "2.5rem (h-10)"
  button-link:
    backgroundColor: "transparent"
    textColor: "hsl(var(--primary)) = {colors.primary-light} light / {colors.primary-dark} dark"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0.5rem 1rem (py-2 px-4)"
    height: "2.5rem (h-10)"
  button-sm:
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0 0.75rem (px-3)"
    height: "2.25rem (h-9)"
  button-lg:
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0 2rem (px-8)"
    height: "2.75rem (h-11)"
  button-icon:
    size: "2.5rem (h-10 w-10)"
    rounded: "{rounded.md}"
    padding: "0"
    height: "2.5rem (h-10)"
    width: "2.5rem (w-10)"
  button-icon-sm:
    size: "2.25rem (size-9)"
    rounded: "{rounded.md}"
    padding: "0"
    height: "2.25rem (h-9)"
    width: "2.25rem (w-9)"
  button-icon-lg:
    size: "2.75rem (size-11)"
    rounded: "{rounded.md}"
    padding: "0"
    height: "2.75rem (h-11)"
    width: "2.75rem (w-11)"
  badge-default:
    backgroundColor: "hsl(var(--primary)) = {colors.primary-light} light / {colors.primary-dark} dark"
    textColor: "hsl(var(--primary-foreground)) = {colors.primary-foreground-light} light / {colors.primary-foreground-dark} dark"
    typography: "{typography.badge}"
    rounded: "{rounded.full}"
    padding: "0.125rem 0.625rem (py-0.5 px-2.5)"
  badge-secondary:
    backgroundColor: "hsl(var(--secondary)) = {colors.secondary-light} light / {colors.secondary-dark} dark"
    textColor: "hsl(var(--secondary-foreground)) = {colors.secondary-foreground-light} light / {colors.secondary-foreground-dark} dark"
    typography: "{typography.badge}"
    rounded: "{rounded.full}"
    padding: "0.125rem 0.625rem (py-0.5 px-2.5)"
  badge-destructive:
    backgroundColor: "hsl(var(--destructive)) = {colors.destructive-light} light / {colors.destructive-dark} dark"
    textColor: "hsl(var(--destructive-foreground)) = {colors.destructive-foreground-light} light / {colors.destructive-foreground-dark} dark"
    typography: "{typography.badge}"
    rounded: "{rounded.full}"
    padding: "0.125rem 0.625rem (py-0.5 px-2.5)"
  badge-outline:
    backgroundColor: "transparent"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    typography: "{typography.badge}"
    rounded: "{rounded.full}"
    padding: "0.125rem 0.625rem (py-0.5 px-2.5)"
  badge-warning:
    backgroundColor: "{colors.badge-warning-yellow}; hover #ca8a04 (yellow-600)"
    textColor: "#ffffff"
    typography: "{typography.badge}"
    rounded: "{rounded.full}"
    padding: "0.125rem 0.625rem (py-0.5 px-2.5)"
  card-default:
    backgroundColor: "hsl(var(--card)) = {colors.card-light} light / {colors.card-dark} dark"
    textColor: "hsl(var(--card-foreground)) = {colors.card-foreground-light} light / {colors.card-foreground-dark} dark"
    rounded: "{rounded.lg}"
    padding: "1.5rem (p-6 on header, content, footer)"
  card-glass:
    backgroundColor: "hsl(var(--card) / 0.5) over backdrop-blur-sm; variants /0.3, /0.4, /0.6"
    textColor: "hsl(var(--card-foreground)) = {colors.card-foreground-light} light / {colors.card-foreground-dark} dark"
    rounded: "{rounded.lg}"
    padding: "1.5rem (p-6 on header, content, footer)"
  metric-card:
    backgroundColor: "hsl(var(--card) / 0.5) + backdrop-blur-sm"
    textColor: "hsl(var(--card-foreground)) = {colors.card-foreground-light} light / {colors.card-foreground-dark} dark"
    typography: "{typography.body-sm}"
    rounded: "{rounded.lg}"
    padding: "1.5rem (p-6)"
  config-field-card:
    backgroundColor: "hsl(var(--card) / 0.3); hover /0.5; backdrop-blur-sm"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    rounded: "{rounded.lg}"
    padding: "1rem (p-4) mobile / 1.5rem (md:p-6)"
  connector-card:
    backgroundColor: "hsl(var(--card) / 0.4); hover shadow-lg; backdrop-blur-sm"
    textColor: "hsl(var(--card-foreground)) = {colors.card-foreground-light} light / {colors.card-foreground-dark} dark"
    rounded: "{rounded.lg}"
    padding: "1.5rem (CardHeader/CardContent p-6)"
  input-default:
    backgroundColor: "hsl(var(--background)) = {colors.background-light} light / {colors.background-dark} dark"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: "0.5rem 0.75rem (px-3 py-2)"
    height: "2.5rem (h-10)"
  input-compact:
    backgroundColor: "hsl(var(--background) / 0.5)"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: "0.5rem 0.75rem (px-3 py-2 inherited)"
    height: "2rem (h-8)"
  select-trigger:
    backgroundColor: "hsl(var(--background)) = {colors.background-light} light / {colors.background-dark} dark"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: "0.5rem 0.75rem (px-3 py-2)"
    height: "2.5rem (h-10)"
  table-head:
    backgroundColor: "transparent"
    textColor: "hsl(var(--muted-foreground)) = {colors.muted-foreground-light} light / {colors.muted-foreground-dark} dark"
    typography: "0.875rem / 500 / 1.25rem"
    padding: "0.5rem 1rem (py-2 px-4)"
    height: "3rem (h-12)"
  table-row:
    backgroundColor: "transparent; hover hsl(var(--muted) / 0.5); selected hsl(var(--muted))"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    typography: "{typography.body-sm}"
    padding: "1rem per cell (p-4)"
  tabs-list:
    backgroundColor: "hsl(var(--muted)) = {colors.muted-light} light / {colors.muted-dark} dark"
    textColor: "hsl(var(--muted-foreground)) = {colors.muted-foreground-light} light / {colors.muted-foreground-dark} dark"
    rounded: "{rounded.md}"
    padding: "0.25rem (p-1)"
    height: "2.5rem (h-10)"
  tabs-trigger-active:
    backgroundColor: "hsl(var(--background)) = {colors.background-light} light / {colors.background-dark} dark"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    typography: "{typography.label}"
    rounded: "{rounded.sm}"
    padding: "0.375rem 0.75rem (px-3 py-1.5)"
  dialog-content:
    backgroundColor: "hsl(var(--background)) = {colors.background-light} light / {colors.background-dark} dark"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    rounded: "{rounded.lg} (sm:rounded-lg; square below sm)"
    padding: "1.5rem (p-6)"
    width: "32rem (max-w-lg); ConfirmDialog 425px; ConnectorConfigModal 550px"
  agent-drawer:
    backgroundColor: "hsl(var(--background)) = {colors.background-light} light / {colors.background-dark} dark"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    rounded: "0 mobile / 1rem left corners (sm:rounded-l-2xl) at sm+"
    padding: "1.5rem horizontal sections (px-6)"
    width: "100% mobile; 30rem (480px) at sm+ (sm:max-w-[480px])"
    height: "100dvh"
  status-badge-warning:
    backgroundColor: "{colors.badge-warning-yellow}"
    textColor: "#ffffff"
    typography: "0.75rem / 500 (font-medium override) / 1rem"
    rounded: "{rounded.full}"
    padding: "0.125rem 0.5rem (py-0.5 px-2)"
  status-badge-error:
    backgroundColor: "hsl(var(--destructive)) = {colors.destructive-light} light / {colors.destructive-dark} dark"
    textColor: "hsl(var(--destructive-foreground)) = {colors.destructive-foreground-light} light / {colors.destructive-foreground-dark} dark"
    typography: "0.75rem / 500 / 1rem"
    rounded: "{rounded.full}"
    padding: "0.125rem 0.5rem (py-0.5 px-2)"
  status-badge-pending:
    backgroundColor: "hsl(var(--secondary)) = {colors.secondary-light} light / {colors.secondary-dark} dark"
    textColor: "hsl(var(--secondary-foreground)) = {colors.secondary-foreground-light} light / {colors.secondary-foreground-dark} dark"
    typography: "0.75rem / 500 / 1rem"
    rounded: "{rounded.full}"
    padding: "0.125rem 0.5rem (py-0.5 px-2)"
  status-badge-healthy:
    backgroundColor: "transparent (variant success is undefined in badgeVariants; base Badge classes only)"
    textColor: "inherited hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    typography: "0.75rem / 500 / 1rem"
    rounded: "{rounded.full}"
    padding: "0.125rem 0.5rem (py-0.5 px-2)"
  status-badge-info:
    backgroundColor: "transparent (variant info is undefined in badgeVariants; base Badge classes only)"
    textColor: "inherited hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    typography: "0.75rem / 500 / 1rem"
    rounded: "{rounded.full}"
    padding: "0.125rem 0.5rem (py-0.5 px-2)"
  empty-state:
    backgroundColor: "hsl(var(--muted) / 0.05) (bg-muted/5)"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    rounded: "{rounded.xl} = 0.75rem (rounded-xl)"
    padding: "3rem (p-12)"
  toast-default:
    backgroundColor: "hsl(var(--background)) = {colors.background-light} light / {colors.background-dark} dark"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: "1.5rem 2rem 1.5rem 1.5rem (p-6 pr-8)"
    width: "100%; viewport max 26.25rem (420px) at md+"
  toast-destructive:
    backgroundColor: "hsl(var(--destructive)) = {colors.destructive-light} light / {colors.destructive-dark} dark"
    textColor: "hsl(var(--destructive-foreground)) = {colors.destructive-foreground-light} light / {colors.destructive-foreground-dark} dark"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: "1.5rem 2rem 1.5rem 1.5rem (p-6 pr-8)"
    width: "100%; viewport max 26.25rem (420px) at md+"
  toast-warning:
    backgroundColor: "{colors.toast-warning-bg-light} light / {colors.toast-warning-bg-dark} dark"
    textColor: "{colors.toast-warning-text-light} light / {colors.toast-warning-text-dark} dark"
    typography: "{typography.body-sm}"
    rounded: "{rounded.md}"
    padding: "1.5rem 2rem 1.5rem 1.5rem (p-6 pr-8)"
    width: "100%; viewport max 26.25rem (420px) at md+"
  sidebar-panel:
    backgroundColor: "hsl(var(--card)) = {colors.card-light} light / {colors.card-dark} dark; footer hsl(var(--card) / 0.5)"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    rounded: "0"
    padding: "1rem (p-4 nav and footer); 1.5rem horizontal brand (px-6)"
    width: "16rem (w-64)"
  header-bar:
    backgroundColor: "hsl(var(--card) / 0.5) + backdrop-blur-md"
    textColor: "hsl(var(--foreground)) = {colors.foreground-light} light / {colors.foreground-dark} dark"
    rounded: "0"
    padding: "0 1.5rem (px-6)"
    height: "4rem (h-16)"
---

# Design System: FluidRAG Admin UI

## Overview

**Creative North Star: "The Frosted Slate Control Room"**

The FluidRAG admin config UI is an internal operator console for running a knowledge-graph system: connectors, extraction and ingestion, ontology generation, canonicalization, prompts, API keys, usage, health, and audit. It uses the incumbent "Deep Slate & Electric Indigo" theme: a high-contrast slate canvas (dark by default), a single electric-indigo interactive accent (`250 95% 65%` light, `250 95% 70%` dark), and dense operator controls built from shadcn-vue primitives over reka-ui. Glass cards (`bg-card/40` to `bg-card/60` with `backdrop-blur-sm`) float over the page canvas, while indigo-to-indigo gradient rules and heading text supply the only brand flourish.

The interface is a working instrument, not a marketing surface. It shows keys, timestamps, job IDs, hashes, status lights, API-key values, and raw error strings in monospace, and it leans on borders, muted tints, and icon-plus-label status badges instead of large illustrations. Layout is a fixed 16rem sidebar, a sticky 4rem blurred header, and a full-width scrolling page shell with 1.5rem padding and a `space-y-6`/`space-y-8` page rhythm. The result is compact and utilitarian: number-heavy metric cards on the dashboard, filterable config cards in Settings, and two-column connector grids.

This document records the UI exactly as shipped in `FluidRAG/services/admin-ui` at commit `ef38a687`. It deliberately keeps the legacy choices that diverge from the marketing-site NodeKAT system: electric indigo rather than the site's blueprint cyan, indigo gradients, glassmorphism, hardcoded emerald/blue/purple/amber status hues, and Tailwind's default system font stack rather than IBM Plex. `shared/brand.md` leaves accent and fonts to each surface's own DESIGN.md, so these are surface-specific incumbent choices, not a shared-brand mandate. Nothing here is a proposed redesign.

**Key Characteristics:**
- **Dark-First Slate Canvas:** `:root` tokens are light, `.dark` overrides are dark, and `useThemeStore` initializes to `dark`; the default first paint after mount is deep slate (`hsl(240 10% 4%)`).
- **Electric Indigo as the Only Interactive Accent:** `--primary`, `--accent`, and `--ring` share the same indigo value per theme; hover, focus, active navigation, and primary buttons all use it.
- **Frosted Glass Cards:** Most content cards override the opaque shadcn Card with translucent `bg-card/30`–`/60`, `border-border/50`, and `backdrop-blur-sm`; the login card uses `bg-card/60 backdrop-blur-2xl`.
- **Dense Operator Microcopy:** 9px–11px uppercase micro-labels, 12px descriptions, monospace keys and identifiers, and icon-stacked statuses.
- **Hardcoded Status Palette Drift:** Semantic tokens exist (`success`, `warning`, `info`, `destructive`), but many domain badges and status bars use raw Tailwind emerald, blue, purple, amber, red, rose, teal, and yellow utilities alongside them.
- **Legacy Indigo Gradients:** Sidebar wordmark gradient (`from-primary to-indigo-400`), login/auth icon gradient (`from-primary to-indigo-600`), card top and bottom reveal bars, and login decorative blurred blobs.

## Colors

All application surfaces resolve through 25 HSL custom properties declared in `src/style.css` under `:root` and `.dark`. Tailwind maps each one as `hsl(var(--token))` in `tailwind.config.js`. Approximate hex values below are computed from the HSL triplets; the HSL triplet is the source of truth. The `src/style.css` comments contain two inaccurate hex claims: light `--primary: 250 95% 65%` is annotated `#6366f1` but resolves to approximately `#6d51fb`, and dark `--background: 240 10% 4%` is annotated `#020617` but resolves to approximately `#09090b`.

### Theme Tokens

| Token | Light HSL | Light approx hex | Dark HSL | Dark approx hex |
| --- | --- | --- | --- | --- |
| `--background` | `0 0% 100%` | `#ffffff` | `240 10% 4%` | `#09090b` |
| `--foreground` | `240 10% 4%` | `#09090b` | `0 0% 98%` | `#fafafa` |
| `--card` | `0 0% 100%` | `#ffffff` | `240 10% 6%` | `#0e0e11` |
| `--card-foreground` | `240 10% 4%` | `#09090b` | `0 0% 98%` | `#fafafa` |
| `--popover` | `0 0% 100%` | `#ffffff` | `240 10% 6%` | `#0e0e11` |
| `--popover-foreground` | `240 10% 4%` | `#09090b` | `0 0% 98%` | `#fafafa` |
| `--primary` | `250 95% 65%` | `#6d51fb` | `250 95% 70%` | `#826afb` |
| `--primary-foreground` | `0 0% 100%` | `#ffffff` | `240 10% 4%` | `#09090b` |
| `--secondary` | `240 5% 96%` | `#f4f4f5` | `240 4% 15%` | `#252528` |
| `--secondary-foreground` | `240 10% 4%` | `#09090b` | `0 0% 98%` | `#fafafa` |
| `--muted` | `240 5% 96%` | `#f4f4f5` | `240 4% 15%` | `#252528` |
| `--muted-foreground` | `240 4% 46%` | `#71717a` | `240 5% 65%` | `#a1a1aa` |
| `--accent` | `250 95% 65%` | `#6d51fb` | `250 95% 70%` | `#826afb` |
| `--accent-foreground` | `0 0% 100%` | `#ffffff` | `240 10% 4%` | `#09090b` |
| `--destructive` | `0 84% 60%` | `#ef4343` | `0 62% 50%` | `#cf3030` |
| `--destructive-foreground` | `0 0% 100%` | `#ffffff` | `0 0% 98%` | `#fafafa` |
| `--success` | `142 71% 45%` | `#21c45d` | `142 70% 50%` | `#26d968` |
| `--success-foreground` | `0 0% 100%` | `#ffffff` | `240 10% 4%` | `#09090b` |
| `--warning` | `38 92% 50%` | `#f59f0a` | `38 92% 55%` | `#f6a823` |
| `--warning-foreground` | `0 0% 100%` | `#ffffff` | `240 10% 4%` | `#09090b` |
| `--info` | `199 89% 48%` | `#0da2e7` | `199 89% 55%` | `#26b2f2` |
| `--info-foreground` | `0 0% 100%` | `#ffffff` | `240 10% 4%` | `#09090b` |
| `--border` | `240 6% 90%` | `#e4e4e7` | `240 4% 20%` | `#313135` |
| `--input` | `240 6% 90%` | `#e4e4e7` | `240 4% 20%` | `#313135` |
| `--ring` | `250 95% 65%` | `#6d51fb` | `250 95% 70%` | `#826afb` |

`--radius` is `0.75rem` in `:root` and is not overridden in `.dark`; it applies to both themes.

### Primary
- **Electric Indigo** (`primary-light` / `primary-dark`): The sole interactive accent. It fills primary buttons, active nav-button text and icons (`bg-primary/10 text-primary`), the active bottom border on custom modal tabs, icon wells (`bg-primary/5 text-primary`), focus rings (`ring-ring`), links, and version-tag accents. In dark mode its foreground flips to near-black (`hsl(240 10% 4%)`), so primary buttons are dark text on bright indigo.
- **Electric Indigo Light** (`primary-light`): Light-mode value `hsl(250 95% 65%)`. The `src/style.css` comment labels it `#6366f1`, which is Tailwind indigo-500; the actual HSL resolves to `#6d51fb`.
- **Electric Indigo Dark** (`primary-dark`): Dark-mode value `hsl(250 95% 70%)`, approximately `#826afb`.

### Neutral
- **Canvas** (`background-light` / `background-dark`): Pure white in light mode; deep slate `hsl(240 10% 4%)` in dark mode.
- **Card Surface** (`card-light` / `card-dark`): White in light mode; one step lighter than canvas in dark mode (`hsl(240 10% 6%)`). Domain cards apply translucent opacity modifiers over this token.
- **Popover Surface** (`popover-light` / `popover-dark`): Same values as card; used by select menus, dropdowns, and tooltips.
- **Secondary / Muted Surfaces** (`secondary-*`, `muted-*`): Light gray `hsl(240 5% 96%)` in light mode, dark slate `hsl(240 4% 15%)` in dark mode. Used for tabs tracks, secondary badges, skeleton fills, progress tracks, and muted icon wells.
- **Muted Text** (`muted-foreground-*`): `hsl(240 4% 46%)` light, `hsl(240 5% 65%)` dark. Used for card descriptions, page subtitles, table headers, labels beside inputs, and inactive icons.
- **Border and Input** (`border-*`, `input-*`): `hsl(240 6% 90%)` light, `hsl(240 4% 20%)` dark. A base rule applies `@apply border-border` to `*`; hairlines are frequently softened with `/30`, `/40`, `/50`, or `/60` opacity modifiers.

### Semantic
- **Success** (`success-*`): Green `hsl(142 71% 45%)` light / `hsl(142 70% 50%)` dark. Used by `text-success`, `bg-success/10`, `border-success/20` in health summaries, metric trend-up arrows, and audit action chips.
- **Warning** (`warning-*`): Amber `hsl(38 92% 50%)` light / `hsl(38 92% 55%)` dark. Used in warning surfaces such as blocked-user cards and health contract warnings. The `Badge` warning variant and `StatusBadge` warning path bypass this token and use Tailwind `yellow-500` (`#eab308`); the `Toast` warning variant uses `yellow-50`/`yellow-900` with a `yellow-500` border.
- **Info** (`info-*`): Sky blue `hsl(199 89% 48%)` light / `hsl(199 89% 55%)` dark. Mapped by `StatusBadge` for `info`, but no badge variant exists for it (see Gotchas).
- **Destructive** (`destructive-*`): Red `hsl(0 84% 60%)` light / darker `hsl(0 62% 50%)` dark. Used for destructive buttons, destructive badges, error alerts (`bg-destructive/10`, `border-destructive/20`), hover states on reset icons, and destructive toast.

### Hardcoded Utility Colors
These Tailwind palette values are used directly in templates rather than through theme tokens:
- **Gradient stops:** `indigo-400` (`#818cf8`) on the sidebar wordmark, `indigo-500` (`#6366f1`) on login/auth rules and progress rules, `indigo-600` (`#4f46e5`) on login/auth icon tiles. Also `indigo-500` for resource icons and `indigo-500/5` wash cards.
- **Connector and pipeline status:** `emerald-500`, `teal-500`, `blue-500`, `purple-500`, `amber-500`, `red-500`, `rose-500` in `ConnectorCard` status bar, icon wells, capability badges, connection results, push dot, and `HealthPage`/`PipelinePage` chips.
- **Warning badge and toast:** `yellow-500` (`Badge` warning), `yellow-50`/`yellow-900` (toast warning).
- **Modal scrim:** `bg-black/80 backdrop-blur-sm` on dialog overlay.

### Named Rules
**The Single-Indigo Accent Rule.** `--primary`, `--accent`, and `--ring` hold the same indigo value in each theme. Do not introduce a second interactive accent token; focus rings, primary actions, active nav, and active modal tabs all use this one indigo.

**The Status-Hue Is Not The Accent Rule.** Indigo is reserved for interactive and navigation emphasis. Emeralds, blues, purples, ambers, and reds appear only as status, severity, capability, or telemetry signals (and hardcoded legacy treatments), never as primary action fills.

**The Token-Before-Hex Rule.** HSL custom properties in `src/style.css` are the source of truth. Comments and hardcoded `#6366f1`/`#020617` annotations drift from the computed values; use `hsl(var(--token))` rather than copying an annotated hex.

## Typography

**Body / UI Font:** Tailwind default sans stack, `ui-sans-serif, system-ui, sans-serif, "Apple Color Emoji", "Segoe UI Emoji", "Segoe UI Symbol", "Noto Color Emoji"`.
**Monospace Font:** Tailwind default mono stack, `ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace`.
**Display / Heading Font:** Same system sans stack in bold or black weights; there is no separate display face.
**Custom Font Imports:** None. `index.html` has no font `<link>`, `src/` has no `@font-face` or `@import` for fonts, `package.json` carries no font package, and the built CSS confirms only the two Tailwind default stacks. No NodeKAT wordmark or Audiowide is shipped in the admin UI.

The typography is utilitarian and dense. Page titles use `text-3xl font-bold tracking-tight` on most pages (`text-2xl` on Pipeline, `text-4xl font-black tracking-tighter` on the login screen). Section headings and card titles mix `text-xl font-bold`, `text-lg font-bold`, `text-base`, and `CardTitle`'s default `text-2xl font-semibold leading-none tracking-tight`. Operator microcopy drops to 9px–11px arbitrary sizes with uppercase and wide tracking. Monospace marks every technical identifier: config keys (`llm.decision_model`), secret names, API keys, cron expressions, connector routing keywords, job IDs, session IDs, hashes, tool names, base URLs, audit key names, and raw error strings.

### Hierarchy
- **Page Title** (`text-3xl font-bold tracking-tight`, 1.875rem/700/2.25rem, `-0.025em`): Standard page `<h1>`: System Overview, Configuration, Connectors, Audit Trail, Token Usage, Prompt Engineering, etc. Exceptions: Pipeline uses `text-2xl`; Login uses `text-4xl font-black tracking-tighter`.
- **Auth Display** (`text-4xl font-black tracking-tighter`, 2.25rem/900/2.5rem, `-0.05em`): Login page `Admin Dashboard` heading and auth loading heading at `text-2xl font-black`.
- **Section Title** (`text-xl font-bold tracking-tight`, 1.25rem/700/1.75rem): In-page sections such as Telemetry, Version Library, Ingestion Sessions, Ontology Viewer.
- **Card Title** (shadcn default `text-2xl font-semibold leading-none tracking-tight`, 1.5rem/600/1, `-0.025em`): Overridden almost everywhere to `text-base`, `text-lg`, or `text-sm font-medium`. `CardDescription` is `text-sm text-muted-foreground`.
- **Body** (1rem/400/1.5rem): Base page text; dense console pages mostly use `text-sm` (0.875rem) and `text-xs` (0.75rem) for descriptions.
- **Micro Kicker** (`text-[10px] font-black uppercase tracking-widest`, 0.625rem/900, ~0.1em): Status/action labels, audit action chips, login field labels, metrics headings; `text-[9px]` appears on tiny badges and footer legal text, `text-[8px]` in one spot.
- **Mono Key** (`text-xs font-mono`, 0.75rem/400/1rem): Config keys in `ConfigFieldLabel`, secret names, audit keys, attribute names, tool names, job IDs, hashes in tables.
- **Mono Input/Data** (`text-sm font-mono`, 0.875rem/400/1.25rem): Secret inputs, cron fields, source-config fields, API key reveal blocks, prompt keys, code blocks.

### Named Rules
**The Mono-for-Identifiers Rule.** Use `font-mono` for machine-readable data: config keys, secret names, API keys, cron expressions, IDs, hashes, URLs, tool names, routing keywords, raw errors, and audit keys. Human labels and prose use the system sans stack.

**The System-Stack Rule.** Do not add a custom webfont to this UI. The incumbent uses Tailwind's default sans and mono stacks; there is no font asset in the source or build.

**The Display-Weight Rule.** Page headings are bold (`font-bold`, 700) and tight-tracked (`tracking-tight`); auth headings are black (`font-black`, 900) and tighter (`tracking-tighter`). Do not introduce thin or light heading weights.

## Layout

The app shell is `AdminLayout.vue`: a full-viewport flex row (`h-screen bg-background flex overflow-hidden`) with a 16rem sidebar and a flexing main column.

- **Sidebar:** `aside` is `fixed inset-y-0 left-0 z-50 w-64 bg-card border-r transition-all duration-300 ease-in-out flex flex-col` on mobile, and `lg:relative lg:translate-x-0` from the `lg` (1024px) breakpoint. It is always visible on desktop. The toggle button is `lg:hidden`, so the `sidebarOpen` state only opens/closes a mobile off-canvas drawer via `translate-x-0` / `-translate-x-full`; it is not persisted.
- **Sidebar Brand:** 4rem (`h-16`) row with `px-6` and `border-b`; heading `Admin Dashboard` is `text-xl font-bold` with `bg-gradient-to-r from-primary to-indigo-400 bg-clip-text text-transparent`.
- **Sidebar Navigation:** `nav.flex-1.overflow-y-auto.p-4.space-y-1` of full-width ghost `Button`s (`w-full justify-start`). Active item (`route.path === item.path`) gets `bg-primary/10 text-primary hover:bg-primary/20 font-semibold`; inactive items use `hover:bg-accent/50`. Icons are 1rem Lucide icons (`mr-3 h-4 w-4`), muted when inactive.
- **Sidebar Footer:** User block in `p-4 border-t bg-card/50 backdrop-blur-sm`: 2.25rem circular avatar (`w-9 h-9 rounded-full bg-primary/10 border border-primary/20`), name and 11px email, then full-width outline Logout button with destructive text and border.
- **Header:** `header.h-16.border-b.bg-card/50.backdrop-blur-md.sticky.top-0.z-40.flex.items-center.justify-between.px-6`. Left side shows mobile menu button (`lg:hidden`), page name (`text-sm font-medium text-muted-foreground`), and optional version pill (`text-[10px] font-mono rounded bg-muted border-border/50`). Right side shows `ThemeToggle` (desktop), height-8 hairline dividers, `System Active` with a pulsing `bg-success` 0.5rem dot, and `Session Active` with a 0.5rem `bg-primary` dot.
- **Main:** `main.flex-1.p-6.overflow-auto.animate-fade-in`, containing the router view. There is no max-width container; pages fill the available width.
- **Page Shell:** Pages consistently open with `<div class="space-y-6 animate-fade-in">` or `space-y-8`, then a header row with `<h1 class="text-3xl font-bold tracking-tight">` and `<p class="text-muted-foreground ...">`, actions on the right. Common grids: `grid gap-4 md:grid-cols-2 lg:grid-cols-4` for metrics, `grid gap-6 md:grid-cols-2` for dashboard panels, `grid grid-cols-1 lg:grid-cols-2 gap-6` for connectors, `grid grid-cols-2 md:grid-cols-4 gap-3` for connector quick stats.
- **Auth Shell:** `LoginPage` and `AuthSuccessPage` are standalone `min-h-screen bg-background flex flex-col items-center justify-center p-4`; Login caps content at `max-w-[400px]` with decorative blurred primary and `indigo-500` blobs (`blur-[120px]`) and a glass card (`bg-card/60 backdrop-blur-2xl`).
- **Responsive Pattern:** Mobile-first Tailwind. Sidebar off-canvas below `lg`; many page headers switch from stacked to `md:flex-row md:items-center justify-between`; forms and card internals collapse from row to column below `md`.

### Breakpoints
Tailwind defaults: `sm` 640px, `md` 768px, `lg` 1024px, `xl` 1280px, `2xl` 1536px. `tailwind.config.js` configures `container` with `center: true`, `padding: "2rem"`, and a `2xl: 1400px` screen override, but the admin pages do not rely on `.container`; they use fluid grids with `p-6`.

### Page Inventory
| Route | Nav label | Page heading | Component | Notes |
| --- | --- | --- | --- | --- |
| `/login` | none (public) | `Admin Dashboard` / `Security Control Center` | `LoginPage.vue` | OAuth/OIDC buttons, email/password, register toggle, ThemeToggle top-right |
| `/auth/success` | none (public) | `Authenticating...` | `AuthSuccessPage.vue` | One-time code exchange, gradient bot tile, spinner pill |
| `/` | Dashboard | `System Overview` | `DashboardPage.vue` | 4 MetricCards, Quick Actions, Resources with StatusBadges |
| `/connectors` | Connectors | `Connectors` | `ConnectorsPage.vue` | Quick stats, remote registrations, ConnectorCard grid, modals/drawers |
| `/pipeline` | Pipeline | `Pipeline` | `PipelinePage.vue` | Overview/Extraction tabs, queue table, metric cards, failed jobs |
| `/ontology` | Ontology | `Ontology Engine` | `OntologyPage.vue` | Tabs: Generate, Merge, Proposal, Library, Versions, Viewer |
| `/canonicalization` | Canonicalization | `Canonicalization` | `CanonicalizationPage.vue` | Tabs: Controls, Statistics, Pending, Rejected, Settings, Telemetry |
| `/ingestion` | Ingestion | `Document Ingestion` | `IngestionPage.vue` | Start card, active session, danger zone, session table, failed chunks |
| `/api-keys` | API Keys | `API Management` | `ApiKeysPage.vue` | Key table, create dialog, reveal-once block, blocked users panel |
| `/users` | Users | `Users` | `UsersPage.vue` | Local-user table, create-user dialog, password generator |
| `/usage` | Usage | `Token Usage` | `UsagePage.vue` | Metric cards, Top Users, API Keys, Recent Requests (UTC) |
| `/prompts` | Prompts | `Prompt Engineering` | `PromptsPage.vue` | Variables/Prompts tabs, category filter, editor, pin/reset confirms |
| `/intents` | Intents | `Intent Registry` | `IntentsPage.vue` | Intent cards, edit/delete dialog, classification prompt textareas |
| `/config` | Config | `System Configuration` | `ConfigPage.vue` | Configuration/Secrets tabs, category tabs, ConfigFieldCards, LLM layers |
| `/health` | Health | `System Health` | `HealthPage.vue` | Global status bar, embedding contract, connector health, service cards |
| `/audit` | Audit Log | `Audit Trail` | `AuditPage.vue` | Key filter, timeline entries with mono keys and old/new value blocks |
| `/agents`, `/extraction` | none | redirects | router | Both redirect to `/connectors` |

## Elevation & Depth

Depth is mostly created with hairline borders and translucent surfaces rather than large shadows. The theme has no dedicated shadow tokens; it uses Tailwind's default shadow scale plus a few arbitrary values.

- **Default Card:** `rounded-lg border bg-card text-card-foreground shadow-sm`; `shadow-sm` is `0 1px 2px 0 rgb(0 0 0 / 0.05)`.
- **Glass Content Cards:** `border-border/50` plus `bg-card/30` (ConfigFieldCard), `/40` (ConnectorCard, many pages), `/50` (MetricCard, dashboard/canonicalization/health/prompts cards), or `/60` (login card), with `backdrop-blur-sm` (4px) except login's `backdrop-blur-2xl` (40px). The header uses `bg-card/50 backdrop-blur-md` (12px); sidebar footer and dialog overlay use `backdrop-blur-sm`.
- **Hover Lift:** MetricCard and ConnectorCard add `hover:shadow-md`/`hover:shadow-lg` with `transition-all duration-300`; ConnectorCard adds `hover:shadow-black/5`; ConfigFieldCard shifts `hover:border-primary/20 hover:bg-card/50`; Health service cards use `hover:border-primary/20 hover:bg-card/60 hover:shadow-lg`.
- **Floating Surfaces:** Dialog and Toast use `shadow-lg` (`0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)`); dropdown, select, tooltip, and connector hover panels use `shadow-md`; API keys/usage/intents panels use `shadow-xl`; inner wells occasionally use `shadow-inner`.
- **Auth Card:** `shadow-[0_32px_64px_-16px_rgba(0,0,0,0.2)] dark:shadow-[0_32px_64px_-16px_rgba(0,0,0,0.8)]`; auth icon tiles use `shadow-2xl shadow-primary/20` or `shadow-primary/30`.
- **Dialog Overlay:** `fixed inset-0 z-50 bg-black/80 backdrop-blur-sm`; content is centered with `translate-x-[-50%] translate-y-[-50%]`, `border bg-background p-6 shadow-lg`, `sm:rounded-lg`.
- **Glass Blur Classes:** `backdrop-blur-sm` (4px) on cards, footer, overlay; `backdrop-blur-md` (12px) on sticky header; `backdrop-blur-2xl` (40px) on the login card; `backdrop-blur` (8px) on sticky source-config table headers.
- **Z-Index Layers:** sidebar `z-50`, sticky header `z-40`, dialogs/select/dropdowns/tooltips `z-50`, hover tooltips inside cards `z-50`, toast viewport `z-[100]`.

### Named Rules
**The Translucent Card Rule.** Content cards are glass panels over the canvas: combine `border-border/50` with translucent `bg-card/30`–`/60` and `backdrop-blur-sm`. Do not flatten domain cards to opaque `bg-card` without the blur unless deliberately rendering a bare shadcn primitive specimen.

**The Shadow-on-Hover Rule.** Resting cards stay at `shadow-sm` or shadowless with hairlines; shadows increase on hover (`hover:shadow-md`/`hover:shadow-lg`) or on floating layers (dialogs, toasts, menus). There is no resting heavy drop shadow on content cards.

**The Gradient-Reveal Rule.** Thin gradient bars (`h-0.5` on ConnectorCard status, `h-1` on MetricCard and service cards) are status or hover-reveal accents. They scale or fade from primary/status color to transparent; they are not full-width decorative banners.

## Shapes

Radii come from `--radius: 0.75rem` through Tailwind's `borderRadius` extension: `lg` is `var(--radius)` (0.75rem / 12px), `md` is `calc(var(--radius) - 2px)` (0.625rem / 10px), and `sm` is `calc(var(--radius) - 4px)` (0.5rem / 8px). Because `xl` is left at Tailwind's default 0.75rem, `rounded-lg` and `rounded-xl` resolve to the same 12px. Other defaults remain: `rounded` 0.25rem, `2xl` 1rem, `3xl` 1.5rem, `full` 9999px.

- **Cards and Panels:** `rounded-lg` (12px) on shadcn Card and domain cards; small stat tiles and pricing/health blocks use `rounded-xl` (12px, same visual value as `rounded-lg`); connector icon wells use `rounded-xl`.
- **Buttons and Inputs:** `rounded-md` (10px) for buttons, inputs, select triggers, dropdown/select/tooltip panels, and tabs lists. Some login inputs/buttons override to `rounded-xl`; login OAuth buttons use `rounded-2xl` (16px).
- **Badges and Pills:** `rounded-full` on Badge, StatusBadge, Switch track, ThemeToggle, avatar, status dots, progress bars, and version pills. Checkbox is a 1rem `rounded-sm` (8px) square with no fill; its indicator is an inline check SVG in `text-primary`.
- **Auth Tiles:** `rounded-[2rem]` (32px) on the 5rem login/auth icon squares.
- **Large Rounded Surfaces:** `rounded-2xl` (1rem) on connector registration cards, connector info callout, and audit timeline markers; `rounded-xl` on upload dropzone, empty state, preview/error panels.
- **Dashed Contours:** `border-2 border-dashed` on EmptyState and the upload dropzone; dashed hairlines (`border-dashed`) on the Default badge and the Disabled-by gate badge.
- **Borders:** 1px default everywhere via Tailwind `border` and the base `* { @apply border-border }`; 2px for non-validated/empty-state/dropzone dashed outlines and switch border; status strips are `h-0.5` (2px) and metric reveal bars are `h-1` (4px). Opacity modifiers on border color (`border-border/30`, `/40`, `/50`, `/60`) are the dominant divider treatment.

### Named Rules
**The Rounded-12 Card Rule.** Cards and panels use the 0.75rem radius family (`rounded-lg`/`rounded-xl`); controls use the derived `rounded-md` (0.625rem); badges, switches, dots, and avatars are full pills. Keep `--radius` as the single knob; do not hardcode a second card radius.

**The Dashed-Means-State Rule.** Dashed contours are reserved for empty, drop-target, default-value, and gated/disabled indicators; interactive surfaces and data cards use solid hairlines.

## Components

The component kit is shadcn-vue style: reka-ui primitives wrapped in Vue SFCs under `src/components/ui`, with `class-variance-authority` variants in `index.ts` and class merging through `cn()` (`twMerge(clsx(...))`). Domain components in `src/components` compose those primitives and add dense operator behavior.

### Primitives
- **Button** (`src/components/ui/button/Button.vue`, `index.ts`): Reka `Primitive` with `as`/`asChild`, cva base `inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md text-sm font-medium ring-offset-background transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:pointer-events-none disabled:opacity-50 [&_svg]:pointer-events-none [&_svg]:size-4 [&_svg]:shrink-0`. Variants: `default` (indigo fill, hover `bg-primary/90`), `destructive` (red fill, hover `/90`), `outline` (border-input, bg-background, hover becomes `bg-accent text-accent-foreground`, i.e. solid indigo with inverted foreground), `secondary` (muted gray fill, hover `/80`), `ghost` (transparent; hover `bg-accent text-accent-foreground`), `link` (`text-primary underline-offset-4 hover:underline`). Sizes: `default` h-10 px-4 py-2, `sm` h-9 px-3, `lg` h-11 px-8, `icon` h-10 w-10, `icon-sm` size-9, `icon-lg` size-11. Used everywhere; nav uses full-width ghost buttons with active overrides; compact card actions override to `h-8` and `text-[10px] font-bold`; uploads use `icon-sm`.
- **Badge** (`src/components/ui/badge/Badge.vue`, `index.ts`): cva base `inline-flex gap-1 items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold transition-colors focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2`. Variants: `default` (primary fill), `secondary` (secondary fill), `destructive` (destructive fill), `outline` (transparent with border, `text-foreground`), `warning` (`bg-yellow-500 text-white hover:bg-yellow-600`). There is no `success` or `info` variant. Domain code frequently overrides colors with utility classes, e.g. `bg-emerald-500/10 text-emerald-600 border-emerald-500/20`, `bg-blue-500/10 text-blue-500`, `text-[10px]`, dashed border, and `font-mono`.
- **Card** (`src/components/ui/card/*`): `Card` is `rounded-lg border bg-card text-card-foreground shadow-sm`; `CardHeader` `flex flex-col gap-y-1.5 p-6`; `CardTitle` `text-2xl font-semibold leading-none tracking-tight`; `CardDescription` `text-sm text-muted-foreground`; `CardContent` `p-6 pt-0`; `CardFooter` `flex items-center p-6 pt-0`. Domain usages override title sizes, add `pb-3`/`pb-4`, and add glass classes.
- **Input / Textarea / Label** (`input/Input.vue`, `textarea/Textarea.vue`, `label/Label.vue`): Input is `flex h-10 w-full rounded-md border border-input bg-background px-3 py-2 text-sm ring-offset-background placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 disabled:cursor-not-allowed disabled:opacity-50`, with file-input resets. Compact config fields override to `h-8 bg-background/50`; secret/config inputs add `font-mono`; login inputs use `h-12 bg-background/40 rounded-xl`; search inputs use `pl-9` with a positioned Lucide Search icon. Textarea is `min-h-[80px]` with the same border/focus treatment. Label is `text-sm font-medium leading-none peer-disabled:cursor-not-allowed peer-disabled:opacity-70`.
- **Select** (`select/*`): Reka Select wrappers. `SelectTrigger` is `flex h-10 w-full items-center justify-between rounded-md border border-input bg-background px-3 py-2 text-sm ... data-[placeholder]:text-muted-foreground focus:ring-2 focus:ring-ring focus:ring-offset-2 disabled:opacity-50 [&>span]:truncate`, with a 1rem ChevronDown at `opacity-50`. `SelectContent` is `relative z-50 max-h-96 min-w-32 overflow-hidden rounded-md border bg-popover text-popover-foreground shadow-md` with viewport `p-1`, open/close fade/zoom/slide animations, popper alignment, and scroll buttons. `SelectItem` is `py-1.5 pl-8 pr-2 text-sm rounded-sm` with a check indicator; focus uses `bg-accent text-accent-foreground`. Config fields use compact triggers `h-8 bg-background/50`; CronScheduleInput uses a full-width trigger.
- **Table** (`table/*`): Wrapper `relative w-full overflow-auto`; table `w-full caption-bottom text-sm`; header rows `border-b`; head `h-12 px-4 text-left align-middle font-medium text-muted-foreground`; body rows `border-b transition-colors hover:bg-muted/50 data-[state=selected]:bg-muted`; cells `p-4 align-middle`. Tables are often wrapped in `rounded-lg border border-border/50 overflow-hidden` or placed inside glass cards. Table headers frequently add `text-xs`.
- **Tabs** (`tabs/*`): `TabsList` `inline-flex h-10 items-center justify-center rounded-md bg-muted p-1 text-muted-foreground` (pages often override to `bg-muted/20` or `bg-muted/30`, flex-wrap, `h-auto`, or grid columns); `TabsTrigger` `inline-flex items-center justify-center whitespace-nowrap rounded-sm px-3 py-1.5 text-sm font-medium ... data-[state=active]:bg-background data-[state=active]:text-foreground data-[state=active]:shadow-sm`; `TabsContent` `mt-2`. ConnectorConfigModal also has a bespoke bottom-border tab strip: `border-b-2` active `border-primary text-primary`, inactive `border-transparent text-muted-foreground`.
- **Dialog** (`dialog/*`): Reka Dialog wrappers. Overlay `bg-black/80 backdrop-blur-sm`; content centered, `grid w-full max-w-lg gap-4 border bg-background p-6 shadow-lg sm:rounded-lg`, fade/zoom/slide data-state animations, close X at `right-4 top-4` with `opacity-70 hover:opacity-100`, `sr-only` "Close". Header left-aligned from `sm`; title `text-lg font-semibold leading-none tracking-tight`; description `text-sm text-muted-foreground`; footer `flex flex-col-reverse sm:flex-row sm:justify-end sm:space-x-2`. ConfirmDialog narrows to `sm:max-w-[425px]`; ConnectorConfigModal uses `sm:max-w-[550px] max-h-[85vh]`; AgentConfigDrawer converts DialogContent into a right-side sheet (`fixed right-0 top-0 left-auto`, `h-[100dvh]`, `sm:max-w-[480px]`, `sm:rounded-l-2xl sm:rounded-r-none`) with slide-in-from-right animation.
- **Toast** (`toast/*`): Reka Toast with module-level `useToast` store. `toastVariants` base `group pointer-events-auto relative flex w-full items-center justify-between space-x-4 overflow-hidden rounded-md border p-6 pr-8 shadow-lg transition-all`; variants: `default` (`border bg-background text-foreground`), `destructive` (`border-destructive bg-destructive text-destructive-foreground`), `warning` (`border-yellow-500 bg-yellow-50 text-yellow-900 dark:bg-yellow-900 dark:text-yellow-50 dark:border-yellow-500`). Title `text-sm font-semibold`; description `text-sm opacity-90`; close X is `absolute right-2 top-2` at `opacity-0` until group hover/focus. Viewport is `fixed top-0 z-[100] flex max-h-screen w-full flex-col-reverse p-4 sm:bottom-0 sm:right-0 sm:top-auto sm:flex-col md:max-w-[420px]`. `TOAST_LIMIT` is 1. `Toaster` is mounted once in `AdminLayout`.
- **Supporting primitives:** Switch (`h-6 w-11 rounded-full border-2 border-transparent`, checked `bg-primary`, unchecked `bg-input`, 1.25rem `bg-background` thumb shifting `translate-x-5`), Checkbox (custom 1rem `rounded-sm border border-primary` box with `CheckboxIndicator` drawing a check SVG in `text-primary`), DropdownMenu (`rounded-md border bg-popover p-1 shadow-md`, items `rounded-sm px-2 py-1.5 text-sm focus:bg-accent`), Tooltip (`rounded-md border bg-popover px-3 py-1.5 text-xs shadow-md`, 300ms delay), Skeleton (`animate-pulse rounded-md bg-muted`).

### Domain Components
- **StatusBadge** (`src/components/StatusBadge.vue`): Composes Badge with `flex items-center gap-1.5 py-0.5 px-2 font-medium` and a 0.875rem Lucide icon. Maps `healthy` to CheckCircle and variant `success`, `unhealthy`/`error` to XCircle and `destructive`, `warning` to AlertCircle and `warning`, `pending` to Clock and `secondary` (icon spins via `animate-spin`), `info` to Info and `info`, default Info/`outline`. Labels default to the raw status with `capitalize`. Because `badgeVariants` lacks `success` and `info`, those two render with base Badge classes only (no fill) and inherit text color; see Gotchas. `animate` prop adds `animate-pulse` to the icon.
- **MetricCard** (`src/components/MetricCard.vue`): Glass card `border-border/50 bg-card/50 backdrop-blur-sm` with `hover:shadow-md transition-all duration-300`. Header row puts a `text-sm font-medium text-muted-foreground` title beside an optional 1rem icon in a `p-2 rounded-lg bg-primary/5 text-primary` well. Content shows value at `text-2xl font-bold tracking-tight`, optional trend row (`text-success` up / `text-destructive` down / muted neutral with 0.75rem icon and `text-xs font-medium` trend value) and description. A 4px bottom reveal bar (`bg-gradient-to-r from-primary/40 via-primary/10 to-transparent scale-x-0 group-hover:scale-x-100 transition-transform duration-500 origin-left`) slides in on hover.
- **ConfigFieldCard** (`src/components/ConfigFieldCard.vue`): Glass card `border-border/50 bg-card/30 backdrop-blur-sm hover:border-primary/20 hover:bg-card/50 transition-all duration-300 group`, padding `p-4 md:p-6`. Left column: `ConfigFieldLabel`, optional `ConfigGateBadge`, dashed `Default` badge (`text-[10px] text-muted-foreground`), optional warning `StatusBadge` "Restart Required", one-line `text-xs text-muted-foreground` description that expands on group hover (`line-clamp-1 group-hover:line-clamp-none`), and gated "Ignored while off" mono key links. Right column (`flex items-center gap-4 min-w-[300px] justify-end`): control by field type (`Switch` with Enabled/Disabled label in primary/muted; `Input type=number` `w-24 h-8 text-right bg-background/50`; enum `Select` `w-[200px]` / trigger `h-8 bg-background/50`; text input `max-w-[200px] h-8 bg-background/50`). Gated controls set `disabled` and `disabled:opacity-40 disabled:cursor-not-allowed`. Action row: ghost icon reset draft (`h-8 w-8 hover:bg-destructive/10 hover:text-destructive`) when changed; ghost `Reset` (`h-8 text-[10px] font-bold text-muted-foreground hover:text-primary`) when overridden and allowed; primary `Save` (`size="sm"` overridden to `h-8 gap-2`) disabled unless changed and not saving/gated, with Save or spinning History icon and `Saving...` text. Highlighted target adds `ring-2 ring-primary ring-offset-2 ring-offset-background`.
- **ConfigFieldLabel** (`src/components/ConfigFieldLabel.vue`): Label row with `text-sm font-semibold tracking-tight text-foreground/90`, a `text-xs font-mono text-muted-foreground truncate` key name, optional `warning` Badge "Deprecated" at `text-[10px]`, and an Info icon button (`text-muted-foreground/60 hover:text-muted-foreground`) whose Tooltip shows details (`text-xs leading-relaxed`) and optional `Default: ...` hint (`text-[10px]`).
- **ConfigGateBadge** (`src/components/ConfigGateBadge.vue`): Dashed `outline` Badge button with Lock icon: `Disabled by <font-mono>primary.key</font-mono>` plus `+N` for additional failed parents, linked by id to the gated control's `aria-describedby`. Tooltip lists each parent key/value (`font-mono`) and an optional note; clicking jumps to the primary parent setting. Wrapper focus ring `focus-visible:ring-primary`.
- **ConnectorCard** (`src/components/ConnectorCard.vue`): Glass card `bg-card/40 backdrop-blur-sm border-border/50`, hover border/shadow, disabled connectors `opacity-70`. Top 2px status bar uses hardcoded gradient classes: healthy `from-emerald-500 to-teal-500`, syncing `from-blue-500 to-indigo-500`, error `from-red-500 to-rose-500`, default `from-muted to-muted`. Header: 2.5rem rounded-xl status-tinted icon well (`bg-emerald-500/10 text-emerald-500`, etc.), title `text-base`, Remote badge (blue outline) or Local badge (muted), optional push-status dot (8px `w-2 h-2` green/red/amber/gray with custom hover panel), `text-xs` description, and enable Switch. Content: capability badges (Live Search blue, Extraction purple, Configured emerald, Unconfigured amber with hover credential list), 3-column stat tiles (`p-2 rounded-lg bg-muted/30`, values `text-lg font-bold` or `text-sm font-medium`, captions `text-[10px] uppercase tracking-wide`), error banner (red tinted border), test-result banner (red/amber/emerald tints), split primary `Sync Now`/chevron dropdown button, outline destructive actions (`Test Connection`, `Clear Schedule`, `Reset Sync State`), and configuration/agent-settings triggers.
- **ConnectorConfigModal** (`src/components/ConnectorConfigModal.vue`): Dialog `sm:max-w-[550px] max-h-[85vh]` with `Settings2` title and custom border-b tab strip (Overview, Credentials, Source Config when extraction, Uploads for `uploads` connector). Overview: live-query Switch row, capability chips, 2-column stats, CronScheduleInput, destructive outline actions, health-state banner. Credentials: accordion-style secret groups (`rounded-lg border border-border/60`), status chips, mono `Label` + password `Input` with eye toggle, outline save button (`h-8`). Footer: outline Cancel and primary `Save Changes` with spinner/Save icon, hidden on Source Config/Uploads tabs.
- **AgentConfigDrawer** (`src/components/AgentConfigDrawer.vue`): Right-side dialog sheet (`sm:max-w-[480px] h-[100dvh]`, `sm:rounded-l-2xl`). Sections with primary 1rem icons and `text-sm font-semibold` titles: Model (provider/endpoint/model/temperature inputs, `font-mono h-9`, per-field Override/Clear ghost buttons, muted inheritance hint text `text-[11px]`), Thinking (Select), Tool access (Switch row plus scrollable checkbox list with mono tool names), optional per-connector API key (mono input), and System prompt (source Badge + mono key + link button "Edit in Prompts"). Footer: destructive outline "Reset overrides" when overridden, Cancel and primary Save changes; ConfirmDialog for reset.
- **RegisterConnectorModal** (`src/components/RegisterConnectorModal.vue`): Centered Dialog with base_url/service_key/name inputs, inline validation errors in destructive text, result state, and errors from API rendered as destructive notices.
- **CronScheduleInput** (`src/components/CronScheduleInput.vue`): Label with Clock icon, preset `Select`, conditional custom cron `Input` in `font-mono text-sm` with destructive border and error line (`text-xs text-destructive`), muted manual-only notice (`bg-muted/30 border-border/50 rounded-md p-2.5`), and info/description line.
- **EmptyState** (`src/components/EmptyState.vue`): `flex flex-col items-center justify-center p-12 text-center border-2 border-dashed rounded-xl bg-muted/5`. Icon in `p-4 rounded-full bg-primary/5` with `w-12 h-12 text-primary/40`; title `text-lg font-semibold tracking-tight`; description `text-sm text-muted-foreground max-w-xs mx-auto mt-2 mb-6`; optional outline Button with `shadow-sm`.
- **ConfirmDialog** (`src/components/ConfirmDialog.vue`): DialogContent `sm:max-w-[425px]` with title/description, footer `gap-2 sm:gap-0`, ghost Cancel button, and confirm Button with `variant` `default` or `destructive`, disabled while loading or `confirmDisabled`, inline spinner (`mr-2 h-4 w-4 animate-spin rounded-full border-2 border-current border-t-transparent`) and label.
- **SourceConfigTab / UploadsTab** (`src/components/SourceConfigTab.vue`, `UploadsTab.vue`): Source Config renders per-connector property editors (text/number/boolean/stringArray/objectArray, mono inputs, textareas, switches, GitHub repo tree with checkboxes, sticky header row `bg-muted/80 backdrop-blur`) and an outline Save Source Config button. Uploads combines a "Process uploads" bar with Sync Now, a dashed drag-and-drop zone (`border-2 border-dashed rounded-lg p-6`, drag active `border-primary bg-primary/5`), selected-file list with validation errors, upload progress bar (`h-1.5 bg-muted`, fill `bg-primary`), read-only uploaded file browser with search/refresh/delete, and ConfirmDialog for deletion. Both live inside ConnectorConfigModal tabs.
- **Ontology components** (`OntologyViewer.vue`, `OntologyDiffViewer.vue`, `OntologyProposalDiff.vue`): Glass cards with tables, badges, and colored diff states. OntologyViewer uses collapsible entity rows and type badges mapped to blue/green/purple/orange/pink/gray tints, plus relation pills with primary-tinted predicate badges. OntologyDiffViewer uses native `<select>` elements (not shadcn Select), a similarity card with indigo/emerald gradient wash and `text-3xl font-black` percentage, and green/red/yellow diff panels. OntologyProposalDiff uses destructive-tinted destructive section requiring exact text confirmation (proposal id or `REMOVE`), checkbox rows with mono identities, guardrail cards, amber remediation panels, and destructive/inline error panels.
- **Canonicalization components** (`src/components/canonicalization/*`): Glass cards for TriggerControls, StatisticsDashboard, PendingApprovalsTable, RejectedItemsTable, and CanonicalizationSettings. Shared anatomy: `p-2.5 rounded-xl` tinted icon well, `CardTitle`/`CardDescription`, outline header action, skeleton loaders, tables with compact `text-xs` cells, and tinted count badges (amber pending, destructive rejected, primary stats).
- **ThemeToggle** (`src/components/ThemeToggle.vue`): Ghost icon Button `rounded-full w-9 h-9` with Sun (when `theme === 'dark'`, classes `h-[1.2rem] w-[1.2rem] rotate-90 scale-0 transition-all dark:rotate-0 dark:scale-100`) and Moon (when light, `rotate-0 scale-100 dark:-rotate-90 dark:scale-0`), `sr-only` "Toggle theme", and title `Switch to light mode` / `Switch to dark mode`.
- **AdminLayout** (`src/layouts/AdminLayout.vue`): Shell described in Layout; includes all 14 nav items (Dashboard, Connectors, Pipeline, Ontology, Canonicalization, Ingestion, API Keys, Users, Usage, Prompts, Intents, Config, Health, Audit Log), version pill, status dots, logout, and `<Toaster />`.

## Do's and Don'ts

- **Do** build content cards as glass panels: `border-border/50 bg-card/40 backdrop-blur-sm` (or `/30` for config fields, `/50` for metrics and dashboards).
- **Do** use the indigo tokens (`primary`, `accent`, `ring`) for all primary actions, active nav, focus rings, and active controls.
- **Do** use `font-mono` for config keys, secret names, API keys, cron expressions, job/session IDs, hashes, tool names, URLs, and raw error strings.
- **Do** keep page headers to `<h1 class="text-3xl font-bold tracking-tight">` plus a `text-muted-foreground` subtitle (Pipeline's `text-2xl` and Login's `text-4xl` are established exceptions).
- **Do** use 1.5rem (`p-6`) main padding, 1rem (`p-4`) nav padding, 4rem (`h-16`) header and brand row, and 16rem (`w-64`) sidebar width.
- **Do** use `space-y-6`/`space-y-8` page stacks and the established grids (`md:grid-cols-2`, `lg:grid-cols-4`, `lg:grid-cols-2` for connector cards).
- **Do** confirm destructive actions with `ConfirmDialog` (`variant="destructive"`) or exact-text confirmation for ontology proposal removals/retypes/renames.
- **Do** show `ConfigGateBadge` and disable the control (`disabled:opacity-40 disabled:cursor-not-allowed`) when a config gate is off; connect the badge to the input with `aria-describedby`.
- **Do** use 10px uppercase `font-black tracking-widest` micro-labels for dense section/status headers, and `text-xs text-muted-foreground` for descriptions.
- **Do** use Lucide icons at 1rem in buttons, 0.875rem in StatusBadge, and 1rem–1.25rem inside tinted icon wells (`rounded-lg`/`rounded-xl` with `bg-primary/5`, `bg-card`, or status-tinted fills).
- **Do** use `StatusBadge` for operational states and `variant="warning"` toast for restart-required saves; destructive API failures use `variant="destructive"` toast.
- **Don't** pass `variant="success"` or `variant="info"` to `Badge` or assume `StatusBadge` healthy/info renders a colored fill; those variants are not defined in `badgeVariants`, so only base badge classes apply today.
- **Don't** use `bg-accent` as a neutral gray hover; `--accent` equals `--primary` indigo, so outline/ghost hover becomes a solid indigo fill with inverted text.
- **Don't** add a second interactive accent or replace indigo with NodeKAT cyan in this UI without an approved redesign; the incumbent is indigo.
- **Don't** add a custom font/import or wordmark; the admin UI uses Tailwind's system stacks and the title "Admin Dashboard".
- **Don't** rely on the CSS comment hexes (`#6366f1`, `#020617`) as tokens; compute from the HSL custom properties.
- **Don't** assume `--warning` drives all warning UI; Badge warning uses `yellow-500`, toast warning uses `yellow-50`/`yellow-900`.
- **Don't** use raw `var(--primary)` as a CSS color in inline styles or `rgba(var(--primary), ...)`; the variables are bare HSL triplets and must be wrapped in `hsl(var(--primary) / alpha)`.
- **Don't** introduce native `<select>` or one-off custom controls beyond existing legacy instances; new controls use shadcn-vue wrappers (Select, Switch, Checkbox, Input, Textarea).
- **Don't** collapse the desktop sidebar; the toggle is mobile-only (`lg:hidden`) and the sidebar is `lg:relative lg:translate-x-0`.
- **Don't** show secret values in plain text by default; secret inputs stay masked with eye toggles and API keys reveal once in a `font-mono` block.
- **Don't** put non-status bright color families on decorative surfaces; hardcoded emeralds/blues/purples/ambers/reds are status and telemetry signals.
- **Don't** send a destructive mutation without an explicit confirmation path and, where supported, a `variant: 'destructive'` toast on failure.

## Themes & Modes

Theming is class-based and token-driven:
- `tailwind.config.js` sets `darkMode: ["class"]`, so every `dark:` utility activates only when `.dark` is on an ancestor (in practice `<html>`).
- `src/style.css` defines light tokens in `:root` and dark overrides in `.dark`; the base layer applies `* { @apply border-border; }` and `body { @apply bg-background text-foreground; }`.
- `src/stores/theme.ts` (`useThemeStore`, Pinia setup store) holds `theme = ref<'light' | 'dark'>('dark')`. `init()` reads `localStorage.getItem('theme')`; if a saved string exists it is trusted as the theme, otherwise it reads `window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'`. `updateDOM()` toggles `document.documentElement.classList.add/remove('dark')` and writes `localStorage.setItem('theme', theme.value)`. `toggle()` flips the value and calls `updateDOM()`; `set(newTheme)` sets and calls `updateDOM()`.
- `ThemeToggle.vue` calls `themeStore.toggle()`. A ThemeToggle is rendered in the sidebar header on mobile (`lg:hidden`), in the main header on desktop (`hidden lg:flex`), and at the top-right of the login page. The auth success page has no toggle.
- Default experience is dark: store initial value is `dark`, and when no saved preference exists the system `prefers-color-scheme` decides. A saved `localStorage.theme` wins on subsequent loads.
- `init()` is called only in `AdminLayout.vue`'s `onMounted` (`themeStore.init()`), not in `main.ts`, `App.vue`, `LoginPage.vue`, or `AuthSuccessPage.vue`. Public auth screens therefore render with whatever `.dark` class is already on `<html>`; on a fresh load without the class, Login is light and the store value is still `dark` until toggled or an authenticated layout mounts. Because no inline pre-paint script runs in `index.html`, there is a possible light-to-dark flash (FOUC) on first load before the layout's `onMounted` adds `.dark`.
- Mode-specific token overrides are limited to the color table above. `--radius: 0.75rem` is inherited from `:root` in both modes. Dark mode flips `--primary-foreground`, `--accent-foreground`, `--success-foreground`, `--warning-foreground`, and `--info-foreground` to `hsl(240 10% 4%)`, so bright semantic fills carry dark text.
- Tailwind dark utilities also appear directly in templates: login blobs (`dark:bg-primary/5`, `dark:bg-indigo-500/5`), login error panel (`dark:bg-red-900/20`), connector/badge dark text variants (`dark:text-emerald-400`, etc.), login card dark shadow, and ThemeToggle icon classes (`dark:rotate-0 dark:scale-100`).

## Voice & Copy

The UI speaks like an internal operations console: terse, literal, and technical. It names infrastructure and configuration keys directly and assumes an admin operator. Sentence case is the default for headings, labels, and buttons; uppercase is reserved for micro-kickers, status chips, and login field labels.

- **Page headings:** Noun phrases, no marketing verbs: "System Overview", "Connectors", "System Configuration", "Document Ingestion", "Ontology Engine", "Canonicalization", "API Management", "Intent Registry", "Prompt Engineering", "Token Usage", "System Health", "Audit Trail".
- **Subtitles:** One short descriptive sentence, often sentence fragment without a period (e.g. "Manage connectors for live search routing and data extraction.", "Track every configuration change.", "Manage feature flags, search parameters, system limits, and secrets."). Login uses the kicker "Security Control Center" and "Welcome back to the dashboard".
- **Buttons and actions:** Imperative verb phrases in title case or sentence case: "Sign In", "Create Account", "Register connector", "Refresh", "Sync Now", "Extract Only", "Preprocess Only", "Ingest Only", "Test Connection", "Configure", "Save Changes", "Save Source Config", "Reset Sync State", "Clear Schedule", "Refresh Statistics", "Run Full Pipeline", "Recompute proposal", "Apply proposal (N additions)", "Discard", "Delete", "Cancel", "Confirm". Loading labels use an ellipsis: "Saving...", "Syncing...", "Testing...", "Clearing...", "Resetting...", "Uploading...", "Loading uploads...".
- **Field labels:** Plain names ("Provider", "Model", "Endpoint", "Secret name", "Type", "All tools (default)", "Repository Contents"). Login field labels are uppercase micro-kickers: "Full Name", "Email", "Password", "Confirm Password". Placeholders give format examples or inheritance state: "name@company.com", "Min 8 characters", "e.g., 0 */4 * * *", "One item per line", "Inherited (not set)", "Search configuration keys...".
- **Statuses:** Lowercase raw statuses are common in data (`healthy`, `degraded`, `unreachable`, `unknown`, `ok`, `syncing`, `error`, `idle`), while badges and labels capitalize ("Enabled"/"Disabled", "Configured"/"Unconfigured", "Processed"/"Pending", "Current Active", "System Operational", "Issues Detected", "Restart Required", "Disabled by <key>"). Header telemetry reads "System Active" and "Session Active".
- **Toast and error copy:** Short title plus detail; success titles are nouns or past-tense outcomes ("Success", "Restart Required", "Update Failed", "Agent config saved", "Overrides reset", "Upload complete", "File deleted", "Sync triggered", "Copied", "No changes"), descriptions add context ("Change saved. Please restart to apply.", "Nothing to save"). API errors prefer the server's `detail` or `message` verbatim, with fallbacks like "Failed to load agent config", "Failed to delete user", "Network error. Please try again.".
- **Confirmation and caution copy:** Explicit consequences: "This cannot be undone.", "citations to it will return 410 Gone", "The local plugin (if any) re-appears.", "Destructive items stay disabled until the confirmation text matches exactly.", "No schedule set — extraction runs via manual triggers only." (source uses an em dash).
- **Empty and failure states:** Literal and actionable: "No connectors found", "No audit entries found", "No pending candidates", "No files uploaded yet. Use the upload form above to add documents.", "Select two different ontologies to compare", "Failed to load connectors", "Showing last known connector state".
- **Security and trust cues:** Login footer: "By signing in, you agree to our Security Policy and Access Controls." plus "AES-256" and "Cloud Scale" microlabels; footer "© 2026 Admin Dashboard • Internal Management Portal". API key page warns that auto-provisioned keys have Delete and Revoke & Block actions and that blocked users cannot provision again until unblocked.
- **Dates and numbers:** Relative times in ConnectorCard ("Just now", "12m ago", "3h ago"), locale timestamps elsewhere, UTC explicitly labeled on the Usage page ("Today (UTC)", "UTC" suffix on event times), compact token formatting (`1.2M`, `34.5k`), and long IDs truncated with an ellipsis or short SHA prefix (`sha256 <16 chars>…`), with title attributes for full values.

## Gotchas

- **Theme init runs only inside `AdminLayout`.** `useThemeStore.init()` is called in `AdminLayout.vue` `onMounted`; `LoginPage`, `AuthSuccessPage`, `main.ts`, and `App.vue` do not call it. Fresh public-route loads show light tokens (no `.dark` class) even though the store defaults to `dark`, and the Login toggle starts from store state `dark` without having applied the saved preference yet. There is no pre-paint inline theme script in `index.html`, so dark-mode users can see a light flash before `.dark` is applied (FOUC). Saved `localStorage.theme` is cast to the union type without validation; any non-`dark` string removes the class.
- **Token comments lie about two hex values.** Light `--primary` is annotated `/* Electric Indigo #6366f1 */` but `hsl(250 95% 65%)` resolves near `#6d51fb`; dark `--background` is annotated `/* Deep slate #020617 */` but `hsl(240 10% 4%)` resolves near `#09090b`. Use HSL values. Similar approximations exist for semantic colors.
- **HSL variables are not complete colors.** `--primary` is `250 95% 65%`, not `hsl(...)`. Custom CSS and Tailwind arbitrary values must write `hsl(var(--primary) / 0.1)`. `IngestionPage.vue` and `OntologyPage.vue` contain `shadow-[0_0_10px_rgba(var(--primary),0.5)]` on progress bars; that produces an invalid color (HSL triplet inside `rgba()`), so the glow is not reliable.
- **`StatusBadge` has two undefined variants.** It maps `healthy` → `success` and `info` → `info`, but `badgeVariants` in `src/components/ui/badge/index.ts` defines only `default`, `secondary`, `destructive`, `outline`, and `warning`. cva returns only the base Badge classes for unknown variant keys, so healthy and info statuses render with no fill and no variant-specific text/border classes. Tests in `tests/health-connectors.spec.ts` assert the warning/destructive/secondary outcomes, not healthy fill.
- **Warning color is inconsistent across components.** `Badge` variant `warning` uses `bg-yellow-500 text-white hover:bg-yellow-600`; `toastVariants.warning` uses `border-yellow-500 bg-yellow-50 text-yellow-900 dark:bg-yellow-900 dark:text-yellow-50`; the `--warning` CSS token is `hsl(38 92% 50%)` light / `hsl(38 92% 55%)` dark and is used by other warning surfaces (blocked users, health contract). They are three different treatments.
- **`accent` is not a neutral hover token.** Light and dark `--accent` equal `--primary` (indigo), with `--accent-foreground` white/near-black. `Button` outline/ghost hover uses `hover:bg-accent hover:text-accent-foreground`, so hovering an outline button fills it indigo. Several page elements use `hover:bg-accent/50` on rows/buttons; expect an indigo tint rather than gray.
- **Radius overrides make `rounded-lg` and `rounded-xl` identical.** Tailwind `borderRadius` extension overrides `sm`/`md`/`lg` to `calc(var(--radius) - 4px/2px 0)` and `var(--radius)`, while `xl` stays Tailwind's default `0.75rem`, which equals `--radius`. Changing `--radius` moves sm/md/lg but not xl/2xl/3xl. Effective radii used: `rounded` 0.25rem, `sm` 0.5rem, `md` 0.625rem, `lg`/`xl` 0.75rem, `2xl` 1rem, `3xl` 1.5rem, plus arbitrary `rounded-[2rem]` on auth icons.
- **Tailwind 3 HSL mapping.** `tailwind.config.js` maps each color to `hsl(var(--token))` and opacity modifiers compile to `hsl(var(--token) / <alpha>)` in Tailwind 3.4. Tailwind v4-style `hsl(var(--token) / 0.5)`-free shortcuts or CSS `color-mix` are not in use. The project is on Tailwind `^3.4.0` with `tailwindcss-animate`.
- **Glass behavior depends on what is behind it.** Cards use `bg-card/30`–`/60` with `backdrop-blur-sm` and `border-border/50`; over the page background the blur is subtle, over gradient blobs or scrolled content it is more visible. Dialog overlay also blurs with `bg-black/80 backdrop-blur-sm`. Removing `bg-card/` opacity overrides turns cards opaque `bg-card` and changes the look substantially.
- **Heavy utility-class sprawl and arbitrary values.** A snapshot count finds roughly 110 `text-[10px]`, 42 `text-[9px]`, 39 `text-[11px]`, one `text-[8px]`, plus arbitrary `h-[1px]`, `w-[1px]`, `max-w-[...]`, `rounded-[2rem]`, `grid-cols-...`, and `shadow-[...]` values across SFC templates. There is no dedicated design-token module beyond `src/style.css` and the Tailwind config; component styling is split across cva `index.ts` files, `src/style.css`, and per-template utility classes. Copying markup requires copying those classes.
- **Sidebar collapse is mobile-only.** `AdminLayout` stores `sidebarOpen = ref(true)` locally and exposes a toggle button only below `lg` (`lg:hidden`). At `lg+` the aside is `lg:relative lg:translate-x-0`, always visible. The toggle state is not persisted and does not apply on desktop.
- **Navigation uses Buttons, not RouterLinks.** Sidebar entries are ghost `<Button>` elements that call `router.push(item.path)`, with active state matched by exact `route.path === item.path`. They do not render anchor semantics or `aria-current`. Redirected paths (`/agents`, `/extraction`) highlight no nav item.
- **Toasts are limited and slow to remove.** `use-toast.ts` sets `TOAST_LIMIT = 1` and `TOAST_REMOVE_DELAY = 1000000` ms; each new toast slices the list to one. Dismissal sets `open: false` and queues removal far in the future. `Toaster` is mounted only inside `AdminLayout`, so authentication pages have no toast host (they show inline error copy instead).
- **Legacy drift from the marketing-site system.** The marketing-site NodeKAT system (`nodekatai-site/DESIGN.md`) uses blueprint cyan (`#38bdf8`) as its single signal accent, IBM Plex Sans/Mono, an Audiowide wordmark only, and no purple/rainbow AI gradients. This admin UI instead ships electric indigo (`250 95% 65%`/`70%`), Tailwind system fonts, no NodeKAT mark (title reads "Admin Dashboard"), indigo-400/500/600 gradients, blurred auth blobs, glass cards, multicolor hardcoded status hues, and dark-by-default slate. `shared/brand.md` explicitly leaves accent and fonts to each surface's own system (and documents the admin UI's Tailwind system stacks), so indigo and the system fonts are surface-specific choices rather than shared-brand violations. This is documented drift from the marketing site, not a target to fix in this snapshot.
- **Native controls and bespoke widgets remain.** `OntologyDiffViewer.vue` uses raw `<select>` elements styled with utilities instead of shadcn Select; `Checkbox.vue` is a custom minimal implementation (1rem bordered box with check indicator, no filled checked background); `ConnectorConfigModal` uses a custom border-b tab strip rather than `Tabs`; some modals use manual state (`v-if` + `open`) rather than DialogTrigger. `scrollbar-thin` utilities are defined locally in `PromptsPage.vue` (and referenced in `HealthPage.vue` without a global definition).
- **Focus visibility relies on `focus-visible` rings.** Buttons, inputs, selects, tabs, dialog close, and checkbox use `focus-visible:ring-2 ring-ring ring-offset-2 ring-offset-background`; the ring color is indigo (`--ring`). Native `<select>` elements in OntologyDiffViewer use `focus:ring-2 focus:ring-primary` instead.
- **Reduced-motion handling is limited.** Animations include `animate-pulse`, `animate-spin`, `animate-fade-in`, slide-up route transitions, gradient reveals, and `transition-all`. Only `PipelinePage.vue` has a narrow local `@media (prefers-reduced-motion: reduce)` override that disables `.animate-fade-in` (`animation: none`); other animations and transitions lack global reduced-motion handling.
- **API key/secret handling is masked by default.** Secret fields use `type="password"` with an eye toggle button; API key reveal uses a `select-all` mono block; audit entries store old/new values as mono blocks. Do not paste real secrets into documentation or specimen content.

## Source Map

Base path for UI files: `FluidRAG/services/admin-ui/`.

- **Token and build configuration:** `tailwind.config.js`, `src/style.css`, `components.json`, `package.json`, `index.html`, `postcss.config.js`, `vite.config.ts`, `src/main.ts`, `src/App.vue`.
- **Theme, routing, layout, shared utilities:** `src/stores/theme.ts`, `src/layouts/AdminLayout.vue`, `src/router/index.ts`, `src/lib/utils.ts`, `src/components/ThemeToggle.vue`.
- **UI primitives (`src/components/ui/`):** `button/Button.vue`, `button/index.ts`, `badge/Badge.vue`, `badge/index.ts`, `card/Card.vue`, `card/CardHeader.vue`, `card/CardTitle.vue`, `card/CardDescription.vue`, `card/CardContent.vue`, `card/CardFooter.vue`, `input/Input.vue`, `textarea/Textarea.vue`, `label/Label.vue`, `select/Select.vue`, `select/SelectTrigger.vue`, `select/SelectContent.vue`, `select/SelectItem.vue`, `select/SelectValue.vue`, `select/SelectScrollUpButton.vue`, `select/SelectScrollDownButton.vue`, `table/Table.vue`, `table/TableHeader.vue`, `table/TableHead.vue`, `table/TableBody.vue`, `table/TableRow.vue`, `table/TableCell.vue`, `tabs/Tabs.vue`, `tabs/TabsList.vue`, `tabs/TabsTrigger.vue`, `tabs/TabsContent.vue`, `dialog/Dialog.vue`, `dialog/DialogContent.vue` (contains the DialogOverlay and close X), `dialog/DialogHeader.vue`, `dialog/DialogTitle.vue`, `dialog/DialogDescription.vue`, `dialog/DialogFooter.vue`, `dialog/DialogTrigger.vue`, `dialog/DialogClose.vue`, `toast/Toast.vue`, `toast/index.ts`, `toast/use-toast.ts`, `toast/Toaster.vue`, `toast/ToastViewport.vue`, `toast/ToastClose.vue`, `toast/ToastTitle.vue`, `toast/ToastDescription.vue`, `toast/ToastProvider.vue`, `switch/Switch.vue`, `checkbox/Checkbox.vue`, `dropdown-menu/*.vue`, `tooltip/*.vue`, `skeleton/Skeleton.vue`.
- **Domain components (`src/components/`):** `StatusBadge.vue`, `MetricCard.vue`, `ConfigFieldCard.vue`, `ConfigFieldLabel.vue`, `ConfigGateBadge.vue`, `ConnectorCard.vue`, `ConnectorConfigModal.vue`, `AgentConfigDrawer.vue`, `RegisterConnectorModal.vue`, `CronScheduleInput.vue`, `EmptyState.vue`, `ConfirmDialog.vue`, `SourceConfigTab.vue`, `UploadsTab.vue`, `OntologyViewer.vue`, `OntologyDiffViewer.vue`, `OntologyProposalDiff.vue`.
- **Canonicalization components:** `src/components/canonicalization/TriggerControls.vue`, `StatisticsDashboard.vue`, `PendingApprovalsTable.vue`, `RejectedItemsTable.vue`, `CanonicalizationSettings.vue`.
- **Pages (`src/pages/`):** `DashboardPage.vue`, `ConnectorsPage.vue`, `PipelinePage.vue`, `OntologyPage.vue`, `CanonicalizationPage.vue`, `IngestionPage.vue`, `ApiKeysPage.vue`, `UsersPage.vue`, `UsagePage.vue`, `PromptsPage.vue`, `IntentsPage.vue`, `ConfigPage.vue`, `HealthPage.vue`, `AuditPage.vue`, `LoginPage.vue`, `AuthSuccessPage.vue`.
- **Tests and docs:** `tests/health-connectors.spec.ts`, `tests/config-field-gate.spec.ts`, `tests/config-field-label.spec.ts`, `tests/connector-card.spec.ts`, `tests/register-connector-modal.spec.ts`, `tests/agent-config-drawer.spec.ts`, `tests/source-config-tab.spec.ts`, `tests/uploads-tab.spec.ts`, `tests/use-toast.spec.ts`, `tests/ontology-proposal-diff.spec.ts`; `FluidRAG/docs/ADMIN_UI_EXTRACTION.md`.
- **Shared context read:** `product-design-systems/shared/brand.md`, `product-design-systems/nodekatai-site/DESIGN.md`.
