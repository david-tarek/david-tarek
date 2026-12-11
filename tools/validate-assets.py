#!/usr/bin/env python3
"""Validate the profile SVG assets and the asset references in README.md."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
README = ROOT / "README.md"
MAX_SVG_BYTES = 100 * 1024

errors: list[str] = []

svg_files = sorted(ASSETS.rglob("*.svg"))
for path in svg_files:
    rel = path.relative_to(ROOT)
    data = path.read_bytes()
    if len(data) > MAX_SVG_BYTES:
        errors.append(f"{rel}: {len(data)} bytes exceeds the {MAX_SVG_BYTES}-byte limit")
    try:
        ElementTree.fromstring(data)
    except ElementTree.ParseError as exc:
        errors.append(f"{rel}: invalid XML ({exc})")
        continue

    text = data.decode("utf-8", "replace").lower()
    for token in ("<script", "<foreignobject", 'href="http'):
        if token in text:
            errors.append(f"{rel}: contains forbidden {token!r}")

readme = README.read_text(encoding="utf-8")
references: list[tuple[str, str]] = []

for tag in re.findall(r"<img\b[^>]*>", readme, flags=re.IGNORECASE):
    src = re.search(r'src="([^"]+)"', tag, flags=re.IGNORECASE)
    alt = re.search(r'alt="([^"]*)"', tag, flags=re.IGNORECASE)
    if src:
        references.append((src.group(1), alt.group(1) if alt else ""))

for match in re.finditer(r"!\[([^\]]*)\]\(([^)]+)\)", readme):
    references.append((match.group(2), match.group(1)))

for src, alt in references:
    if src.startswith(("http://", "https://")):
        continue
    target = (ROOT / src).resolve()
    if not target.exists():
        errors.append(f"README.md: missing referenced asset {src}")
    if not alt.strip():
        errors.append(f"README.md: empty alt text for {src}")

for required in ("assets/banner.gif", "assets/banner-static.png"):
    if not (ROOT / required).exists():
        errors.append(f"README.md: required asset {required} is missing")

if errors:
    print("Asset validation failed:")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)

print(f"Validated {len(svg_files)} SVG files and {len(references)} README image references.")
