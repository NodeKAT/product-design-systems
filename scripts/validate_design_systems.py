#!/usr/bin/env python3
"""Validate design-system token snapshots and frontmatter.

Checks:
- DESIGN.md frontmatter is valid YAML with resolvable token references.
- Frontmatter color values are valid CSS colors.
- tokens.json theme color maps and `color` fields are valid color values or
  `var(--token)` references.
- No `#brand-*` pseudo-colors leak into token values.
- Component radius values exist in the UI's declared radius scale.
- `radii.usage` buckets do not assign conflicting radii to the same component.
- nodekatai-site symlinks resolve when the sibling repo is present.

Requires PyYAML (`python3 -m pip install pyyaml`).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError as exc:  # pragma: no cover - environment guard
    raise SystemExit("PyYAML is required: python3 -m pip install pyyaml") from exc

ROOT = Path(__file__).resolve().parent.parent
UIS = ["nodekatai-site", "docs", "fluidrag-admin-ui", "fluidchat"]

HEX = r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})"
CSS_COLOR = (
    rf"(?:{HEX}"
    r"|rgba?\([^)]*\)"
    r"|hsla?\([^)]*\)"
    r"|oklch\([^)]*\)"
    r"|oklab\([^)]*\)"
    r"|color\([^)]*\)"
    r"|transparent|currentColor"
    r"|var\(--[A-Za-z0-9_-]+\))"
)
COLOR_RE = re.compile(rf"^{CSS_COLOR}$")
# Admin frontmatter stores a source HSL and its derived hex: `hsl(...) · #hex`.
PAIR_RE = re.compile(rf"^hsla?\([^)]*\)\s*·\s*(?:≈\s*)?{HEX}$")
# `var(--nk-bg) = #ffffff` annotations in tokens.json component notes.
ANNOTATED_COLOR_RE = re.compile(rf"^var\(--[A-Za-z0-9_-]+\)\s*=\s*{HEX}$")
ANNOTATED_PAIR_RE = re.compile(rf"^var\(--[A-Za-z0-9_-]+\)\s*=\s*{HEX}$")
BAD_HASH_RE = re.compile(r"#[A-Za-z][A-Za-z0-9_-]*")
HEX_ONLY_RE = re.compile(rf"^{HEX}$")
HSL_TRIPLET_RE = re.compile(r"^[\d.]+ \d+(?:\.\d+)?% \d+(?:\.\d+)?%$")
REF_RE = re.compile(r"\{(colors|typography|rounded|spacing|components)\.([A-Za-z0-9_+-]+)\}")


def fail(errors: list[str], path: Path, message: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def valid_color_value(value: object) -> bool:
    return isinstance(value, str) and bool(COLOR_RE.match(value.strip()))


def valid_frontmatter_color(value: object) -> bool:
    """Accept a CSS color, optionally followed by a source note in parentheses."""
    if not isinstance(value, str):
        return False
    stripped = value.strip()
    if COLOR_RE.match(stripped):
        return True
    if re.match(rf"^{CSS_COLOR}\s+\([^)]*\)$", stripped):
        return True
    # `hsl(...) · ≈ #hex (note)`
    if re.match(rf"^hsla?\([^)]*\)\s*·\s*(?:≈\s*)?{HEX}(?:\s+\([^)]*\))?$", stripped):
        return True
    return False


def parse_frontmatter(path: Path) -> dict:
    text = path.read_text()
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise ValueError("missing YAML frontmatter")
    data = yaml.safe_load(match.group(1))
    if not isinstance(data, dict):
        raise ValueError("frontmatter is not a mapping")
    return data


def collect_strings(node: object, path: str = "") -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    if isinstance(node, dict):
        for key, value in node.items():
            child = f"{path}.{key}" if path else str(key)
            found.extend(collect_strings(value, child))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            found.extend(collect_strings(value, f"{path}[{index}]"))
    elif isinstance(node, str):
        found.append((path, node))
    return found


def validate_frontmatter(ui: str, errors: list[str]) -> None:
    path = ROOT / ui / "DESIGN.md"
    try:
        fm = parse_frontmatter(path)
    except Exception as exc:
        fail(errors, path, f"invalid frontmatter: {exc}")
        return

    groups = {key: fm.get(key) for key in ("colors", "typography", "rounded", "spacing", "components")}

    colors = fm.get("colors") or {}
    if not isinstance(colors, dict):
        fail(errors, path, "frontmatter `colors` must be a mapping")
    else:
        for name, value in colors.items():
            if not valid_frontmatter_color(value):
                fail(errors, path, f"colors.{name} is not a valid CSS color: {value!r}")

    # Token references must resolve inside frontmatter.
    for key_path, value in collect_strings(fm):
        for group, token_name in REF_RE.findall(value):
            group_value = groups.get(group)
            if not isinstance(group_value, dict) or token_name not in group_value:
                fail(errors, path, f"{key_path} references missing token {{{group}.{token_name}}}")
        # Catch `#brand-*` or other non-hex hash tokens in any string.
        for bad in BAD_HASH_RE.findall(value):
            if not HEX_ONLY_RE.match(bad):
                fail(errors, path, f"{key_path} contains invalid color token {bad!r}")


def validate_tokens_json(ui: str, errors: list[str]) -> dict:
    path = ROOT / ui / "tokens.json"
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text())
    except Exception as exc:
        fail(errors, path, f"invalid JSON: {exc}")
        return {}

    themes = data.get("themes") or {}
    for theme_name, theme in themes.items():
        colors = theme.get("colors") if isinstance(theme, dict) else None
        if not isinstance(colors, dict):
            continue
        for token, value in colors.items():
            if isinstance(value, str):
                if not valid_color_value(value):
                    fail(errors, path, f"themes.{theme_name}.colors.{token} is not a valid color: {value!r}")
            elif isinstance(value, dict):
                # Admin shape: {value: "H S% L%", hsl: "hsl(...)", hex: "#..."}
                if "value" in value and not (
                    isinstance(value["value"], str) and HSL_TRIPLET_RE.match(value["value"].strip())
                ):
                    fail(errors, path, f"themes.{theme_name}.colors.{token}.value is not an HSL triplet: {value['value']!r}")
                if "hsl" in value and not (
                    isinstance(value["hsl"], str) and re.match(r"^hsla?\([^)]*\)$", value["hsl"].strip())
                ):
                    fail(errors, path, f"themes.{theme_name}.colors.{token}.hsl is invalid: {value['hsl']!r}")
                if "hex" in value and not (
                    isinstance(value["hex"], str) and HEX_ONLY_RE.match(value["hex"].strip())
                ):
                    fail(errors, path, f"themes.{theme_name}.colors.{token}.hex is invalid: {value['hex']!r}")
            else:
                fail(errors, path, f"themes.{theme_name}.colors.{token} has unsupported shape")

    # Every string under a `color` key must be a real color or a var() annotation.
    def walk(node: object, prefix: str = "") -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                child = f"{prefix}.{key}" if prefix else str(key)
                if key == "color" and isinstance(value, str):
                    stripped = value.strip()
                    if not (
                        COLOR_RE.match(stripped)
                        or ANNOTATED_COLOR_RE.match(stripped)
                        or ANNOTATED_PAIR_RE.match(stripped)
                    ):
                        fail(errors, path, f"{child} is not a valid color value: {value!r}")
                walk(value, child)
        elif isinstance(node, list):
            for index, value in enumerate(node):
                walk(value, f"{prefix}[{index}]")
        elif isinstance(node, str):
            for bad in BAD_HASH_RE.findall(node):
                if not HEX_ONLY_RE.match(bad):
                    fail(errors, path, f"{prefix} contains invalid color token {bad!r}")

    walk(data)
    validate_radii(ui, data, path, errors)
    return data


def declared_radius_values(data: dict) -> set[str]:
    values: set[str] = set()
    radii = data.get("radii")
    if not isinstance(radii, dict):
        return values
    source = radii.get("values") if isinstance(radii.get("values"), dict) else radii
    for key, value in source.items():
        if key in {"usage", "derived", "source", "tokens", "tailwindExtension", "effective", "baseVariable"}:
            continue
        if isinstance(value, str):
            match = re.match(r"^([\d.]+(?:rem|px)|9999px|999px|50%)$", value.strip())
            if match:
                values.add(value.strip())
    # Admin effective map includes annotated strings like "0.5rem (8px)".
    effective = radii.get("effective")
    if isinstance(effective, dict):
        for value in effective.values():
            if isinstance(value, str):
                values.add(value.strip())
                for part in re.findall(r"\b[\d.]+(?:rem|px)\b", value):
                    values.add(part)
    return values


def validate_radii(ui: str, data: dict, path: Path, errors: list[str]) -> None:
    declared = declared_radius_values(data)
    if declared:
        for key_path, value in collect_strings(data.get("components", {})):
            leaf = key_path.rsplit(".", 1)[-1]
            if leaf in {"radius", "pillRadius", "rounded", "borderRadius"} and value.strip():
                raw = value.strip()
                # Compare the first token; skip non-length notes.
                if re.match(r"^[\d.]+(?:rem|px)|^(?:999px|9999px|50%)", raw):
                    if raw not in declared:
                        fail(errors, path, f"components.{key_path} radius {raw!r} is not in declared radii scale")

    usage = (data.get("radii") or {}).get("usage")
    if isinstance(usage, dict):
        seen: dict[str, str] = {}
        for bucket, items in usage.items():
            if not isinstance(items, list):
                continue
            for item in items:
                if not isinstance(item, str):
                    continue
                label = re.sub(r"\b(border|outline|frame|background|bg|fill)\b", "", item.lower())
                label = re.sub(r"\s+", " ", label).strip()
                if not label:
                    continue
                if label in seen and seen[label] != bucket:
                    fail(errors, path, f"radii.usage assigns {item!r} to both {seen[label]!r} and {bucket!r}")
                else:
                    seen[label] = bucket


def validate_symlinks(errors: list[str]) -> None:
    site = ROOT.parent / "nodekatai-site"
    if not site.exists():
        return
    canonical = ROOT / "nodekatai-site"
    expected = [
        (site / "DESIGN.md", canonical / "DESIGN.md"),
        (site / "design-system.html", canonical / "design-system.html"),
        (site / ".impeccable" / "design-full.md", canonical / ".impeccable" / "design-full.md"),
        (site / ".impeccable" / "design.json", canonical / ".impeccable" / "design.json"),
    ]
    for link, target in expected:
        if not link.exists():
            fail(errors, link, f"missing symlink to {target.relative_to(ROOT.parent)}")
        elif link.resolve() != target.resolve():
            fail(errors, link, f"symlink resolves to {link.resolve()}, expected {target.resolve()}")


def main() -> int:
    errors: list[str] = []
    for ui in UIS:
        validate_frontmatter(ui, errors)
        validate_tokens_json(ui, errors)
    validate_symlinks(errors)
    if errors:
        print(f"{len(errors)} design-system validation error(s):", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1
    print(f"Validated {len(UIS)} design systems: colors, token references, radii, and site symlinks OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
