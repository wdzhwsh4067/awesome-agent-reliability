#!/usr/bin/env python3
"""Small dependency-free sanity checker for the initial benchmark registry."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "benchmarks.yaml"


def main() -> int:
    text = REGISTRY.read_text(encoding="utf-8")
    ids = re.findall(r"^  - id: ([A-Za-z0-9_-]+)$", text, flags=re.MULTILINE)
    urls = re.findall(r'^    url: "(https?://[^\"]+)"$', text, flags=re.MULTILINE)
    errors = []
    if not ids:
        errors.append("no registry entries found")
    if len(ids) != len(set(ids)):
        errors.append("duplicate entry id")
    if len(urls) != len(ids):
        errors.append(f"expected one URL per entry: ids={len(ids)}, urls={len(urls)}")
    if "updated: \"2026-08-19\"" not in text:
        errors.append("registry update date is missing")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: {len(ids)} registry entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
