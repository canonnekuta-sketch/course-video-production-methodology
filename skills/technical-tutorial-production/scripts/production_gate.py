#!/usr/bin/env python3
"""Deterministic stage gates for a portable technical tutorial project."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


STAGES: list[tuple[str, tuple[str, ...]]] = [
    ("lesson_spec", ("spec/lesson.json", "spec/environment.json", "spec/voice.json")),
    ("rehearsal", ("rehearsal/rehearsal.json",)),
    ("recording_plan", ("recording/recording-plan.json",)),
    ("recorded_take", ("recording/take.session.json", "recording/take.events.jsonl", "recording/take.mp4", "recording/recording-audit.json")),
    ("teaching_plan", ("teaching/beats.json",)),
    ("discourse_plan", ("teaching/discourse.json",)),
    ("narration", ("teaching/master-script.txt", "teaching/narration.json", "teaching/narration-audit.json", "teaching/pre-render-critic.json")),
    ("timed_audio", ("audio/tts-manifest.json", "audio/duration-report.json", "build/timeline.json", "build/silence-plan.json", "audio/turns")),
    ("render", ("final/tutorial.mp4", "final/render-report.json")),
    ("final_critic", ("final/final-narration-audit.json", "final/final-critic.json")),
]
STAGE_INDEX = {name: index for index, (name, _) in enumerate(STAGES)}
DIRECTORIES = (
    "spec", "rehearsal", "recording", "teaching", "audio/turns", "build", "final"
)
MAX_AUTOMATIC_HOLD_SECONDS = 12.0
MAX_TOTAL_HOLD_RATIO = 0.15
DURATION_TOLERANCE_SECONDS = 0.25


class GateError(Exception):
    pass


def state_path(root: Path) -> Path:
    return root / "production-state.json"


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise GateError(f"Missing artifact: {path}") from exc
    except json.JSONDecodeError as exc:
        raise GateError(f"Invalid JSON in {path}: line {exc.lineno}: {exc.msg}") from exc


def load_state(root: Path) -> dict[str, Any]:
    data = load_json(state_path(root))
    if not isinstance(data, dict) or data.get("schema_version") != "2.0":
        raise GateError("production-state.json must use schema_version 2.0")
    return data


def write_state(root: Path, state: dict[str, Any]) -> None:
    state_path(root).write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def hash_artifact(path: Path) -> dict[str, Any]:
    if path.is_dir():
        files = sorted(item for item in path.rglob("*") if item.is_file())
        if not files:
            raise GateError(f"Artifact directory is empty: {path}")
        combined = hashlib.sha256()
        for item in files:
            combined.update(str(item.relative_to(path)).encode("utf-8"))
            combined.update(sha256_file(item).encode("ascii"))
        return {"kind": "directory", "sha256": combined.hexdigest(), "file_count": len(files)}
    if not path.exists() or path.stat().st_size == 0:
        raise GateError(f"Artifact is missing or empty: {path}")
    return {"kind": "file", "sha256": sha256_file(path), "size_bytes": path.stat().st_size}


def assert_object(path: Path, required: tuple[str, ...] = ()) -> dict[str, Any]:
    value = load_json(path)
    if not isinstance(value, dict):
        raise GateError(f"Expected a JSON object: {path}")
    for key in required:
        if key not in value or value[key] in (None, "", []):
            raise GateError(f"{path} requires {key}")
    return value


def assert_audit_report(path: Path) -> dict[str, Any]:
    """Approved audits keep errors/warnings as lists, including empty."""
    value = assert_object(path, ("approved", "metrics"))
    for key in ("errors", "warnings"):
        if key not in value or not isinstance(value[key], list):
            raise GateError(f"{path} requires {key} to be a list")
    return value


def validate_events(path: Path) -> None:
    count = 0
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError as exc:
            raise GateError(f"Invalid event JSON at {path}:{line_number}: {exc.msg}") from exc
        if not isinstance(event, dict) or not event.get("type") or not event.get("purpose"):
            raise GateError(f"Event {line_number} requires type and purpose")
        if not isinstance(event.get("start"), (int, float)) or event["start"] < 0:
            raise GateError(f"Event {line_number} requires a non-negative capture-clock start")
        count += 1
    if count == 0:
        raise GateError("Recorded take has an empty event log")


def validate_video(path: Path) -> dict[str, Any]:
    hashed = hash_artifact(path)
    if hashed["size_bytes"] < 1024:
        raise GateError(f"Video is implausibly small: {path}")
    try:
        probe = subprocess.run(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration:stream=codec_type,codec_name,pix_fmt,duration",
                "-of", "json", str(path),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        return {"duration": None, "streams": []}
    except subprocess.CalledProcessError as exc:
        raise GateError(f"ffprobe rejected video: {path}") from exc
    data = json.loads(probe.stdout)
    duration = float(data.get("format", {}).get("duration", 0))
    if duration <= 0:
        raise GateError(f"Video has no positive duration: {path}")
    return {"duration": duration, "streams": data.get("streams", [])}


def normalized_text(text: str) -> str:
    return " ".join(text.split())


def validate_master_script(root: Path, turns: list[dict[str, Any]]) -> None:
    master = (root / "teaching/master-script.txt").read_text(encoding="utf-8")
    compiled = " ".join(str(turn.get("text", "")) for turn in turns)
    if normalized_text(master) != normalized_text(compiled):
        raise GateError("Narration turns do not reproduce the approved master script exactly")


def validate_timeline_limits(timeline: dict[str, Any]) -> None:
    edits = timeline.get("media_edits", [])
    if not isinstance(edits, list):
        raise GateError("Timeline media_edits must be a list")
    total = 0.0
    holds_by_source_time: dict[tuple[str, float], float] = {}
    for edit in edits:
        if not isinstance(edit, dict) or edit.get("type") != "hold_frame":
            raise GateError("Timeline contains an unsupported media edit")
        duration = float(edit.get("duration", 0) or 0)
        if duration <= 0 or duration > MAX_AUTOMATIC_HOLD_SECONDS:
            raise GateError(f"Timeline hold {duration:.3f}s violates the 12.0s hard limit")
        total += duration
        hold_key = (str(edit.get("media_id", "")), float(edit.get("source_time", -1)))
        holds_by_source_time[hold_key] = holds_by_source_time.get(hold_key, 0.0) + duration
    if any(duration > MAX_AUTOMATIC_HOLD_SECONDS for duration in holds_by_source_time.values()):
        raise GateError("Combined timeline holds at one source frame violate the 12.0s hard limit")
    source = float(timeline.get("source_duration_seconds", 0) or 0)
    duration = float(timeline.get("duration_seconds", 0) or 0)
    if source <= 0:
        raise GateError("Timeline requires source_duration_seconds")
    if total / source > MAX_TOTAL_HOLD_RATIO:
        raise GateError("Timeline holds exceed 15% of source duration")
    if abs(duration - (source + total)) > DURATION_TOLERANCE_SECONDS:
        raise GateError("Timeline duration does not equal source duration plus generated holds")


def validate_stage(root: Path, stage: str) -> dict[str, dict[str, Any]]:
    if stage not in STAGE_INDEX:
        raise GateError(f"Unknown stage: {stage}")
    artifact_paths = [root / rel for rel in STAGES[STAGE_INDEX[stage]][1]]
    for artifact in artifact_paths:
        hash_artifact(artifact)

    if stage == "lesson_spec":
        assert_object(root / "spec/lesson.json", ("course_outcome", "segment_outcome", "learner", "claim", "proofs", "technical_truth"))
        assert_object(root / "spec/environment.json", ("profile_id", "repository_owner", "camera", "capture", "renderer"))
        assert_object(root / "spec/voice.json", ("voice_role", "target_wpm", "audio_format", "pronunciations"))
    elif stage == "rehearsal":
        assert_object(root / "rehearsal/rehearsal.json", ("before_state", "after_state", "commands", "observed_results"))
    elif stage == "recording_plan":
        assert_object(root / "recording/recording-plan.json", ("actions", "planned_proofs", "planned_holds"))
    elif stage == "recorded_take":
        assert_object(root / "recording/take.session.json", ("capture_started_at", "duration_seconds", "media"))
        validate_events(root / "recording/take.events.jsonl")
        validate_video(root / "recording/take.mp4")
        audit = assert_audit_report(root / "recording/recording-audit.json")
        if audit["approved"] is not True or audit["errors"]:
            raise GateError("Recording audit has not approved the raw take")
    elif stage == "teaching_plan":
        beats = assert_object(root / "teaching/beats.json", ("teaching_beats",))
        if not isinstance(beats["teaching_beats"], list) or not beats["teaching_beats"]:
            raise GateError("teaching/beats.json requires at least one teaching beat")
    elif stage == "discourse_plan":
        discourse = assert_object(root / "teaching/discourse.json", ("opening_problem", "throughline", "proof_arc", "payoff", "teacher_turns"))
        if not isinstance(discourse["teacher_turns"], list) or not discourse["teacher_turns"]:
            raise GateError("teaching/discourse.json requires teacher_turns")
    elif stage == "narration":
        narration = assert_object(root / "teaching/narration.json", ("teacher_turns",))
        if not isinstance(narration["teacher_turns"], list) or not narration["teacher_turns"]:
            raise GateError("teaching/narration.json requires teacher_turns")
        for turn in narration["teacher_turns"]:
            if not isinstance(turn, dict) or not turn.get("id") or not turn.get("text") or not turn.get("beat_ids"):
                raise GateError("Each narrated teacher turn requires id, beat_ids, and text")
        validate_master_script(root, narration["teacher_turns"])
        audit = assert_audit_report(root / "teaching/narration-audit.json")
        if audit["errors"]:
            raise GateError("Narration audit contains structural errors")
        critic = assert_object(root / "teaching/pre-render-critic.json", ("approved", "hard_gates"))
        required_gates = {"screen_truth", "objective_alignment", "complementarity", "discourse_coherence", "performance_fit"}
        if critic["approved"] is not True or any(critic["hard_gates"].get(gate) != "pass" for gate in required_gates):
            raise GateError("Pre-render critic has not approved every hard gate")
    elif stage == "timed_audio":
        manifest = assert_object(root / "audio/tts-manifest.json", ("segments",))
        if not isinstance(manifest["segments"], list) or not manifest["segments"]:
            raise GateError("TTS manifest requires segments")
        for segment in manifest["segments"]:
            if not isinstance(segment.get("actual_duration_seconds"), (int, float)) or segment["actual_duration_seconds"] <= 0:
                raise GateError("Every TTS segment requires a measured actual_duration_seconds")
        duration_report = assert_object(root / "audio/duration-report.json", ("segments",))
        if not isinstance(duration_report["segments"], list) or len(duration_report["segments"]) != len(manifest["segments"]):
            raise GateError("Audio duration report must cover every TTS segment")
        timeline = assert_object(
            root / "build/timeline.json",
            ("entries", "duration_seconds", "source_duration_seconds", "media_edits"),
        )
        validate_timeline_limits(timeline)
        silence = assert_object(root / "build/silence-plan.json", ("policy", "gaps"))
        if float(silence["policy"].get("absolute_max_seconds", 0)) != 20.0:
            raise GateError("Silence plan must use the V6 non-waivable 20.0s maximum")
    elif stage == "render":
        probed = validate_video(root / "final/tutorial.mp4")
        report = assert_object(
            root / "final/render-report.json",
            ("approved", "sha256", "duration_seconds", "video_duration_seconds", "audio_duration_seconds", "streams"),
        )
        if report["approved"] is not True or report["sha256"] != sha256_file(root / "final/tutorial.mp4"):
            raise GateError("Render report does not approve the current tutorial video")
        videos = [stream for stream in probed["streams"] if stream.get("codec_type") == "video"]
        audios = [stream for stream in probed["streams"] if stream.get("codec_type") == "audio"]
        if len(probed["streams"]) != 2 or len(videos) != 1 or len(audios) != 1:
            raise GateError("Final video requires exactly one video and one audio stream")
        video_value = videos[0].get("duration")
        audio_value = audios[0].get("duration")
        video_duration = float(video_value) if video_value not in (None, "", "N/A") else float(probed["duration"])
        audio_duration = float(audio_value) if audio_value not in (None, "", "N/A") else float(probed["duration"])
        timeline = assert_object(root / "build/timeline.json", ("duration_seconds",))
        expected = float(timeline["duration_seconds"])
        if any(abs(value - expected) > DURATION_TOLERANCE_SECONDS for value in (probed["duration"], video_duration, audio_duration)):
            raise GateError("Container, video, and audio durations must each match the timeline within 0.25s")
        if abs(video_duration - audio_duration) > DURATION_TOLERANCE_SECONDS:
            raise GateError("Video and audio stream durations differ by more than 0.25s")
        if abs(float(report["video_duration_seconds"]) - video_duration) > 0.01 or abs(float(report["audio_duration_seconds"]) - audio_duration) > 0.01:
            raise GateError("Render report stream durations do not match the final media")
    elif stage == "final_critic":
        audit = assert_audit_report(root / "final/final-narration-audit.json")
        if audit["approved"] is not True or audit["errors"]:
            raise GateError("Deterministic final narration audit has not approved the rendered video")
        critic = assert_object(root / "final/final-critic.json", ("approved", "hard_gates", "reviewed_video_sha256"))
        required_gates = {
            "screen_truth", "objective_alignment", "technical_proof", "temporal_alignment",
            "natural_delivery", "performance_fit", "silence_policy", "render_integrity",
        }
        if critic["approved"] is not True or any(critic["hard_gates"].get(gate) != "pass" for gate in required_gates):
            raise GateError("Final critic has not approved every hard gate")
        if critic["reviewed_video_sha256"] != sha256_file(root / "final/tutorial.mp4"):
            raise GateError("Final critic reviewed a different video version")

    return {str(path.relative_to(root)): hash_artifact(path) for path in artifact_paths}


def init_project(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    for rel in DIRECTORIES:
        (root / rel).mkdir(parents=True, exist_ok=True)
    if state_path(root).exists():
        raise GateError(f"Project already has production-state.json: {root}")
    state = {
        "schema_version": "2.0",
        "current_stage": None,
        "gates": {name: {"status": "pending", "artifacts": {}} for name, _ in STAGES},
    }
    write_state(root, state)


def pass_stage(root: Path, stage: str) -> None:
    state = load_state(root)
    index = STAGE_INDEX.get(stage)
    if index is None:
        raise GateError(f"Unknown stage: {stage}")
    for prior, _ in STAGES[:index]:
        if state["gates"][prior]["status"] != "passed":
            raise GateError(f"Cannot pass {stage}; prior gate {prior} is not passed")
    hashes = validate_stage(root, stage)
    state["gates"][stage] = {"status": "passed", "artifacts": hashes}
    state["current_stage"] = stage
    write_state(root, state)


def invalidate(root: Path, stage: str) -> None:
    state = load_state(root)
    index = STAGE_INDEX.get(stage)
    if index is None:
        raise GateError(f"Unknown stage: {stage}")
    for name, _ in STAGES[index:]:
        state["gates"][name] = {"status": "pending", "artifacts": {}}
    passed = [name for name, _ in STAGES[:index] if state["gates"][name]["status"] == "passed"]
    state["current_stage"] = passed[-1] if passed else None
    write_state(root, state)


def check_state(root: Path) -> list[str]:
    state = load_state(root)
    errors: list[str] = []
    drift_index: int | None = None
    for index, (stage, _) in enumerate(STAGES):
        gate = state["gates"].get(stage, {})
        if gate.get("status") != "passed":
            continue
        try:
            current = validate_stage(root, stage)
        except GateError as exc:
            errors.append(f"{stage}: {exc}")
            drift_index = index if drift_index is None else min(drift_index, index)
            continue
        if current != gate.get("artifacts"):
            errors.append(f"{stage}: approved artifacts changed")
            drift_index = index if drift_index is None else min(drift_index, index)
    if drift_index is not None:
        for stage, _ in STAGES[drift_index + 1:]:
            if state["gates"][stage]["status"] == "passed":
                errors.append(f"{stage}: downstream approval is stale")
    return errors


def print_status(root: Path) -> None:
    state = load_state(root)
    for name, _ in STAGES:
        print(f"{name:16} {state['gates'][name]['status']}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("init", "check", "status"):
        cmd = sub.add_parser(command)
        cmd.add_argument("root", type=Path)
    pass_cmd = sub.add_parser("pass")
    pass_cmd.add_argument("root", type=Path)
    pass_cmd.add_argument("stage", choices=list(STAGE_INDEX))
    invalidate_cmd = sub.add_parser("invalidate")
    invalidate_cmd.add_argument("root", type=Path)
    invalidate_cmd.add_argument("stage", choices=list(STAGE_INDEX))
    args = parser.parse_args()
    try:
        if args.command == "init":
            init_project(args.root)
            print(f"Initialized {args.root}")
        elif args.command == "pass":
            pass_stage(args.root, args.stage)
            print(f"Passed {args.stage}")
        elif args.command == "invalidate":
            invalidate(args.root, args.stage)
            print(f"Invalidated {args.stage} and downstream gates")
        elif args.command == "status":
            print_status(args.root)
        else:
            errors = check_state(args.root)
            if errors:
                for error in errors:
                    print(f"ERROR {error}")
                return 1
            print("OK: passed gates match current artifacts")
        return 0
    except GateError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
