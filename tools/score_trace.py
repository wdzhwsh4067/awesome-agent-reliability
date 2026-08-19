#!/usr/bin/env python3
"""Score one ARP JSON trace without external dependencies."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agent_reliability import evaluate_termination  # noqa: E402


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python3 tools/score_trace.py <trace.json>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    trace = json.loads(path.read_text(encoding="utf-8"))
    result = evaluate_termination(trace.get("events", []), trace.get("contract", {}))
    print(json.dumps({"trace_id": trace.get("trace_id"), **result.to_dict()}, indent=2))
    return 0 if result.label != "invalid_trace" else 1


if __name__ == "__main__":
    raise SystemExit(main())
