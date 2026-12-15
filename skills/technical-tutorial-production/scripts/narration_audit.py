#!/usr/bin/env python3
"""Audit teacher-turn narration and optional rendered voice/silence rhythm."""

from __future__ import annotations

import argparse
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path
from typing import Any


FILLER = ("as you can see", "basically", "simply", "obviously", "now we're just going to")
FORMULAE = (
    re.compile(r"\bthis proves\b", re.I),
    re.compile(r"\bthat means\b", re.I),
    re.compile(r"\bnot\b.{0,45}\bbut\b", re.I),
)
PRODUCTION_META = (
    re.compile(r"\bthis take (?:did not|does not|doesn't|cannot|can't)\b", re.I),
    re.compile(r"\b(?:was|were|is|are) not (?:recorded|captured)\b", re.I),
    re.compile(r"\b(?:planned|intended) evidence\b", re.I),
    re.compile(r"\bproduction (?:limitation|defect|issue|note)\b", re.I),
)
ALLOWED_SILENCE_KINDS = {"natural-pause", "reading", "observation", "process-wait", "transition"}
MAX_ABSOLUTE_SILENCE_SECONDS = 20.0
MAX_UNPLANNED_SILENCE_SECONDS = 8.0
MAX_PROCESS_OR_TRANSITION_SILENCE_SECONDS = 12.0
MAX_OPENING_SILENCE_SECONDS = 5.0
MAX_CLOSING_SILENCE_SECONDS = 5.0


def words(text: str) -> list[str]:
    return re.findall(r"\b[\w@#.+/-]+\b", text, flags=re.UNICODE)


def sentences(text: str) -> list[str]:
    return [item.strip() for item in re.split(r"(?<=[.!?])\s+", text.strip()) if item.strip()]


def longest_short_run(lengths: list[int], threshold: int = 8) -> int:
    best = current = 0
    for length in lengths:
        if length <= threshold:
            current += 1
            best = max(best, current)
        else:
            current = 0
    return best


def parsed_silence_events(stderr: str) -> list[dict[str, float]]:
    events: list[dict[str, float]] = []
    pending_start: float | None = None
    for line in stderr.splitlines():
        start_match = re.search(r"silence_start: ([0-9.]+)", line)
        if start_match:
            pending_start = float(start_match.group(1))
        end_match = re.search(r"silence_end: ([0-9.]+) \| silence_duration: ([0-9.]+)", line)
        if end_match:
            end = float(end_match.group(1))
            duration = float(end_match.group(2))
            start = pending_start if pending_start is not None else end - duration
            events.append({"start": start, "end": end, "duration": duration})
            pending_start = None
    return events


def load_silence_plan(path: Path | None) -> dict[str, Any] | None:
    if path is None:
        return None
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or not isinstance(value.get("gaps"), list):
        raise ValueError("Silence plan must be an object with gaps")
    return value


def matching_planned_gap(event: dict[str, float], gaps: list[dict[str, Any]]) -> dict[str, Any] | None:
    best: tuple[float, dict[str, Any]] | None = None
    for gap in gaps:
        try:
            start = float(gap["start"])
            end = float(gap["end"])
        except (KeyError, TypeError, ValueError):
            continue
        overlap = max(0.0, min(event["end"], end) - max(event["start"], start))
        ratio = overlap / event["duration"] if event["duration"] else 0.0
        boundary_distance = abs(event["start"] - start) + abs(event["end"] - end)
        if ratio >= 0.6 or boundary_distance <= 5.0:
            score = ratio * 100 - boundary_distance
            if best is None or score > best[0]:
                best = (score, gap)
    return best[1] if best else None


def validate_silence_policy(
    events: list[dict[str, float]],
    duration: float,
    plan: dict[str, Any] | None,
) -> tuple[list[str], list[str], dict[str, Any]]:
    errors: list[str] = []
    warnings: list[str] = []
    planned = plan.get("gaps", []) if plan else []
    for gap in planned:
        kind = gap.get("kind")
        gap_duration = float(gap.get("duration", 0) or 0)
        if kind not in ALLOWED_SILENCE_KINDS:
            errors.append(f"Silence plan uses unsupported kind {kind!r}")
        if gap_duration > MAX_ABSOLUTE_SILENCE_SECONDS:
            errors.append(
                f"Planned silence is {gap_duration:.1f}s; the non-waivable maximum is "
                f"{MAX_ABSOLUTE_SILENCE_SECONDS:.1f}s"
            )
        if kind in {"process-wait", "transition", "natural-pause"} and gap_duration > MAX_PROCESS_OR_TRANSITION_SILENCE_SECONDS:
            errors.append(f"Planned {kind} silence is {gap_duration:.1f}s; maximum is 12.0s")

    unexplained: list[dict[str, float]] = []
    for event in events:
        is_opening = event["start"] <= 0.1
        is_closing = abs(event["end"] - duration) <= 0.3
        if is_opening and event["duration"] > MAX_OPENING_SILENCE_SECONDS:
            errors.append(f"Opening silence is {event['duration']:.1f}s; maximum is 5.0s")
        if is_closing and event["duration"] > MAX_CLOSING_SILENCE_SECONDS:
            errors.append(f"Closing silence is {event['duration']:.1f}s; maximum is 5.0s")
        if event["duration"] > MAX_ABSOLUTE_SILENCE_SECONDS:
            errors.append(
                f"Rendered silence at {event['start']:.1f}s is {event['duration']:.1f}s; "
                "the 20.0s maximum cannot be waived or renamed"
            )
        if is_opening or is_closing or event["duration"] <= MAX_UNPLANNED_SILENCE_SECONDS:
            continue
        match = matching_planned_gap(event, planned)
        if match is None:
            unexplained.append(event)
            errors.append(
                f"Rendered silence at {event['start']:.1f}s lasts {event['duration']:.1f}s "
                "and is not present in the compiled silence plan"
            )
            continue
        kind = match.get("kind")
        if kind in {"process-wait", "transition", "natural-pause"} and event["duration"] > MAX_PROCESS_OR_TRANSITION_SILENCE_SECONDS:
            errors.append(f"Rendered {kind} silence is {event['duration']:.1f}s; maximum is 12.0s")

    longest = max((event["duration"] for event in events), default=0.0)
    total = sum(event["duration"] for event in events)
    return errors, warnings, {
        "silence_events": len(events),
        "total_silence_seconds": round(total, 3),
        "longest_silence_seconds": round(longest, 3),
        "unexplained_silence_events": len(unexplained),
        "policy_source": "compiled-plan" if plan else "hard-limits-only",
    }


def video_silence(path: Path, silence_plan: dict[str, Any] | None = None) -> tuple[dict[str, Any], list[str], list[str]]:
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
        check=True,
        capture_output=True,
        text=True,
    )
    duration = float(json.loads(probe.stdout)["format"]["duration"])
    detect = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(path), "-af", "silencedetect=noise=-38dB:d=0.55", "-f", "null", "-"],
        check=False,
        capture_output=True,
        text=True,
    )
    events = parsed_silence_events(detect.stderr)
    silence_durations = [event["duration"] for event in events]
    total_silence = sum(silence_durations)
    policy_errors, policy_warnings, policy_metrics = validate_silence_policy(events, duration, silence_plan)
    return {
        "duration_seconds": round(duration, 3),
        "silence_events": len(silence_durations),
        "total_silence_seconds": round(total_silence, 3),
        "speech_or_low_gap_seconds": round(max(0.0, duration - total_silence), 3),
        "speech_share": round(max(0.0, duration - total_silence) / duration, 3) if duration else 0,
        "longest_silence_seconds": round(max(silence_durations, default=0.0), 3),
        "events": [{key: round(value, 3) for key, value in event.items()} for event in events],
        "policy": policy_metrics,
    }, policy_errors, policy_warnings


def audit(
    data: dict[str, Any],
    video: Path | None = None,
    silence_plan: dict[str, Any] | None = None,
    voice: dict[str, Any] | None = None,
) -> dict[str, Any]:
    turns = data.get("teacher_turns", [])
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(turns, list) or not turns:
        return {"approved": False, "errors": ["teacher_turns is empty"], "warnings": [], "metrics": {}}

    all_text: list[str] = []
    one_sentence_turns = 0
    actual_duration = 0.0
    actual_count = 0
    per_turn: list[dict[str, Any]] = []
    for turn in turns:
        turn_id = turn.get("id", "<missing>") if isinstance(turn, dict) else "<invalid>"
        text = turn.get("text", "") if isinstance(turn, dict) else ""
        if not text.strip():
            errors.append(f"{turn_id}: empty teacher-turn text")
            continue
        turn_sentences = sentences(text)
        turn_lengths = [len(words(item)) for item in turn_sentences]
        if len(turn_sentences) == 1:
            one_sentence_turns += 1
        if longest_short_run(turn_lengths) >= 3:
            warnings.append(f"{turn_id}: three or more short sentences occur consecutively")
        if turn_lengths and statistics.median(turn_lengths) > 24:
            warnings.append(f"{turn_id}: median sentence length is dense ({statistics.median(turn_lengths):g} words)")
        if any(length > 40 for length in turn_lengths):
            warnings.append(f"{turn_id}: contains a sentence longer than 40 words")
        if len(words(text)) > 95:
            warnings.append(f"{turn_id}: teacher turn exceeds 95 words")
        lower = text.lower()
        for phrase in FILLER:
            if phrase in lower:
                warnings.append(f"{turn_id}: filler phrase '{phrase}'")
        formula_hits = sum(len(pattern.findall(text)) for pattern in FORMULAE)
        if formula_hits >= 2:
            warnings.append(f"{turn_id}: repeated contrast/confirmation formulae")
        if not data.get("allow_production_meta", False):
            for pattern in PRODUCTION_META:
                if pattern.search(text):
                    errors.append(f"{turn_id}: learner narration exposes a production limitation")
                    break
        duration = turn.get("actual_duration_seconds")
        if isinstance(duration, (int, float)) and duration > 0:
            actual_duration += float(duration)
            actual_count += 1
        all_text.append(text)
        per_turn.append({
            "id": turn_id,
            "words": len(words(text)),
            "sentences": len(turn_sentences),
            "median_sentence_words": statistics.median(turn_lengths) if turn_lengths else 0,
            "short_sentence_ratio": round(sum(length <= 8 for length in turn_lengths) / len(turn_lengths), 3) if turn_lengths else 0,
        })

    combined = " ".join(all_text)
    all_sentences = sentences(combined)
    lengths = [len(words(item)) for item in all_sentences]
    total_words = len(words(combined))
    short_ratio = sum(length <= 8 for length in lengths) / len(lengths) if lengths else 0
    single_turn_ratio = one_sentence_turns / len(turns)
    if short_ratio > 0.45:
        warnings.append(f"Segment has a high short-sentence ratio ({short_ratio:.0%})")
    if single_turn_ratio > 0.50:
        warnings.append(f"Most teacher turns contain only one sentence ({single_turn_ratio:.0%})")
    if lengths and statistics.median(lengths) < 9:
        warnings.append(f"Median sentence length is staccato ({statistics.median(lengths):g} words)")
    if lengths and statistics.median(lengths) > 22:
        warnings.append(f"Median sentence length is dense ({statistics.median(lengths):g} words)")
    long_ratio = sum(length > 28 for length in lengths) / len(lengths) if lengths else 0
    if long_ratio > 0.30:
        warnings.append(f"Segment has too many long sentences ({long_ratio:.0%} over 28 words)")

    rhythm: dict[str, Any] = {}
    if actual_count:
        rhythm["measured_turns"] = actual_count
        rhythm["measured_voice_seconds"] = round(actual_duration, 3)
        rhythm["active_words_per_minute"] = round(total_words / actual_duration * 60, 1)
        if rhythm["active_words_per_minute"] > 175:
            warnings.append(f"Measured speech bursts are fast ({rhythm['active_words_per_minute']} wpm)")
        maximum_wpm = float((voice or {}).get("max_wpm", (voice or {}).get("target_wpm", 155) + 15))
        if rhythm["active_words_per_minute"] > maximum_wpm:
            errors.append(
                f"Measured narration is {rhythm['active_words_per_minute']} wpm; maximum is {maximum_wpm:.1f} wpm"
            )
    if video is not None:
        try:
            video_metrics, policy_errors, policy_warnings = video_silence(video, silence_plan)
            rhythm.update(video_metrics)
            errors.extend(policy_errors)
            warnings.extend(policy_warnings)
            if rhythm["speech_share"] < 0.40:
                warnings.append(f"Rendered teacher presence is low ({rhythm['speech_share']:.0%})")
            if rhythm["speech_share"] > 0.75:
                warnings.append(f"Rendered teacher presence is dense ({rhythm['speech_share']:.0%})")
        except (FileNotFoundError, subprocess.CalledProcessError, KeyError, ValueError) as exc:
            errors.append(f"Could not audit video rhythm: {exc}")

    return {
        "approved": not errors,
        "errors": errors,
        "warnings": warnings,
        "metrics": {
            "words": total_words,
            "sentences": len(lengths),
            "median_sentence_words": statistics.median(lengths) if lengths else 0,
            "short_sentence_ratio": round(short_ratio, 3),
            "long_sentence_ratio": round(long_ratio, 3),
            "one_sentence_turn_ratio": round(single_turn_ratio, 3),
            "longest_short_sentence_run": longest_short_run(lengths),
            "turns": len(turns),
            "per_turn": per_turn,
            "rhythm": rhythm,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("narration", type=Path)
    parser.add_argument("--video", type=Path)
    parser.add_argument("--silence-plan", type=Path)
    parser.add_argument("--voice", type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--strict", action="store_true", help="Return failure when warnings remain")
    args = parser.parse_args()
    try:
        data = json.loads(args.narration.read_text(encoding="utf-8"))
        silence_plan = load_silence_plan(args.silence_plan)
        voice = json.loads(args.voice.read_text(encoding="utf-8")) if args.voice else None
        result = audit(data, args.video, silence_plan=silence_plan, voice=voice)
    except (FileNotFoundError, OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    rendered = json.dumps(result, indent=2) + "\n"
    if args.out:
        args.out.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 1 if result["errors"] or (args.strict and result["warnings"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
