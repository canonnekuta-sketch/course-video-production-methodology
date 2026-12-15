import importlib.util
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("renderer", ROOT / "scripts" / "ffmpeg_single_take_renderer.py")
RENDERER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(RENDERER)


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


class FfmpegRendererTests(unittest.TestCase):
    def test_video_filter_inserts_hold(self):
        graph = RENDERER.video_filter(10.0, [{"type": "hold_frame", "source_time": 4.0, "duration": 2.5}])
        self.assertIn("trim=start=0.000000:end=4.000000", graph)
        self.assertIn("tpad=stop_mode=clone:stop_duration=2.500000", graph)
        self.assertIn("concat=n=2", graph)

    def test_plan_uses_measured_turn_audio(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "recording/take.mp4"
            source.parent.mkdir(parents=True)
            source.write_bytes(b"video")
            audio = root / "audio/turns/turn-01.wav"
            audio.parent.mkdir(parents=True)
            audio.write_bytes(b"audio")
            write_json(root / "build/render-manifest.json", {
                "media": [{"id": "take", "path": "recording/take.mp4", "duration_seconds": 10}],
                "output": "final/tutorial.mp4",
                "delivery": {},
            })
            write_json(root / "build/timeline.json", {
                "duration_seconds": 11.0,
                "entries": [{"turn_id": "turn-01", "timeline_start": 1.0, "timeline_end": 4.0}],
                "media_edits": [{"type": "hold_frame", "source_time": 4.0, "duration": 1.0}],
            })
            write_json(root / "audio/tts-manifest.json", {
                "segments": [{"id": "turn-01", "actual_duration_seconds": 3.0, "audio_path": "audio/turns/turn-01.wav"}],
            })
            with mock.patch.object(RENDERER, "probe_media", return_value={
                "format_duration": 10.0,
                "streams": [{"codec_type": "video", "duration": "10.0"}],
            }):
                plan = RENDERER.build_plan(root)
            command = " ".join(plan["command"])
            self.assertIn("adelay=1000|1000", command)
            self.assertEqual(1, plan["audio_segments"])

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "ffmpeg tools unavailable")
    def test_synthetic_render_has_expected_streams_and_duration(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "recording/take.mp4"
            source.parent.mkdir(parents=True)
            subprocess.run([
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-f", "lavfi", "-i", "color=c=black:s=320x240:r=25:d=4",
                "-c:v", "mpeg4", str(source),
            ], check=True)
            audio = root / "audio/turns/turn-01.wav"
            audio.parent.mkdir(parents=True)
            subprocess.run([
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=44100:duration=0.5",
                "-ac", "2", str(audio),
            ], check=True)
            write_json(root / "build/render-manifest.json", {
                "media": [{"id": "take", "path": "recording/take.mp4", "duration_seconds": 4}],
                "output": "final/tutorial.mp4",
                "delivery": {"pixel_format": "yuv420p", "preset": "ultrafast"},
            })
            write_json(root / "build/timeline.json", {
                "duration_seconds": 4.5,
                "entries": [{"turn_id": "turn-01", "timeline_start": 0.2, "timeline_end": 0.7}],
                "media_edits": [{"type": "hold_frame", "source_time": 1.0, "duration": 0.5}],
            })
            write_json(root / "audio/tts-manifest.json", {
                "segments": [{"id": "turn-01", "actual_duration_seconds": 0.5, "audio_path": "audio/turns/turn-01.wav"}],
            })
            plan = RENDERER.build_plan(root)
            Path(plan["output"]).parent.mkdir(parents=True)
            subprocess.run(plan["command"], check=True, capture_output=True)
            report = RENDERER.validate_output(Path(plan["output"]), 4.5)
            self.assertTrue(report["approved"])
            self.assertEqual({"audio", "video"}, {stream["codec_type"] for stream in report["streams"]})

    def test_handcrafted_large_hold_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "recording/take.mp4"
            source.parent.mkdir(parents=True)
            source.write_bytes(b"video")
            audio = root / "audio/turns/turn-01.wav"
            audio.parent.mkdir(parents=True)
            audio.write_bytes(b"audio")
            write_json(root / "build/render-manifest.json", {
                "media": [{"id": "take", "path": "recording/take.mp4", "duration_seconds": 100}],
                "output": "final/tutorial.mp4", "delivery": {},
            })
            write_json(root / "build/timeline.json", {
                "duration_seconds": 113,
                "entries": [{"turn_id": "turn-01", "timeline_start": 1, "timeline_end": 4}],
                "media_edits": [{"type": "hold_frame", "source_time": 4, "duration": 13}],
            })
            write_json(root / "audio/tts-manifest.json", {
                "segments": [{"id": "turn-01", "actual_duration_seconds": 3, "audio_path": "audio/turns/turn-01.wav"}],
            })
            with mock.patch.object(RENDERER, "probe_media", return_value={
                "format_duration": 100.0,
                "streams": [{"codec_type": "video", "duration": "100.0"}],
            }):
                with self.assertRaisesRegex(RENDERER.RenderError, "non-waivable"):
                    RENDERER.build_plan(root)


if __name__ == "__main__":
    unittest.main()
