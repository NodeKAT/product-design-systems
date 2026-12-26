#!/usr/bin/env python3
"""Keep the high-risk specimen sections in sync with their source repos.

Currently generated:
- FluidChat `design-system.html`: plan-card feature lists from
  `apps/web/src/components/billing/plan-display.ts`, and the period-switch
  thumb/label colors from `apps/web/src/styles/app.css`.
- FluidRAG admin `design-system.html`: StatusBadge demo rows from
  `FluidRAG/services/admin-ui/src/components/StatusBadge.vue`.

Usage:
  python3 scripts/sync_specimens.py           # check only, exit 1 on drift
  python3 scripts/sync_specimens.py --write   # update specimen HTML in place

Requires the sibling source repos (`FluidChat`, `FluidRAG`). No external deps.
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKSPACE = ROOT.parent

# Lucide icon paths matching StatusBadge.vue's imported icons.
ICON_PATHS = {
    "CheckCircle": '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/>',
    "XCircle": '<circle cx="12" cy="12" r="10"/><path d="m15 9-6 6M9 9l6 6"/>',
    "AlertCircle": '<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>',
    "Clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "Info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
}

PLAN_ORDER = ["starter", "pro", "enterprise"]
PLAN_LABELS = {"starter": "Starter", "pro": "Pro", "enterprise": "Enterprise"}


def strip_ts_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return re.sub(r"//[^\n]*", "", text)


def parse_plan_cards() -> dict[str, list[str]]:
    source = WORKSPACE / "FluidChat/apps/web/src/components/billing/plan-display.ts"
    text = strip_ts_comments(source.read_text())
    counts_block = re.search(r"PLAN_CARD_COUNTS[^=]*=\s*\{(.*?)\n\};", text, re.S)
    features_block = re.search(r"PLAN_CARD_FEATURES[^=]*=\s*\{(.*?)\n\};", text, re.S)
    if not counts_block or not features_block:
        raise SystemExit(f"Could not parse PLAN_CARD_COUNTS / PLAN_CARD_FEATURES from {source}")

    cards: dict[str, list[str]] = {}
    for slug in PLAN_ORDER:
        counts_match = re.search(rf"{slug}:\s*\{{([^}}]*)\}}", counts_block.group(1))
        features_match = re.search(rf"{slug}:\s*\[(.*?)\]", features_block.group(1), re.S)
        if not counts_match or not features_match:
            raise SystemExit(f"Could not parse plan card data for {slug}")
        fields = {}
        for name in ("seats", "knowledgeNodes", "connectors"):
            literal = re.search(rf"{name}:\s*'([^']*)'", counts_match.group(1))
            null = re.search(rf"{name}:\s*null\b", counts_match.group(1))
            if literal:
                fields[name] = literal.group(1)
            elif null:
                fields[name] = None
            else:
                raise SystemExit(f"Missing {name} in PLAN_CARD_COUNTS.{slug}")
        features = re.findall(r"'([^']*)'", features_match.group(1))
        lines = [fields["seats"], fields["knowledgeNodes"]]
        if fields["connectors"] is not None:
            lines.append(fields["connectors"])
        lines.extend(features)
        cards[slug] = lines
    return cards


def generate_fluidchat_specimen(specimen: str) -> str:
    cards = parse_plan_cards()
    for slug, lines in cards.items():
        label = PLAN_LABELS[slug]
        pattern = re.compile(
            rf"(<h3[^>]*>{re.escape(label)}</h3>.*?\n)([ \t]*)(<ul[^>]*>)(.*?)(</ul>)", re.S
        )

        def replacement(m: re.Match[str], lines: list[str] = lines) -> str:
            list_items = "".join(f"<li>{html.escape(line)}</li>" for line in lines)
            return (
                f"{m.group(1)}{m.group(2)}{m.group(3)}\n"
                f"{m.group(2)}  {list_items}\n"
                f"{m.group(2)}{m.group(5)}"
            )

        specimen, count = pattern.subn(replacement, specimen, count=1)
        if count != 1:
            raise SystemExit(f"Could not locate {label} plan card list in FluidChat specimen")

    app_css = (WORKSPACE / "FluidChat/apps/web/src/styles/app.css").read_text()

    def block(selector: str) -> dict[str, str]:
        idx = app_css.find(selector + " {")
        if idx < 0:
            raise SystemExit(f"Could not find CSS block {selector!r} in app.css")
        start = app_css.find("{", idx) + 1
        end = app_css.find("}", start)
        body = app_css[start:end]
        return {
            key.strip(): value.strip()
            for key, value in re.findall(r"([\w-]+)\s*:\s*([^;]+);", body)
        }

    def last_var(value: str) -> str:
        vars_ = re.findall(r"var\(--[A-Za-z0-9_-]+\)", value)
        if not vars_:
            raise SystemExit(f"Expected a CSS var() in {value!r}")
        return vars_[-1]

    dark_thumb = block(".period-switch-thumb::after")
    light_thumb = block("[data-theme='light'] .period-switch-thumb::after")
    dark_label = block(".period-switch button[aria-pressed='true']")
    light_label = block("[data-theme='light'] .period-switch button[aria-pressed='true']")

    dark_line = (
        "    .period-thumb { border-radius: 999px; min-height: 30px; font-size: 14px; "
        f"background: {dark_thumb['background']}; color: {dark_label['color']}; "
        f"border-color: {last_var(dark_thumb['border'])}; }}"
    )
    light_line = (
        '    [data-theme="light"] .period-thumb { '
        f"background: {light_thumb['background']}; color: {light_label['color']}; "
        f"border-color: {last_var(light_thumb['border-color'])}; }}"
    )
    specimen, count1 = re.subn(
        r"^[ \t]*\.period-thumb \{[^\n]*\}$", lambda _: dark_line, specimen, count=1, flags=re.M
    )
    specimen, count2 = re.subn(
        r'^[ \t]*\[data-theme="light"\] \.period-thumb \{[^\n]*\}$',
        lambda _: light_line,
        specimen,
        count=1,
        flags=re.M,
    )
    if count1 != 1 or count2 != 1:
        raise SystemExit("Could not locate .period-thumb generated CSS lines in FluidChat specimen")
    return specimen


def parse_status_badge() -> tuple[dict[str, str], dict[str, str], set[str]]:
    source = WORKSPACE / "FluidRAG/services/admin-ui/src/components/StatusBadge.vue"
    text = source.read_text()
    icons_block = re.search(r"const icons = \{(.*?)\}", text, re.S)
    if not icons_block:
        raise SystemExit("Could not parse icons map from StatusBadge.vue")
    icons = dict(re.findall(r"(\w+):\s*(\w+),", icons_block.group(1)))
    variants = dict(re.findall(r"case '([\w-]+)':\s*return '([\w-]+)'", text))
    if not variants:
        raise SystemExit("Could not parse variant switch from StatusBadge.vue")

    badge_source = WORKSPACE / "FluidRAG/services/admin-ui/src/components/ui/badge/index.ts"
    badge_text = badge_source.read_text()
    variants_block = re.search(r"variants:\s*\{(.*?)\}\s*,\s*defaultVariants", badge_text, re.S)
    if not variants_block:
        raise SystemExit("Could not parse badgeVariants from badge/index.ts")
    defined_variants = set(re.findall(r"^\s*([\w-]+):", variants_block.group(1), re.M))
    return icons, variants, defined_variants


def render_badge(status: str, label: str, icon: str, variant: str | None, defined_variants: set[str]) -> str:
    svg_path = ICON_PATHS.get(icon)
    if not svg_path:
        raise SystemExit(f"Missing SVG path for StatusBadge icon {icon}")
    spin = ' class="spin"' if status == "pending" else ""
    if variant in defined_variants:
        variant_class = f" badge-{variant}"
    elif variant in {"success", "info"}:
        # Not defined in badgeVariants: base Badge classes only, represented by outline.
        variant_class = " badge-outline"
    else:
        variant_class = " badge-outline" if variant == "outline" else ""
    return (
        f'        <span class="badge badge-sm{variant_class}" style="gap:0.375rem;">\n'
        f'          <svg{spin} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{svg_path}</svg>\n'
        f'          <span style="text-transform:capitalize;">{html.escape(label)}</span>\n'
        "        </span>"
    )


def generate_admin_specimen(specimen: str) -> str:
    icons, variants, defined_variants = parse_status_badge()
    statuses = [
        ("healthy", "Healthy"),
        ("unhealthy", "Unhealthy"),
        ("error", "Error"),
        ("warning", "Warning"),
        ("pending", "Pending"),
        ("info", "Info"),
        ("custom", "Custom status"),
    ]
    rows: list[str] = []
    current: list[str] = []
    for status, label in statuses:
        variant = variants.get(status, "outline")
        icon = icons.get(status, "Info")
        current.append(render_badge(status, label, icon, variant, defined_variants))
        if len(current) == 5:
            rows.append("      <div class=\"row\">\n" + "\n".join(current) + "\n      </div>")
            current = []
    if current:
        rows.append("      <div class=\"row\">\n" + "\n".join(current) + "\n      </div>")
    block = "\n".join(rows)

    pattern = re.compile(
        r'(<section id="status">.*?<div class="stack">\n)(.*?)(\n    </div>\n    <div class="anno-block">)',
        re.S,
    )
    specimen, count = pattern.subn(lambda m: m.group(1) + block + m.group(3), specimen, count=1)
    if count != 1:
        raise SystemExit("Could not locate StatusBadge stack in admin specimen")
    return specimen


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="update specimens in place")
    args = parser.parse_args()

    targets = [
        (ROOT / "fluidchat/design-system.html", generate_fluidchat_specimen),
        (ROOT / "fluidrag-admin-ui/design-system.html", generate_admin_specimen),
    ]
    drift = False
    for path, transform in targets:
        current = path.read_text()
        updated = transform(current)
        if current != updated:
            drift = True
            if args.write:
                path.write_text(updated)
                print(f"updated {path.relative_to(ROOT)}")
            else:
                print(f"DRIFT {path.relative_to(ROOT)}: run python3 scripts/sync_specimens.py --write")
    if drift and not args.write:
        return 1
    if not drift:
        print("Specimen generated sections match source.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
