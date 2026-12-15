import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("fish_tts_adapter", ROOT / "scripts" / "fish_tts_adapter.py")
ADAPTER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(ADAPTER)


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


class FishTtsAdapterTests(unittest.TestCase):
    def test_measure_updates_manifest_and_narration(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_json(root / "audio/tts-manifest.json", {
                "voice": {},
                "segments": [{"id": "turn-01", "text": "A bounded response.", "audio_path": "audio/turns/turn-01.wav"}],
            })
            write_json(root / "teaching/narration.json", {
                "teacher_turns": [{"id": "turn-01", "text": "A bounded response."}],
            })
            audio = root / "audio/turns/turn-01.wav"
            audio.parent.mkdir(parents=True, exist_ok=True)
            audio.write_bytes(b"0" * 1000)
            with patch.object(ADAPTER, "audio_duration", return_value=3.25):
                result = ADAPTER.measure_existing(root)
            self.assertEqual(3.25, result["turn-01"]["actual_duration_seconds"])
            narration = json.loads((root / "teaching/narration.json").read_text())
            self.assertEqual(3.25, narration["teacher_turns"][0]["actual_duration_seconds"])

    def test_provider_call_requires_explicit_confirmation(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ADAPTER.AdapterError):
                ADAPTER.synthesize(Path(tmp), confirm_provider_call=False)


if __name__ == "__main__":
    unittest.main()
