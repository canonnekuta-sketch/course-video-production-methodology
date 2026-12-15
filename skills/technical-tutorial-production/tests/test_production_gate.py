import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("production_gate", ROOT / "scripts" / "production_gate.py")
GATE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(GATE)


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


class ProductionGateTests(unittest.TestCase):
    def lesson_artifacts(self, root):
        write_json(root / "spec/lesson.json", {
            "course_outcome": "Build Spring APIs",
            "segment_outcome": "Return a bounded page",
            "learner": {"known": [], "teaching_now": ["pagination"], "do_not_assume": []},
            "claim": "A list endpoint returns Page<ProductResponse>",
            "proofs": [{"expected": 200}],
            "technical_truth": ["source code"],
        })
        write_json(root / "spec/environment.json", {
            "profile_id": "test",
            "repository_owner": {"host": "local"},
            "camera": {"resolution": "1280x720"},
            "capture": {"adapter": "test"},
            "renderer": {"adapter": "test"},
        })
        write_json(root / "spec/voice.json", {
            "voice_role": "teacher", "target_wpm": 150, "audio_format": "wav", "pronunciations": {}
        })

    def test_stage_order_and_hash_drift(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            GATE.init_project(root)
            with self.assertRaises(GATE.GateError):
                GATE.pass_stage(root, "rehearsal")
            self.lesson_artifacts(root)
            GATE.pass_stage(root, "lesson_spec")
            self.assertEqual([], GATE.check_state(root))
            lesson = json.loads((root / "spec/lesson.json").read_text(encoding="utf-8"))
            lesson["claim"] = "Changed after approval"
            write_json(root / "spec/lesson.json", lesson)
            self.assertIn("approved artifacts changed", " ".join(GATE.check_state(root)))

    def test_invalidate_resets_downstream(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            GATE.init_project(root)
            self.lesson_artifacts(root)
            GATE.pass_stage(root, "lesson_spec")
            write_json(root / "rehearsal/rehearsal.json", {
                "before_state": "list", "after_state": "page", "commands": ["compile"], "observed_results": ["success"]
            })
            GATE.pass_stage(root, "rehearsal")
            GATE.invalidate(root, "lesson_spec")
            state = GATE.load_state(root)
            self.assertEqual("pending", state["gates"]["lesson_spec"]["status"])
            self.assertEqual("pending", state["gates"]["rehearsal"]["status"])

    def test_master_script_must_match_narration(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "teaching").mkdir(parents=True)
            (root / "teaching/master-script.txt").write_text("Approved words.\n", encoding="utf-8")
            with self.assertRaisesRegex(GATE.GateError, "exactly"):
                GATE.validate_master_script(root, [{"text": "Changed words."}])

    def test_audit_report_allows_empty_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "recording-audit.json"
            write_json(path, {
                "approved": True,
                "errors": [],
                "warnings": [],
                "metrics": {"proof_event_count": 3},
            })
            audit = GATE.assert_audit_report(path)
            self.assertEqual([], audit["errors"])
            self.assertEqual([], audit["warnings"])

    def test_timeline_hold_limits_are_non_waivable(self):
        timeline = {
            "source_duration_seconds": 100,
            "duration_seconds": 113,
            "media_edits": [{"type": "hold_frame", "media_id": "take", "source_time": 20, "duration": 13}],
        }
        with self.assertRaisesRegex(GATE.GateError, "hard limit"):
            GATE.validate_timeline_limits(timeline)


if __name__ == "__main__":
    unittest.main()
