# MAST crosswalk to operational reliability contracts

MAST remains a useful failure vocabulary. This crosswalk separates the vocabulary from the measurement instrument: a taxonomy label tells us what kind of failure we are discussing; an operational contract tells us how to detect it.

| MAST mode | Operational family | First objective signal | Current status |
|---|---|---|---|
| FM-1.5 Unaware of Termination Conditions | termination | valid terminal state followed by unnecessary continuation | implemented in termination protocol |
| FM-3.1 Premature Termination | termination | declared completion before terminal contract is satisfied | implemented as paired metric |
| FM-3.2 Weak Verification | verification | claimed check lacks required evidence or is incomplete | planned |
| FM-3.3 No or Incorrect Verification | verification | verification event absent, invalid, or contradicted by executable result | planned |
| FM-2.6 Action–Reasoning Mismatch | action consistency | stated plan/precondition disagrees with actual action or result | planned |
| FM-1.x Specification/System Design | contract design | missing or contradictory task/role constraint | human or structured contract audit |
| FM-2.x Inter-Agent Misalignment | coordination/state | handoff, ownership, or shared-state invariant violated | planned |

## Three coordinates for each failure episode

The long-term research representation is:

```text
<origin phase P, affected resource/state R, horizon dynamic H,
 first violation step, detection step, recovery result, final manifestation>
```

This keeps the survey's phase/resource/dynamics framing connected to executable evaluation. For example, a premature stop may originate in planning, live in task state, evade verification, and manifest at termination.

## Important boundary

Not every MAST mode can be measured by a deterministic oracle. The protocol should remain explicit about which modes are objectively scored, which require a human anchor, and which are currently reported by an LLM judge only.
