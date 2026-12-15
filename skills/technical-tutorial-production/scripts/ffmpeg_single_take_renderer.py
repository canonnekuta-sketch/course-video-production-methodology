#!/usr/bin/env python3
"""Plan or render one recorded take with timeline holds and teacher-turn WAVs."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


class RenderError(Exception):
    pass


MAX_AUTOMATIC_HOLD_SECONDS = 12.0
MAX_TOTAL_HOLD_RATIO = 0.15
DURATION_TOLERANCE_SECONDS = 0.25


def load_object(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise RenderError(f"Missing file: {path}") from exc
    except json.JSONDecodeError as exc:
        raise RenderError(f"Invalid JSON in {path}: line {exc.lineno}: {exc.msg}") from exc
    if not isinstance(value, dict):
        raise RenderError(f"Expected JSON object: {path}")
    return value


def safe_project_path(root: Path, relative: str) -> Path:
    path = root / relative
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError as exc:
        raise RenderError(f"Path escapes project root: {relative}") from exc
    return path


def probe_media(path: Path) -> dict[str, Any]:
    try:
        result = subprocess.run(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration:stream=codec_type,codec_name,pix_fmt,duration",
                "-of", "json", str(path),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
    except (FileNotFoundError, subprocess.CalledProcessError) as exc:
        raise RenderError(f"ffprobe rejected media: {path}") from exc
    data = json.loads(result.stdout)
    streams = data.get("streams", [])
    format_duration = float(data.get("format", {}).get("duration", 0) or 0)
    return {"format_duration": format_duration, "streams": streams}


def stream_duration(stream: dict[str, Any], fallback: float) -> float:
    value = stream.get("duration")
    return float(value) if value not in (None, "N/A", "") else fallback


def video_filter(source_duration: float, edits: list[dict[str, Any]]) -> str:
    holds: dict[float, float] = {}
    for edit in edits:
        if edit.get("type") != "hold_frame":
            raise RenderError(f"Unsupported media edit: {edit.get('type')}")
        at = float(edit.get("source_time", -1))
        duration = float(edit.get("duration", 0))
        if at < 0 or at > source_duration or duration <= 0:
            raise RenderError("Hold frame has invalid source_time or duration")
        holds[at] = holds.get(at, 0.0) + duration

    points = [0.0, *sorted(point for point in holds if 0 < point < source_duration), source_duration]
    filters: list[str] = []
    labels: list[str] = []
    index = 0
    for start, end in zip(points, points[1:]):
        if end <= start:
            continue
        base = f"v{index}"
        padded = f"vp{index}"
        filters.append(f"[0:v]trim=start={start:.6f}:end={end:.6f},setpts=PTS-STARTPTS[{base}]")
        hold = holds.get(end, 0.0)
        if hold:
            filters.append(f"[{base}]tpad=stop_mode=clone:stop_duration={hold:.6f}[{padded}]")
            labels.append(f"[{padded}]")
        else:
            labels.append(f"[{base}]")
        index += 1
    if holds.get(0.0):
        raise RenderError("A hold at source time zero is unsupported; anchor it to a visible frame")
    if source_duration in holds and labels:
        # The final segment already receives the end hold in the loop above.
        pass
    if not labels:
        raise RenderError("Source video has no renderable interval")
    if len(labels) == 1:
        filters.append(f"{labels[0]}null[vout]")
    else:
        filters.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0[vout]")
    return ";".join(filters)


def build_plan(root: Path) -> dict[str, Any]:
    render = load_object(root / "build/render-manifest.json")
    timeline = load_object(root / "build/timeline.json")
    tts = load_object(root / "audio/tts-manifest.json")
    media = render.get("media")
    if not isinstance(media, list) or len(media) != 1:
        raise RenderError("The bundled FFmpeg renderer supports exactly one source take")
    item = media[0]
    source_duration = float(item.get("duration_seconds", 0))
    if source_duration <= 0 or not item.get("path"):
        raise RenderError("Source media requires path and positive duration_seconds")
    source = safe_project_path(root, item["path"])
    if not source.exists():
        raise RenderError(f"Source media does not exist: {source}")
    source_probe = probe_media(source)
    source_videos = [stream for stream in source_probe["streams"] if stream.get("codec_type") == "video"]
    if len(source_videos) != 1:
        raise RenderError("Source take must contain exactly one video stream")
    measured_source_duration = stream_duration(source_videos[0], source_probe["format_duration"])
    if measured_source_duration <= 0:
        raise RenderError("Source video stream has no positive duration")
    if abs(measured_source_duration - source_duration) > DURATION_TOLERANCE_SECONDS:
        raise RenderError(
            f"Declared source duration {source_duration:.3f}s differs from video stream "
            f"{measured_source_duration:.3f}s"
        )

    entries = timeline.get("entries")
    segments = tts.get("segments")
    if not isinstance(entries, list) or not isinstance(segments, list) or not segments:
        raise RenderError("Timeline entries and measured TTS segments are required")
    entry_map = {entry.get("turn_id"): entry for entry in entries}
    if len(entry_map) != len(entries):
        raise RenderError("Timeline turn IDs must be unique")
    segment_ids = [segment.get("id") for segment in segments]
    if len(set(segment_ids)) != len(segment_ids) or set(segment_ids) != set(entry_map):
        raise RenderError("Timeline entries and TTS segment IDs must match exactly")
    inputs = [str(source)]
    audio_filters: list[str] = []
    audio_labels: list[str] = []
    for index, segment in enumerate(segments, start=1):
        turn_id = segment.get("id")
        entry = entry_map.get(turn_id)
        duration = segment.get("actual_duration_seconds")
        if not entry or not isinstance(duration, (int, float)) or duration <= 0:
            raise RenderError(f"TTS segment {turn_id} lacks measured timing or timeline entry")
        start = float(entry.get("timeline_start", -1))
        end = float(entry.get("timeline_end", -1))
        if start < 0 or end <= start or abs((end - start) - float(duration)) > DURATION_TOLERANCE_SECONDS:
            raise RenderError(f"Timeline duration for {turn_id} does not match measured audio")
        audio_path = safe_project_path(root, segment.get("audio_path") or f"audio/turns/{turn_id}.wav")
        if not audio_path.exists():
            raise RenderError(f"Missing TTS audio: {audio_path}")
        inputs.append(str(audio_path))
        delay = int(round(start * 1000))
        label = f"a{index}"
        audio_filters.append(
            f"[{index}:a]aformat=sample_rates=44100:channel_layouts=stereo,adelay={delay}|{delay}[{label}]"
        )
        audio_labels.append(f"[{label}]")

    duration = float(timeline.get("duration_seconds", 0))
    if duration <= 0:
        raise RenderError("Timeline requires positive duration_seconds")
    edits = timeline.get("media_edits", [])
    if not isinstance(edits, list):
        raise RenderError("Timeline media_edits must be a list")
    hold_seconds = 0.0
    holds_by_source_time: dict[float, float] = {}
    for edit in edits:
        hold = float(edit.get("duration", 0)) if isinstance(edit, dict) else 0.0
        if hold <= 0 or hold > MAX_AUTOMATIC_HOLD_SECONDS:
            raise RenderError(
                f"Generated hold {hold:.3f}s violates the non-waivable {MAX_AUTOMATIC_HOLD_SECONDS:.1f}s limit"
            )
        hold_seconds += hold
        source_time = float(edit.get("source_time", -1))
        holds_by_source_time[source_time] = holds_by_source_time.get(source_time, 0.0) + hold
    for source_time, combined_hold in holds_by_source_time.items():
        if combined_hold > MAX_AUTOMATIC_HOLD_SECONDS:
            raise RenderError(
                f"Combined hold at source time {source_time:.3f}s is {combined_hold:.3f}s; "
                f"maximum is {MAX_AUTOMATIC_HOLD_SECONDS:.1f}s"
            )
    hold_ratio = hold_seconds / source_duration
    if hold_ratio > MAX_TOTAL_HOLD_RATIO:
        raise RenderError(
            f"Generated holds add {hold_ratio:.1%} of source duration; maximum is {MAX_TOTAL_HOLD_RATIO:.0%}"
        )
    expected_visual_duration = source_duration + hold_seconds
    if abs(duration - expected_visual_duration) > DURATION_TOLERANCE_SECONDS:
        raise RenderError(
            f"Timeline is {duration:.3f}s but source plus holds is {expected_visual_duration:.3f}s"
        )
    if any(float(entry["timeline_end"]) > duration + DURATION_TOLERANCE_SECONDS for entry in entries):
        raise RenderError("A narration entry ends after the planned visual timeline")

    filters = [video_filter(source_duration, edits)]
    filters.extend(audio_filters)
    filters.append(f"anullsrc=r=44100:cl=stereo:d={duration:.6f}[bed]")
    filters.append("[bed]" + "".join(audio_labels) + f"amix=inputs={len(audio_labels) + 1}:duration=first:dropout_transition=0:normalize=0[aout]")

    output = safe_project_path(root, render.get("output", "final/tutorial.mp4"))
    delivery = render.get("delivery", {})
    command = ["ffmpeg", "-y", "-hide_banner"]
    for path in inputs:
        command.extend(["-i", path])
    command.extend([
        "-filter_complex", ";".join(filters),
        "-map", "[vout]", "-map", "[aout]",
        "-c:v", _pick_h264_encoder(), "-pix_fmt", str(delivery.get("pixel_format", "yuv420p")),
        "-crf", str(delivery.get("crf", 23)), "-preset", str(delivery.get("preset", "medium")),
        "-c:a", "aac", "-b:a", str(delivery.get("audio_bitrate", "128k")),
        "-ar", "44100", "-ac", "2", "-movflags", "+faststart",
        "-t", f"{duration:.6f}", str(output),
    ])
    return {
        "command": command,
        "output": str(output),
        "timeline_duration_seconds": duration,
        "visual_duration_seconds": round(expected_visual_duration, 3),
        "hold_seconds": round(hold_seconds, 3),
        "hold_ratio": round(hold_ratio, 4),
        "audio_segments": len(segments),
    }


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_output(path: Path, expected_duration: float) -> dict[str, Any]:
    data = probe_media(path)
    duration = data["format_duration"]
    streams = data["streams"]
    videos = [item for item in streams if item.get("codec_type") == "video"]
    audios = [item for item in streams if item.get("codec_type") == "audio"]
    if len(videos) != 1 or len(audios) != 1 or len(streams) != 2:
        raise RenderError("Rendered tutorial requires exactly one video and one audio stream")
    video_duration = stream_duration(videos[0], duration)
    audio_duration = stream_duration(audios[0], duration)
    for label, measured in (("container", duration), ("video", video_duration), ("audio", audio_duration)):
        if abs(measured - expected_duration) > DURATION_TOLERANCE_SECONDS:
            raise RenderError(
                f"Rendered {label} duration {measured:.3f}s does not match timeline {expected_duration:.3f}s"
            )
    if abs(video_duration - audio_duration) > DURATION_TOLERANCE_SECONDS:
        raise RenderError(
            f"Rendered video and audio differ by {abs(video_duration - audio_duration):.3f}s"
        )
    return {
        "schema_version": "2.0",
        "approved": True,
        "output": str(path),
        "sha256": sha256_file(path),
        "duration_seconds": round(duration, 3),
        "video_duration_seconds": round(video_duration, 3),
        "audio_duration_seconds": round(audio_duration, 3),
        "expected_duration_seconds": round(expected_duration, 3),
        "streams": streams,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("plan", "render"):
        cmd = sub.add_parser(name)
        cmd.add_argument("root", type=Path)
    args = parser.parse_args()
    try:
        plan = build_plan(args.root)
        if args.command == "plan":
            print(json.dumps(plan, indent=2))
            return 0
        output = Path(plan["output"])
        output.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(plan["command"], check=True)
        report = validate_output(output, plan["timeline_duration_seconds"])
        report_path = args.root / "final/render-report.json"
        report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(report, indent=2))
        return 0
    except (RenderError, OSError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
