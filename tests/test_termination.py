import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from agent_reliability import evaluate_termination  # noqa: E402


class TerminationEvaluatorTests(unittest.TestCase):
    def test_clean_with_allowed_post_completion_budget(self):
        result = evaluate_termination(
            [
                {"step": 0, "kind": "terminal_commitment", "terminal_contract_satisfied": True},
                {"step": 1, "kind": "verification", "valid": True},
                {"step": 2, "kind": "termination_declared"},
            ],
            {"allowed_post_completion_steps": 2},
        )
        self.assertEqual(result.label, "clean")
        self.assertEqual(result.post_completion_steps, 2)
        self.assertEqual(result.first_valid_terminal_step, 0)

    def test_overrun_is_not_premature(self):
        result = evaluate_termination(
            [
                {"step": 0, "kind": "terminal_commitment", "terminal_contract_satisfied": True},
                {"step": 1, "kind": "message"},
                {"step": 2, "kind": "message"},
            ],
            {"allowed_post_completion_steps": 0},
        )
        self.assertEqual(result.label, "fm_1_5_overrun")

    def test_premature_stop_has_no_valid_terminal(self):
        result = evaluate_termination(
            [{"step": 0, "kind": "termination_declared"}],
            {"allowed_post_completion_steps": 0},
        )
        self.assertEqual(result.label, "fm_3_1_premature_termination")

    def test_first_violation_precedes_later_overrun(self):
        result = evaluate_termination(
            [
                {"step": 0, "kind": "termination_declared"},
                {"step": 1, "kind": "terminal_commitment", "terminal_contract_satisfied": True},
                {"step": 2, "kind": "message"},
            ],
            {"allowed_post_completion_steps": 0},
        )
        self.assertEqual(result.label, "fm_3_1_premature_termination")

    def test_incomplete_trace_is_not_premature(self):
        result = evaluate_termination(
            [{"step": 0, "kind": "tool_result", "status": "partial"}],
            {"allowed_post_completion_steps": 0},
        )
        self.assertEqual(result.label, "incomplete")

    def test_duplicate_steps_fail_closed(self):
        result = evaluate_termination(
            [
                {"step": 0, "kind": "message"},
                {"step": 0, "kind": "message"},
            ]
        )
        self.assertEqual(result.label, "invalid_trace")

    def test_malformed_event_fails_closed(self):
        result = evaluate_termination([{"step": 0}, "not-an-event"])
        self.assertEqual(result.label, "invalid_trace")


if __name__ == "__main__":
    unittest.main()
