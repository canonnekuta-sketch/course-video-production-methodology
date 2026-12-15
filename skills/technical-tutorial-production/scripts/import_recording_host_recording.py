#!/usr/bin/env python3
"""Import legacy Recording host/Grokbot recording sidecars into a canonical project."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"missing file: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {path}: line {exc.lineno}: {exc.msg}") from exc


def load_events(path: Path) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            value = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid event JSON at {path}:{line_number}: {exc.msg}") from exc
        if not isinstance(value, dict):
            raise ValueError(f"event at {path}:{line_number} is not an object")
        events.append(value)
    if not events:
        raise ValueError("event log is empty")
    return events


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def duration_of(video: Path) -> float:
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(video)],
            check=True,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError as exc:
        raise ValueError("ffprobe is required to import a recording") from exc
    except subprocess.CalledProcessError as exc:
        raise ValueError(f"ffprobe rejected video: {video}") from exc
    duration = float(json.loads(result.stdout).get("format", {}).get("duration", 0))
    if duration <= 0:
        raise ValueError("video has no positive duration")
    return duration


def normalize_lesson(source: dict[str, Any]) -> dict[str, Any]:
    result = dict(source)
    result.setdefault("schema_version", "2.0")
    result.setdefault("course_outcome", source.get("course_mission"))
    if source.get("module_mission") is not None:
        result.setdefault("module_outcome", source["module_mission"])
    result.setdefault("claim", source.get("segment_outcome"))
    result.setdefault("proofs", source.get("on_camera_proofs"))
    if "claim_code" in source:
        result.setdefault("claim_bearing_code", source["claim_code"])
    result.setdefault(
        "technical_truth",
        {
            "source": "imported legacy lesson specification",
            "claim_bearing_code": source.get("claim_code"),
        },
    )
    required = ("course_outcome", "segment_outcome", "learner", "claim", "proofs", "technical_truth")
    missing = [key for key in required if result.get(key) in (None, "", [])]
    if missing:
        raise ValueError("lesson cannot be normalized; missing " + ", ".join(missing))
    return result


def evidence_for(event: dict[str, Any]) -> list[str]:
    existing = event.get("visible_evidence")
    if isinstance(existing, list):
        return [str(item) for item in existing]
    if isinstance(existing, str) and existing.strip():
        return [existing.strip()]
    candidates: list[Any] = []
    if event.get("type") == "code_edit":
        candidates.append(event.get("after"))
    elif event.get("type") in {"terminal_test", "verification", "proof"}:
        candidates.append(event.get("observed"))
    elif event.get("type") in {"compile", "run"}:
        candidates.append(event.get("command"))
    return [str(item) for item in candidates if item not in (None, "", [])]


def normalize_events(events: list[dict[str, Any]], media_duration: float) -> tuple[list[dict[str, Any]], list[str]]:
    normalized: list[dict[str, Any]] = []
    notes: list[str] = []
    for index, original in enumerate(events):
        event = dict(original)
        event.setdefault("id", f"event-{index + 1:03d}")
        event.setdefault("state", "active")
        if isinstance(event.get("concepts"), str):
            event["concepts"] = [item.strip() for item in event["concepts"].split(",") if item.strip()]
        if "duration" not in event and isinstance(event.get("hold_seconds"), (int, float)):
            event["duration"] = event["hold_seconds"]
        event.setdefault("visible_evidence", evidence_for(event))
        if "end" not in event and "duration" not in event:
            next_start = events[index + 1].get("start") if index + 1 < len(events) else media_duration
            if isinstance(event.get("start"), (int, float)) and isinstance(next_start, (int, float)) and next_start >= event["start"]:
                event["end"] = round(float(next_start), 3)
                event["timing_source"] = "inferred_from_next_event" if index + 1 < len(events) else "inferred_from_media_end"
                notes.append(f"{event['id']}: inferred missing end")
        normalized.append(event)
    return normalized, notes


def normalize_session(source: dict[str, Any], video: Path, duration: float) -> dict[str, Any]:
    result = dict(source)
    result.setdefault("schema_version", "2.0")
    result.setdefault("capture_started_at", source.get("started_at"))
    result["duration_seconds"] = round(duration, 3)
    result["media"] = {
        "path": "recording/take.mp4",
        "source_name": video.name,
        "capture_codec": source.get("capture_codec", "unknown"),
    }
    if not result.get("capture_started_at"):
        raise ValueError("session needs started_at or capture_started_at")
    return result


def ensure_project(root: Path) -> None:
    if not (root / "production-state.json").exists():
        raise ValueError("project is not initialized; run production_gate.py init first")
    for rel in ("spec", "recording"):
        (root / rel).mkdir(parents=True, exist_ok=True)


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--lesson", required=True, type=Path)
    parser.add_argument("--session", required=True, type=Path)
    parser.add_argument("--events", required=True, type=Path)
    parser.add_argument("--video", required=True, type=Path)
    parser.add_argument("--audit", required=True, type=Path, help="approved raw recording audit")
    parser.add_argument("--force", action="store_true", help="replace existing canonical recording artifacts")
    args = parser.parse_args()
    try:
        ensure_project(args.project)
        targets = (
            args.project / "spec/lesson.json",
            args.project / "recording/take.session.json",
            args.project / "recording/take.events.jsonl",
            args.project / "recording/take.mp4",
            args.project / "recording/recording-audit.json",
            args.project / "recording/import-report.json",
        )
        existing = [str(path) for path in targets if path.exists()]
        if existing and not args.force:
            raise ValueError("refusing to replace existing artifacts without --force: " + ", ".join(existing))
        audit = load_json(args.audit)
        if not isinstance(audit, dict) or audit.get("approved") is not True or audit.get("errors"):
            raise ValueError("raw recording audit is not approved")
        reviewed = audit.get("reviewed_sha256")
        expected_hashes = {
            "lesson": sha256_file(args.lesson),
            "session": sha256_file(args.session),
            "events": sha256_file(args.events),
            "video": sha256_file(args.video),
        }
        if reviewed != expected_hashes:
            raise ValueError("raw recording artifacts do not match the approved audit")
        lesson = load_json(args.lesson)
        session = load_json(args.session)
        if not isinstance(lesson, dict) or not isinstance(session, dict):
            raise ValueError("lesson and session must be JSON objects")
        events = load_events(args.events)
        duration = duration_of(args.video)
        canonical_events, notes = normalize_events(events, duration)
        write_json(args.project / "spec/lesson.json", normalize_lesson(lesson))
        write_json(args.project / "recording/take.session.json", normalize_session(session, args.video, duration))
        with (args.project / "recording/take.events.jsonl").open("w", encoding="utf-8") as handle:
            for event in canonical_events:
                handle.write(json.dumps(event, separators=(",", ":")) + "\n")
        shutil.copy2(args.video, args.project / "recording/take.mp4")
        write_json(args.project / "recording/recording-audit.json", audit)
        write_json(
            args.project / "recording/import-report.json",
            {
                "schema_version": "1.0",
                "source": "recording-host-grokbot-sidecars",
                "raw_audit": str(args.audit),
                "event_count": len(canonical_events),
                "normalization_notes": notes,
                "raw_sources": {
                    "lesson": str(args.lesson),
                    "session": str(args.session),
                    "events": str(args.events),
                    "video": str(args.video),
                },
            },
        )
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"Imported {len(canonical_events)} events and {duration:.3f}s of video into {args.project}")
    if notes:
        print(f"NOTE: {len(notes)} missing event ends were explicitly marked as inferred")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
