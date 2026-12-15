#!/usr/bin/env python3
"""Compile canonical teacher turns into TTS, timeline, screen-action, and render manifests."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


class CompileError(Exception):
    pass


MAX_AUTOMATIC_HOLD_SECONDS = 12.0
MAX_TOTAL_HOLD_RATIO = 0.15
MAX_ABSOLUTE_SILENCE_SECONDS = 20.0
MAX_UNEXPLAINED_SILENCE_SECONDS = 8.0
MAX_PROCESS_OR_TRANSITION_SILENCE_SECONDS = 12.0
MAX_OPENING_SILENCE_SECONDS = 5.0
MAX_CLOSING_SILENCE_SECONDS = 5.0
ALLOWED_SILENCE_KINDS = {"reading", "observation", "process-wait", "transition"}


def load_object(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise CompileError(f"Missing file: {path}") from exc
    except json.JSONDecodeError as exc:
        raise CompileError(f"Invalid JSON in {path}: line {exc.lineno}: {exc.msg}") from exc
    if not isinstance(value, dict):
        raise CompileError(f"Expected JSON object: {path}")
    return value


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def word_count(text: str) -> int:
    return len(re.findall(r"\b[\w@#.+/-]+\b", text, flags=re.UNICODE))


def estimated_seconds(text: str, wpm: float) -> float:
    base = word_count(text) * 60 / wpm
    pauses = len(re.findall(r"[.!?](?:\s|$)", text)) * 0.18 + len(re.findall(r"[,;:](?:\s|$)", text)) * 0.08
    return round(base + pauses, 3)


def normalize_spoken_text(text: str) -> str:
    return " ".join(text.split())


def validate_master_script(root: Path, turns: list[dict[str, Any]]) -> None:
    path = root / "teaching/master-script.txt"
    try:
        master = path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise CompileError(f"Missing global narration draft: {path}") from exc
    compiled = " ".join(str(turn.get("text", "")) for turn in turns)
    if normalize_spoken_text(master) != normalize_spoken_text(compiled):
        raise CompileError(
            "Teacher turns do not reproduce teaching/master-script.txt exactly. "
            "Write globally, approve the master, then split without rewriting."
        )


def silence_bridge_map(narration: dict[str, Any], turn_ids: set[str]) -> dict[tuple[str, str], dict[str, Any]]:
    bridges = narration.get("silence_bridges", [])
    if not isinstance(bridges, list):
        raise CompileError("silence_bridges must be a list")
    result: dict[tuple[str, str], dict[str, Any]] = {}
    for bridge in bridges:
        if not isinstance(bridge, dict):
            raise CompileError("Every silence bridge must be an object")
        after = bridge.get("after_turn_id")
        before = bridge.get("before_turn_id")
        kind = bridge.get("kind")
        if after not in turn_ids or before not in turn_ids:
            raise CompileError("Silence bridge references an unknown teacher turn")
        if kind not in ALLOWED_SILENCE_KINDS:
            raise CompileError(
                f"Silence bridge {after}->{before} uses unsupported kind {kind!r}; "
                f"allowed: {', '.join(sorted(ALLOWED_SILENCE_KINDS))}"
            )
        if not bridge.get("reason") or not bridge.get("screen_evidence"):
            raise CompileError("Silence bridges require reason and screen_evidence")
        key = (after, before)
        if key in result:
            raise CompileError(f"Duplicate silence bridge: {after}->{before}")
        result[key] = bridge
    return result


def compile_silence_plan(
    timeline: list[dict[str, Any]],
    duration: float,
    bridges: dict[tuple[str, str], dict[str, Any]],
) -> dict[str, Any]:
    ordered = sorted(timeline, key=lambda item: (float(item["timeline_start"]), item["turn_id"]))
    if not ordered:
        raise CompileError("Timeline contains no teacher turns")
    opening = float(ordered[0]["timeline_start"])
    closing = duration - float(ordered[-1]["timeline_end"])
    if opening > MAX_OPENING_SILENCE_SECONDS:
        raise CompileError(
            f"Opening silence is {opening:.2f}s; maximum is {MAX_OPENING_SILENCE_SECONDS:.2f}s"
        )
    if closing > MAX_CLOSING_SILENCE_SECONDS:
        raise CompileError(
            f"Closing silence is {closing:.2f}s; maximum is {MAX_CLOSING_SILENCE_SECONDS:.2f}s"
        )

    gaps: list[dict[str, Any]] = []
    for previous, current in zip(ordered, ordered[1:]):
        start = float(previous["timeline_end"])
        end = float(current["timeline_start"])
        gap = max(0.0, end - start)
        if gap <= 0.05:
            continue
        key = (str(previous["turn_id"]), str(current["turn_id"]))
        bridge = bridges.get(key)
        if gap > MAX_ABSOLUTE_SILENCE_SECONDS:
            raise CompileError(
                f"Silence {key[0]}->{key[1]} is {gap:.2f}s; the non-waivable maximum is "
                f"{MAX_ABSOLUTE_SILENCE_SECONDS:.2f}s. Move useful teaching into the wait, "
                "compress it, or re-record."
            )
        if gap > MAX_UNEXPLAINED_SILENCE_SECONDS and bridge is None:
            raise CompileError(
                f"Silence {key[0]}->{key[1]} is {gap:.2f}s and has no declared silence bridge"
            )
        if (
            bridge is not None
            and bridge["kind"] in {"process-wait", "transition"}
            and gap > MAX_PROCESS_OR_TRANSITION_SILENCE_SECONDS
        ):
            raise CompileError(
                f"{bridge['kind']} silence {key[0]}->{key[1]} is {gap:.2f}s; maximum is "
                f"{MAX_PROCESS_OR_TRANSITION_SILENCE_SECONDS:.2f}s"
            )
        gaps.append({
            "after_turn_id": key[0],
            "before_turn_id": key[1],
            "start": round(start, 3),
            "end": round(end, 3),
            "duration": round(gap, 3),
            "kind": bridge["kind"] if bridge else "natural-pause",
            "reason": bridge.get("reason", "Natural paragraph pause") if bridge else "Natural paragraph pause",
            "screen_evidence": bridge.get("screen_evidence") if bridge else None,
        })
    return {
        "schema_version": "1.0",
        "policy": {
            "opening_max_seconds": MAX_OPENING_SILENCE_SECONDS,
            "closing_max_seconds": MAX_CLOSING_SILENCE_SECONDS,
            "unexplained_max_seconds": MAX_UNEXPLAINED_SILENCE_SECONDS,
            "process_or_transition_max_seconds": MAX_PROCESS_OR_TRANSITION_SILENCE_SECONDS,
            "absolute_max_seconds": MAX_ABSOLUTE_SILENCE_SECONDS,
            "allowed_kinds": sorted(ALLOWED_SILENCE_KINDS),
        },
        "opening_silence_seconds": round(opening, 3),
        "closing_silence_seconds": round(closing, 3),
        "gaps": gaps,
    }


def media_items(session: dict[str, Any]) -> list[dict[str, Any]]:
    media = session.get("media")
    if isinstance(media, dict):
        media = [media]
    if not isinstance(media, list) or not media:
        raise CompileError("take.session.json requires media")
    result = sorted(media, key=lambda item: (item.get("order", 0), item.get("id", "")))
    for item in result:
        if not item.get("id") or not isinstance(item.get("duration_seconds"), (int, float)) or item["duration_seconds"] <= 0:
            raise CompileError("Every media item requires id and positive duration_seconds")
    return result


def compile_project(root: Path, require_measured: bool = False) -> dict[str, Any]:
    session = load_object(root / "recording/take.session.json")
    narration = load_object(root / "teaching/narration.json")
    voice = load_object(root / "spec/voice.json")
    media = media_items(session)
    media_map = {item["id"]: item for item in media}
    turns = narration.get("teacher_turns")
    if not isinstance(turns, list) or not turns:
        raise CompileError("teaching/narration.json requires teacher_turns")
    validate_master_script(root, turns)

    target_wpm = float(voice.get("target_wpm", 150))
    minimum_gap = float(narration.get("minimum_gap_seconds", 0.35))
    hold_padding = float(narration.get("hold_padding_seconds", 0.4))
    auto_holds = bool(narration.get("auto_extend_holds", True))
    max_auto_hold = float(narration.get("max_auto_hold_seconds", MAX_AUTOMATIC_HOLD_SECONDS))
    max_total_hold_ratio = float(narration.get("max_total_hold_ratio", MAX_TOTAL_HOLD_RATIO))
    if max_auto_hold > MAX_AUTOMATIC_HOLD_SECONDS:
        raise CompileError(
            f"max_auto_hold_seconds cannot exceed the V6 hard limit of {MAX_AUTOMATIC_HOLD_SECONDS:.2f}s"
        )
    if max_total_hold_ratio > MAX_TOTAL_HOLD_RATIO:
        raise CompileError(
            f"max_total_hold_ratio cannot exceed the V6 hard limit of {MAX_TOTAL_HOLD_RATIO:.0%}"
        )

    turns_by_media: dict[str, list[dict[str, Any]]] = {item["id"]: [] for item in media}
    seen: set[str] = set()
    for turn in turns:
        if not isinstance(turn, dict) or not turn.get("id") or turn["id"] in seen:
            raise CompileError("Every teacher turn requires a unique id")
        seen.add(turn["id"])
        if not turn.get("text") or not turn.get("beat_ids"):
            raise CompileError(f"Turn {turn['id']} requires text and beat_ids")
        anchor = turn.get("anchor")
        if not isinstance(anchor, dict) or anchor.get("media_id") not in media_map:
            raise CompileError(f"Turn {turn['id']} has an invalid media anchor")
        start, end = anchor.get("start"), anchor.get("end")
        if not isinstance(start, (int, float)) or not isinstance(end, (int, float)) or start < 0 or end <= start:
            raise CompileError(f"Turn {turn['id']} has an invalid anchor interval")
        if end > media_map[anchor["media_id"]]["duration_seconds"] + 0.001:
            raise CompileError(f"Turn {turn['id']} exceeds source media duration")
        actual = turn.get("actual_duration_seconds")
        if require_measured and (not isinstance(actual, (int, float)) or actual <= 0):
            raise CompileError(f"Turn {turn['id']} lacks measured actual_duration_seconds")
        if actual is not None and (not isinstance(actual, (int, float)) or actual <= 0):
            raise CompileError(f"Turn {turn['id']} has invalid actual_duration_seconds")
        turns_by_media[anchor["media_id"]].append(turn)
    for values in turns_by_media.values():
        values.sort(key=lambda item: (item["anchor"]["start"], item["anchor"]["end"], item["id"]))

    timeline: list[dict[str, Any]] = []
    actions: list[dict[str, Any]] = []
    tts_segments: list[dict[str, Any]] = []
    media_edits: list[dict[str, Any]] = []
    global_base = 0.0
    previous_audio_end = -minimum_gap

    for item in media:
        media_id = item["id"]
        local_shift = 0.0
        for turn in turns_by_media[media_id]:
            anchor = turn["anchor"]
            visual_start = global_base + float(anchor["start"]) + local_shift
            visual_end = global_base + float(anchor["end"]) + local_shift
            start = max(visual_start, previous_audio_end + minimum_gap)
            estimate = estimated_seconds(turn["text"], target_wpm)
            actual = turn.get("actual_duration_seconds")
            duration = float(actual) if actual is not None else estimate
            end = start + duration
            if end > visual_end:
                extension = round(end - visual_end + hold_padding, 3)
                if not auto_holds or not item.get("editable", True):
                    raise CompileError(f"Turn {turn['id']} overruns locked media by {extension:.2f}s")
                if extension > max_auto_hold:
                    raise CompileError(
                        f"Turn {turn['id']} needs a {extension:.2f}s hold; maximum is {max_auto_hold:.2f}s. "
                        "Rewrite the turn, move secondary teaching, or re-record a deliberate live hold."
                    )
                hold = {
                    "type": "hold_frame",
                    "turn_id": turn["id"],
                    "media_id": media_id,
                    "source_time": float(anchor["end"]),
                    "timeline_start": round(visual_end, 3),
                    "duration": extension,
                    "reason": "Natural teacher-turn timing",
                }
                media_edits.append(hold)
                actions.append(hold)
                local_shift += extension
                visual_end += extension
            timeline.append({
                "turn_id": turn["id"],
                "beat_ids": turn["beat_ids"],
                "media_id": media_id,
                "source_start": float(anchor["start"]),
                "source_end": float(anchor["end"]),
                "timeline_start": round(start, 3),
                "timeline_end": round(end, 3),
                "visual_end": round(visual_end, 3),
                "duration_source": "measured" if actual is not None else "estimated",
            })
            previous_audio_end = end
            for action in turn.get("screen_actions", []):
                at = action.get("at", "anchor_start")
                when = visual_end if at == "anchor_end" else visual_start
                actions.append({**action, "turn_id": turn["id"], "media_id": media_id, "timeline_at": round(when, 3)})
            tts_segments.append({
                "id": turn["id"],
                "text": turn["text"],
                "expected_duration_seconds": estimate,
                "actual_duration_seconds": round(float(actual), 3) if actual is not None else None,
                "duration_source": "measured" if actual is not None else "estimated",
                "timeline_start": round(start, 3),
                "timeline_end": round(end, 3),
                "voice_direction": turn.get("voice_direction", voice.get("voice_role", "experienced technical instructor")),
                "pronunciations": {**voice.get("pronunciations", {}), **turn.get("pronunciations", {})},
            })
        global_base += float(item["duration_seconds"]) + local_shift

    source_duration = sum(float(item["duration_seconds"]) for item in media)
    total_holds = sum(float(edit["duration"]) for edit in media_edits)
    hold_ratio = total_holds / source_duration if source_duration else 0.0
    if hold_ratio > max_total_hold_ratio:
        raise CompileError(
            f"Automatic holds add {total_holds:.2f}s ({hold_ratio:.0%} of source); maximum ratio is "
            f"{max_total_hold_ratio:.0%}. Re-record the visual plan or reduce narration."
        )

    bridges = silence_bridge_map(narration, seen)
    silence_plan = compile_silence_plan(timeline, global_base, bridges)
    actual_voice_seconds = sum(float(turn["actual_duration_seconds"]) for turn in turns if turn.get("actual_duration_seconds"))
    active_wpm = word_count(" ".join(str(turn["text"]) for turn in turns)) / actual_voice_seconds * 60 if actual_voice_seconds else None
    maximum_wpm = float(voice.get("max_wpm", target_wpm + 15))
    if require_measured and active_wpm is not None and active_wpm > maximum_wpm:
        raise CompileError(f"Measured narration is {active_wpm:.1f} wpm; maximum is {maximum_wpm:.1f} wpm")

    timeline_doc = {
        "schema_version": "3.0",
        "duration_seconds": round(global_base, 3),
        "source_duration_seconds": round(source_duration, 3),
        "hold_seconds": round(total_holds, 3),
        "hold_ratio": round(hold_ratio, 4),
        "entries": timeline,
        "media_edits": media_edits,
    }
    write_json(root / "build/timeline.json", timeline_doc)
    write_json(root / "build/silence-plan.json", silence_plan)
    write_json(root / "build/screen-actions.json", actions)
    write_json(root / "audio/tts-manifest.json", {"schema_version": "2.0", "voice": voice, "segments": tts_segments})
    write_json(root / "build/render-manifest.json", {
        "schema_version": "2.0",
        "media": media,
        "timeline": "build/timeline.json",
        "screen_actions": "build/screen-actions.json",
        "audio_directory": "audio/turns",
        "output": "final/tutorial.mp4",
        "delivery": session.get("delivery", {"video_codec": "h264", "pixel_format": "yuv420p", "audio_codec": "aac"}),
    })
    return {
        "turns": len(turns),
        "duration_seconds": round(global_base, 3),
        "holds": len(media_edits),
        "hold_seconds": round(total_holds, 3),
        "hold_ratio": round(hold_ratio, 3),
        "measured": sum(1 for turn in turns if turn.get("actual_duration_seconds") is not None),
        "active_wpm": round(active_wpm, 1) if active_wpm is not None else None,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--require-measured", action="store_true")
    args = parser.parse_args()
    try:
        result = compile_project(args.root, require_measured=args.require_measured)
        print(json.dumps(result, indent=2))
        return 0
    except CompileError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
