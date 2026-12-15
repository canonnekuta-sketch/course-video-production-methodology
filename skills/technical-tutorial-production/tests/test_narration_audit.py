import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("narration_audit", ROOT / "scripts" / "narration_audit.py")
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(AUDIT)


class NarrationAuditTests(unittest.TestCase):
    def test_staccato_script_is_flagged(self):
        data = {"teacher_turns": [{
            "id": "turn-01",
            "text": "Maven compiles the signature. The types exist. That proves structure. It does not prove behavior.",
            "actual_duration_seconds": 4.2,
        }]}
        result = AUDIT.audit(data)
        self.assertTrue(any("short sentences" in warning or "short-sentence" in warning for warning in result["warnings"]))
        self.assertTrue(any("fast" in warning for warning in result["warnings"]))

    def test_connected_turn_avoids_staccato_warning(self):
        data = {"teacher_turns": [{
            "id": "turn-01",
            "text": "Before we test the endpoint, we need one structural checkpoint. A successful compile confirms that the new signature is valid Java and that the Spring Data types are available to this project. It still cannot tell us whether the endpoint returns the right slice, so we will verify that behavior over HTTP after the application starts.",
            "actual_duration_seconds": 23.0,
        }]}
        result = AUDIT.audit(data)
        self.assertFalse(any("staccato" in warning for warning in result["warnings"]))
        self.assertFalse(any("three or more short" in warning for warning in result["warnings"]))

    def test_production_limitation_is_not_learner_narration(self):
        data = {"teacher_turns": [{
            "id": "turn-01",
            "text": "This take did not record the body values, so they remain planned evidence rather than captured output.",
        }]}
        result = AUDIT.audit(data)
        self.assertFalse(result["approved"])
        self.assertTrue(any("production limitation" in error for error in result["errors"]))

    def test_dense_sentences_are_flagged(self):
        data = {"teacher_turns": [{
            "id": "turn-01",
            "text": "Because the repository receives the pageable object and applies it to the query while preserving all of the page metadata that clients need for navigation, the response can remain bounded even when the underlying catalog grows dramatically over time.",
        }]}
        result = AUDIT.audit(data)
        self.assertTrue(any("dense" in warning or "longer than 40" in warning for warning in result["warnings"]))

    def test_thirty_second_silence_cannot_be_justified(self):
        plan = {"gaps": [{
            "start": 10, "end": 40.6, "duration": 30.6, "kind": "observation",
        }]}
        errors, _, _ = AUDIT.validate_silence_policy(
            [{"start": 10, "end": 40.6, "duration": 30.6}], 60, plan,
        )
        self.assertTrue(any("cannot be waived" in error for error in errors))
        self.assertTrue(any("non-waivable" in error for error in errors))

    def test_renamed_silence_kind_is_rejected(self):
        plan = {"gaps": [{
            "start": 10, "end": 20, "duration": 10, "kind": "scripted-wait",
        }]}
        errors, _, _ = AUDIT.validate_silence_policy([], 40, plan)
        self.assertTrue(any("unsupported kind" in error for error in errors))

    def test_process_wait_above_twelve_seconds_is_rejected(self):
        plan = {"gaps": [{
            "start": 10, "end": 24, "duration": 14, "kind": "process-wait",
        }]}
        errors, _, _ = AUDIT.validate_silence_policy(
            [{"start": 10, "end": 24, "duration": 14}], 40, plan,
        )
        self.assertTrue(any("maximum is 12.0s" in error for error in errors))

    def test_planned_observation_gap_can_pass(self):
        plan = {"gaps": [{
            "start": 10, "end": 24, "duration": 14, "kind": "observation",
        }]}
        errors, _, metrics = AUDIT.validate_silence_policy(
            [{"start": 10, "end": 24, "duration": 14}], 40, plan,
        )
        self.assertEqual([], errors)
        self.assertEqual(0, metrics["unexplained_silence_events"])


if __name__ == "__main__":
    unittest.main()
