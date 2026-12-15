import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("compile_tutorial", ROOT / "scripts" / "compile_tutorial.py")
COMPILER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(COMPILER)


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


class CompileTutorialTests(unittest.TestCase):
    def project(self, root, actual=None, anchor_start=2.0, anchor_end=12.0, media_duration=13.0):
        write_json(root / "recording/take.session.json", {
            "media": {"id": "take", "path": "recording/take.mp4", "duration_seconds": media_duration, "editable": True}
        })
        write_json(root / "spec/voice.json", {
            "voice_role": "experienced teacher", "target_wpm": 150, "pronunciations": {}
        })
        turn = {
            "id": "turn-01",
            "beat_ids": ["beat-01"],
            "anchor": {"media_id": "take", "start": anchor_start, "end": anchor_end},
            "text": "A page keeps the response bounded while preserving the total number of matching products for the client.",
            "screen_actions": [],
        }
        if actual is not None:
            turn["actual_duration_seconds"] = actual
        write_json(root / "teaching/narration.json", {"teacher_turns": [turn]})
        (root / "teaching/master-script.txt").write_text(turn["text"] + "\n", encoding="utf-8")

    def test_compile_estimated_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.project(root)
            result = COMPILER.compile_project(root)
            self.assertEqual(1, result["turns"])
            manifest = json.loads((root / "audio/tts-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual("estimated", manifest["segments"][0]["duration_source"])

    def test_require_measured(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.project(root)
            with self.assertRaises(COMPILER.CompileError):
                COMPILER.compile_project(root, require_measured=True)

    def test_measured_overrun_creates_hold(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.project(root, actual=14, anchor_start=1, anchor_end=7, media_duration=60)
            narration = json.loads((root / "teaching/narration.json").read_text(encoding="utf-8"))
            narration["teacher_turns"].append({
                "id": "turn-02",
                "beat_ids": ["beat-02"],
                "anchor": {"media_id": "take", "start": 11, "end": 60},
                "text": "With the idea established, we can follow the remaining implementation and keep connecting each visible result to the bounded response contract.",
                "actual_duration_seconds": 49,
                "screen_actions": [],
            })
            write_json(root / "teaching/narration.json", narration)
            master = " ".join(turn["text"] for turn in narration["teacher_turns"])
            (root / "teaching/master-script.txt").write_text(master + "\n", encoding="utf-8")
            result = COMPILER.compile_project(root, require_measured=True)
            self.assertEqual(1, result["holds"])
            timeline = json.loads((root / "build/timeline.json").read_text(encoding="utf-8"))
            self.assertEqual("hold_frame", timeline["media_edits"][0]["type"])

    def test_large_hold_requires_rewrite_or_rerecord(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.project(root, actual=22, anchor_start=50, anchor_end=56, media_duration=60)
            with self.assertRaises(COMPILER.CompileError):
                COMPILER.compile_project(root, require_measured=True)

    def test_master_script_must_match_turns(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.project(root)
            (root / "teaching/master-script.txt").write_text("A different script.\n", encoding="utf-8")
            with self.assertRaisesRegex(COMPILER.CompileError, "master-script"):
                COMPILER.compile_project(root)

    def test_project_cannot_raise_hold_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.project(root)
            narration = json.loads((root / "teaching/narration.json").read_text(encoding="utf-8"))
            narration["max_auto_hold_seconds"] = 99
            write_json(root / "teaching/narration.json", narration)
            with self.assertRaisesRegex(COMPILER.CompileError, "hard limit"):
                COMPILER.compile_project(root)

    def test_unknown_silence_kind_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.project(root, actual=4, anchor_start=1, anchor_end=5, media_duration=18)
            narration = json.loads((root / "teaching/narration.json").read_text(encoding="utf-8"))
            second = {
                "id": "turn-02",
                "beat_ids": ["beat-02"],
                "anchor": {"media_id": "take", "start": 14, "end": 18},
                "text": "The second result closes the proof and connects the output to the original claim.",
                "actual_duration_seconds": 4,
                "screen_actions": [],
            }
            narration["teacher_turns"].append(second)
            narration["silence_bridges"] = [{
                "after_turn_id": "turn-01", "before_turn_id": "turn-02",
                "kind": "scripted-wait", "reason": "wait", "screen_evidence": "terminal",
            }]
            write_json(root / "teaching/narration.json", narration)
            master = " ".join(turn["text"] for turn in narration["teacher_turns"])
            (root / "teaching/master-script.txt").write_text(master + "\n", encoding="utf-8")
            with self.assertRaisesRegex(COMPILER.CompileError, "unsupported kind"):
                COMPILER.compile_project(root, require_measured=True)

    def test_silence_above_twenty_seconds_cannot_be_waived(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.project(root, actual=4, anchor_start=1, anchor_end=5, media_duration=34)
            narration = json.loads((root / "teaching/narration.json").read_text(encoding="utf-8"))
            second = {
                "id": "turn-02",
                "beat_ids": ["beat-02"],
                "anchor": {"media_id": "take", "start": 30, "end": 34},
                "text": "The second result closes the proof and connects the output to the original claim.",
                "actual_duration_seconds": 4,
                "screen_actions": [],
            }
            narration["teacher_turns"].append(second)
            narration["silence_bridges"] = [{
                "after_turn_id": "turn-01", "before_turn_id": "turn-02",
                "kind": "observation", "reason": "inspect output", "screen_evidence": "terminal",
            }]
            write_json(root / "teaching/narration.json", narration)
            master = " ".join(turn["text"] for turn in narration["teacher_turns"])
            (root / "teaching/master-script.txt").write_text(master + "\n", encoding="utf-8")
            with self.assertRaisesRegex(COMPILER.CompileError, "non-waivable maximum"):
                COMPILER.compile_project(root, require_measured=True)


if __name__ == "__main__":
    unittest.main()
