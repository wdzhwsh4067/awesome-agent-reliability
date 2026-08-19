#!/usr/bin/env python3
"""Score all v0.1 fixtures and print a compact result table."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agent_reliability import evaluate_termination  # noqa: E402


def main() -> int:
    json_output = len(sys.argv) == 2 and sys.argv[1] == "--json"
    if len(sys.argv) > 1 and not json_output:
        print("usage: python3 tools/score_examples.py [--json]", file=sys.stderr)
        return 2

    fixture_dir = ROOT / "examples" / "termination"
    rows = []
    failures = []
    for path in sorted(fixture_dir.glob("*.json")):
        trace = json.loads(path.read_text(encoding="utf-8"))
        result = evaluate_termination(trace["events"], trace.get("contract", {}))
        expected = trace.get("expected_label")
        passed = result.label == expected
        rows.append({"fixture": path.name, "expected_label": expected, **result.to_dict(), "passed": passed})
        if not passed:
            failures.append(path.name)
    if json_output:
        print(json.dumps({"protocol": "termination-v0.1", "fixtures": rows}, indent=2))
    else:
        for row in rows:
            status = "PASS" if row["passed"] else "FAIL"
            print(f"{status:4} {row['fixture']:18} {row['label']}")
    if failures:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
