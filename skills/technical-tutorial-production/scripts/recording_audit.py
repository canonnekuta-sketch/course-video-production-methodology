#!/usr/bin/env python3
"""Audit raw tutorial recording sidecars before canonical import."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any


VERIFY_TYPES = {"terminal_test", "verification", "proof"}
MATERIAL_TYPES = {"orient", "code_edit", "compile", "run", *VERIFY_TYPES}


def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"missing file: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {path}: line {exc.lineno}: {exc.msg}") from exc


def read_events(path: Path) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError as exc:
        raise ValueError(f"missing file: {path}") from exc
    for number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid event JSON at line {number}: {exc.msg}") from exc
        if not isinstance(event, dict):
            raise ValueError(f"event line {number} is not an object")
        event["_line"] = number
        events.append(event)
    return events


def video_duration(path: Path) -> float:
    if not path.exists() or path.stat().st_size < 1024:
        raise ValueError(f"video is missing or implausibly small: {path}")
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
            check=True,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError as exc:
        raise ValueError("ffprobe is required for the raw recording audit") from exc
    except subprocess.CalledProcessError as exc:
        raise ValueError(f"ffprobe rejected video: {path}") from exc
    duration = float(json.loads(result.stdout).get("format", {}).get("duration", 0))
    if duration <= 0:
        raise ValueError("video has no positive duration")
    return duration


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def rich_expectation(expected: Any) -> bool:
    if isinstance(expected, (dict, list)):
        return True
    if not isinstance(expected, str):
        return False
    terms = re.findall(r"\b(?:content|length|total|size|number|state|count|remaining|body)\w*\b", expected.lower())
    return len(set(terms)) >= 1


def status_only(observed: Any) -> bool:
    return isinstance(observed, str) and re.fullmatch(r"\s*HTTP\s+\d{3}\s*", observed, re.IGNORECASE) is not None


def audit(lesson: Any, session: Any, events: list[dict[str, Any]], duration: float) -> dict[str, Any]:
    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []

    if not isinstance(lesson, dict):
        errors.append({"code": "lesson_not_object", "message": "lesson must be a JSON object"})
    else:
        for field in ("segment_outcome", "learner"):
            if lesson.get(field) in (None, "", []):
                errors.append({"code": "incomplete_lesson", "field": field, "message": f"lesson requires {field}"})
    if not isinstance(session, dict):
        errors.append({"code": "session_not_object", "message": "session must be a JSON object"})
    else:
        if not (session.get("started_at") or session.get("capture_started_at")):
            errors.append({"code": "incomplete_session", "field": "started_at", "message": "session requires capture start time"})
        recorded_duration = session.get("duration_seconds")
        if not isinstance(recorded_duration, (int, float)) or recorded_duration <= 0:
            errors.append({"code": "incomplete_session", "field": "duration_seconds", "message": "session requires positive duration_seconds"})
        elif abs(float(recorded_duration) - duration) > 1.0:
            errors.append({
                "code": "session_media_duration_mismatch",
                "message": f"session duration {recorded_duration} differs from media duration {duration:.3f} by more than one second",
            })
    if not events:
        errors.append({"code": "empty_event_log", "message": "event log is empty"})

    ids: set[str] = set()
    prior_start = -1.0
    proof_count = 0
    passed_proof_count = 0
    for index, event in enumerate(events, start=1):
        label = f"event line {event.get('_line', index)}"
        event_id = event.get("id")
        if event_id:
            if event_id in ids:
                errors.append({"code": "duplicate_event_id", "event": event_id, "message": f"{label} repeats an id"})
            ids.add(str(event_id))
        else:
            warnings.append({"code": "missing_event_id", "event": index, "message": f"{label} has no stable id"})

        start = event.get("start")
        if not isinstance(start, (int, float)) or start < 0:
            errors.append({"code": "invalid_start", "event": event_id or index, "message": f"{label} needs a non-negative start"})
            continue
        if start < prior_start:
            errors.append({"code": "event_order", "event": event_id or index, "message": f"{label} starts before the preceding event"})
        prior_start = float(start)
        if start > duration + 0.25:
            errors.append({"code": "start_outside_video", "event": event_id or index, "message": f"{label} starts after the video ends"})

        end = event.get("end")
        event_duration = event.get("duration", event.get("hold_seconds"))
        if end is not None:
            if not isinstance(end, (int, float)) or end < start:
                errors.append({"code": "invalid_end", "event": event_id or index, "message": f"{label} has an invalid end"})
            elif end > duration + 0.25:
                errors.append({"code": "end_outside_video", "event": event_id or index, "message": f"{label} ends after the video"})
        elif isinstance(event_duration, (int, float)):
            if event_duration <= 0 or start + event_duration > duration + 0.25:
                errors.append({"code": "invalid_duration", "event": event_id or index, "message": f"{label} has an invalid duration"})
        elif event.get("type") in MATERIAL_TYPES:
            warnings.append({"code": "missing_event_end", "event": event_id or index, "message": f"{label} has no end or duration"})

        if not event.get("purpose"):
            errors.append({"code": "missing_purpose", "event": event_id or index, "message": f"{label} has no instructional purpose"})
        if not event.get("state"):
            warnings.append({"code": "missing_state", "event": event_id or index, "message": f"{label} does not distinguish active, stale, or intentional-error state"})
        if not event.get("visible_evidence"):
            warnings.append({"code": "missing_visible_evidence", "event": event_id or index, "message": f"{label} does not name what the learner can inspect"})

        if event.get("type") in VERIFY_TYPES:
            proof_count += 1
            if event.get("expected") in (None, "") or event.get("observed") in (None, ""):
                errors.append({"code": "incomplete_proof", "event": event_id or index, "message": f"{label} requires expected and observed evidence"})
            if rich_expectation(event.get("expected")) and status_only(event.get("observed")):
                errors.append({
                    "code": "under_observed_proof",
                    "event": event_id or index,
                    "message": f"{label} expects body or state evidence but records only an HTTP status",
                })
            assertions = event.get("assertions")
            if assertions is not None:
                if not isinstance(assertions, list) or not assertions:
                    errors.append({"code": "invalid_assertions", "event": event_id or index, "message": f"{label} assertions must be a non-empty list"})
                elif any(not isinstance(item, dict) or item.get("passed") is not True for item in assertions):
                    errors.append({"code": "failed_assertion", "event": event_id or index, "message": f"{label} contains an unpassed assertion"})
            else:
                warnings.append({"code": "unstructured_proof", "event": event_id or index, "message": f"{label} has no machine-readable assertions"})
            if event.get("proof_status") == "pass" or (assertions and all(item.get("passed") is True for item in assertions if isinstance(item, dict))):
                passed_proof_count += 1

    report = {
        "schema_version": "1.0",
        "approved": not errors,
        "errors": errors,
        "warnings": warnings,
        "metrics": {
            "video_duration_seconds": round(duration, 3),
            "event_count": len(events),
            "proof_event_count": proof_count,
            "structured_passed_proof_count": passed_proof_count,
        },
    }
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lesson", required=True, type=Path)
    parser.add_argument("--session", required=True, type=Path)
    parser.add_argument("--events", required=True, type=Path)
    parser.add_argument("--video", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        report = audit(read_json(args.lesson), read_json(args.session), read_events(args.events), video_duration(args.video))
        report["reviewed_sha256"] = {
            "lesson": sha256_file(args.lesson),
            "session": sha256_file(args.session),
            "events": sha256_file(args.events),
            "video": sha256_file(args.video),
        }
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    payload = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    print(payload, end="")
    return 0 if report["approved"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
