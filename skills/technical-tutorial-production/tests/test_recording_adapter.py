import importlib.util
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


AUDIT = load_module("recording_audit", "recording_audit.py")
IMPORTER = load_module("import_recording_host_recording", "import_recording_host_recording.py")

LESSON = {"segment_outcome": "Return one page", "learner": {"known": ["HTTP"]}}
SESSION = {"started_at": "2026-09-02T10:00:00Z", "duration_seconds": 5.0}


class RecordingAdapterTests(unittest.TestCase):
    def test_normalizes_legacy_lesson_and_events(self):
        lesson = {
            "course_mission": "Build an API",
            "module_mission": "Bound list endpoints",
            "segment_outcome": "Return one page",
            "learner": {"known": ["HTTP"], "teaching_now": ["Page"], "do_not_assume": []},
            "on_camera_proofs": ["page zero and one"],
            "claim_code": "Page<Product> list(Pageable pageable)",
        }
        normalized = IMPORTER.normalize_lesson(lesson)
        self.assertEqual("Build an API", normalized["course_outcome"])
        self.assertEqual("Return one page", normalized["claim"])
        self.assertEqual("Page<Product> list(Pageable pageable)", normalized["claim_bearing_code"])

        events, notes = IMPORTER.normalize_events(
            [
                {"start": 1.0, "type": "code_edit", "purpose": "change contract", "after": "Page list", "concepts": "Page,Pageable"},
                {"start": 3.0, "type": "hold", "purpose": "read code", "hold_seconds": 2},
            ],
            8.0,
        )
        self.assertEqual("event-001", events[0]["id"])
        self.assertEqual(["Page", "Pageable"], events[0]["concepts"])
        self.assertEqual(3.0, events[0]["end"])
        self.assertEqual(["Page list"], events[0]["visible_evidence"])
        self.assertEqual(2, events[1]["duration"])
        self.assertEqual(1, len(notes))

    def test_audit_rejects_status_only_for_rich_claim(self):
        events = [
            {
                "id": "event-001",
                "start": 1.0,
                "end": 2.0,
                "type": "terminal_test",
                "purpose": "prove page shape",
                "state": "active",
                "visible_evidence": ["HTTP 200"],
                "expected": "200, content length 2, totalElements at least 3, size 2, number 0",
                "observed": "HTTP 200",
            }
        ]
        report = AUDIT.audit(LESSON, SESSION, events, 5.0)
        self.assertFalse(report["approved"])
        self.assertIn("under_observed_proof", {item["code"] for item in report["errors"]})

    def test_audit_accepts_structured_passed_proof(self):
        events = [
            {
                "id": "event-001",
                "start": 1.0,
                "end": 2.0,
                "type": "terminal_test",
                "purpose": "prove page shape",
                "state": "active",
                "visible_evidence": ["number 0", "size 2"],
                "expected": {"number": 0, "size": 2},
                "observed": {"number": 0, "size": 2},
                "assertions": [
                    {"field": "number", "expected": 0, "observed": 0, "passed": True},
                    {"field": "size", "expected": 2, "observed": 2, "passed": True},
                ],
                "proof_status": "pass",
            }
        ]
        report = AUDIT.audit(LESSON, SESSION, events, 5.0)
        self.assertTrue(report["approved"])
        self.assertEqual(1, report["metrics"]["structured_passed_proof_count"])


if __name__ == "__main__":
    unittest.main()
