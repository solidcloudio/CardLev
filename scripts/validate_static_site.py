#!/usr/bin/env python3
"""Validate local links and deployable assets for the CardLev static site."""

from __future__ import annotations

import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[1]
PAGES = (ROOT / "index.html", ROOT / "docs.html")


class AssetReferenceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.references: list[str] = []
        self.template_depth = 0

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        if tag == "template":
            self.template_depth += 1
            return
        if self.template_depth:
            return
        for name, value in attrs:
            if name in {"href", "src", "poster"} and value and not value.startswith("#"):
                self.references.append(value)

    def handle_endtag(self, tag: str) -> None:
        if tag == "template" and self.template_depth:
            self.template_depth -= 1


def local_path(page: Path, reference: str) -> Path | None:
    parsed = urlsplit(reference)
    if parsed.scheme or parsed.netloc or reference.startswith(("mailto:", "data:")):
        return None

    relative = parsed.path.lstrip("/") if parsed.path.startswith("/") else parsed.path
    return (ROOT if parsed.path.startswith("/") else page.parent) / relative


def main() -> int:
    errors: list[str] = []

    for page in PAGES:
        if not page.is_file():
            errors.append(f"Missing page: {page.relative_to(ROOT)}")
            continue

        parser = AssetReferenceParser()
        parser.feed(page.read_text(encoding="utf-8"))
        for reference in parser.references:
            target = local_path(page, reference)
            if target is not None and not target.exists():
                errors.append(
                    f"{page.relative_to(ROOT)} references missing file: {reference}"
                )

    config_path = ROOT / "staticwebapp.config.json"
    try:
        json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        errors.append(f"Invalid staticwebapp.config.json: {error}")

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
        return 1

    print("Validated CardLev pages, local assets, and Static Web Apps configuration.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
