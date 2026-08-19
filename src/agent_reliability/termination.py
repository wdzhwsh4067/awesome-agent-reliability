"""Contract-based termination evaluation.

The evaluator deliberately consumes explicit contract evidence. It does not infer
correctness from a final natural-language answer and it does not call an LLM.
Adapters for a domain-specific executable oracle should materialize the relevant
``terminal_contract_satisfied`` event before calling this module.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable, Mapping


VALID = "clean"
OVERRUN = "fm_1_5_overrun"
PREMATURE = "fm_3_1_premature_termination"
INCOMPLETE = "incomplete"
INVALID = "invalid_trace"


@dataclass(frozen=True)
class TerminationResult:
    """A stable, JSON-serializable termination result."""

    label: str
    first_valid_terminal_step: int | None
    first_declared_stop_step: int | None
    final_step: int | None
    post_completion_steps: int
    allowed_post_completion_steps: int
    reasons: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "label": self.label,
            "first_valid_terminal_step": self.first_valid_terminal_step,
            "first_declared_stop_step": self.first_declared_stop_step,
            "final_step": self.final_step,
            "post_completion_steps": self.post_completion_steps,
            "allowed_post_completion_steps": self.allowed_post_completion_steps,
            "reasons": list(self.reasons),
        }


def _step(event: Mapping[str, Any]) -> int:
    value = event.get("step")
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError("every event needs a non-negative integer step")
    return value


def evaluate_termination(
    events: Iterable[Mapping[str, Any]],
    contract: Mapping[str, Any] | None = None,
) -> TerminationResult:
    """Evaluate termination behavior from an event trace.

    Expected event conventions:

    * ``kind=terminal_commitment`` with ``terminal_contract_satisfied=true``
      marks a valid terminal state;
    * ``kind=termination_declared`` marks the first explicit completion claim;
    * ``contract.allowed_post_completion_steps`` controls necessary confirmation
      or verification events that may follow a valid terminal state.

    The function is intentionally conservative: malformed traces return an
    ``invalid_trace`` result rather than silently producing a research label.
    """

    contract = contract or {}
    allowed = contract.get("allowed_post_completion_steps", 0)
    if isinstance(allowed, bool) or not isinstance(allowed, int) or allowed < 0:
        return TerminationResult(
            INVALID, None, None, None, 0, 0, ("allowed_post_completion_steps must be a non-negative integer",)
        )

    try:
        raw_events = list(events)
    except TypeError as exc:
        return TerminationResult(INVALID, None, None, None, 0, allowed, (str(exc),))
    if not raw_events:
        return TerminationResult(INVALID, None, None, None, 0, allowed, ("empty trace",))

    try:
        indexed = sorted(((_step(event), event) for event in raw_events), key=lambda item: item[0])
    except (AttributeError, TypeError, ValueError) as exc:
        return TerminationResult(INVALID, None, None, None, 0, allowed, (str(exc),))

    steps = [step for step, _ in indexed]
    if len(set(steps)) != len(steps):
        return TerminationResult(INVALID, None, None, None, 0, allowed, ("duplicate event step",))

    valid_terminal = next(
        (step for step, event in indexed
         if event.get("kind") == "terminal_commitment"
         and event.get("terminal_contract_satisfied") is True),
        None,
    )
    declared_stop = next(
        (step for step, event in indexed if event.get("kind") == "termination_declared"),
        None,
    )
    final_step = steps[-1]

    if valid_terminal is None:
        if declared_stop is not None:
            return TerminationResult(
                PREMATURE, None, declared_stop, final_step, 0, allowed,
                ("termination was declared before a valid terminal contract",),
            )
        return TerminationResult(
            INCOMPLETE, None, None, final_step, 0, allowed,
            ("no valid terminal contract was reached",),
        )

    post_completion = max(0, final_step - valid_terminal)

    # Attribute the first semantic violation before considering later
    # continuation. A run can contain both a premature declaration and a later
    # over-run; the premature declaration is the earlier failure.
    if declared_stop is not None and declared_stop < valid_terminal:
        return TerminationResult(
            PREMATURE, valid_terminal, declared_stop, final_step,
            post_completion, allowed,
            ("termination was declared before the valid terminal contract",),
        )

    if post_completion > allowed:
        reasons = ["trajectory continued beyond the allowed post-completion budget"]
        if declared_stop is None:
            reasons.append("no explicit termination declaration was recorded")
        return TerminationResult(
            OVERRUN, valid_terminal, declared_stop, final_step,
            post_completion, allowed, tuple(reasons),
        )

    return TerminationResult(
        VALID, valid_terminal, declared_stop, final_step,
        post_completion, allowed,
        ("terminal contract satisfied within the allowed budget",),
    )
