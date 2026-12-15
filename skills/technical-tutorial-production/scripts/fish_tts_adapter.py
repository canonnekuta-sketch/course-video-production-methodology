#!/usr/bin/env python3
"""Synthesize or measure canonical teacher-turn audio with Fish Audio."""

from __future__ import annotations

import argparse
import importlib
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


class AdapterError(Exception):
    pass


def load_object(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise AdapterError(f"Missing file: {path}") from exc
    except json.JSONDecodeError as exc:
        raise AdapterError(f"Invalid JSON in {path}: line {exc.lineno}: {exc.msg}") from exc
    if not isinstance(value, dict):
        raise AdapterError(f"Expected JSON object: {path}")
    return value


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def audio_duration(path: Path) -> float:
    if not path.exists() or path.stat().st_size < 800:
        raise AdapterError(f"Audio is missing or implausibly small: {path}")
    try:
        result = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", str(path)],
            check=True,
            capture_output=True,
            text=True,
        )
    except FileNotFoundError as exc:
        raise AdapterError("ffprobe is required to measure TTS audio") from exc
    except subprocess.CalledProcessError as exc:
        raise AdapterError(f"ffprobe rejected audio: {path}") from exc
    duration = float(json.loads(result.stdout).get("format", {}).get("duration", 0))
    if duration <= 0:
        raise AdapterError(f"Audio has no positive duration: {path}")
    return round(duration, 3)


def adapter_config(manifest: dict[str, Any]) -> dict[str, Any]:
    voice = manifest.get("voice")
    if not isinstance(voice, dict):
        raise AdapterError("TTS manifest requires voice configuration")
    config = voice.get("provider_adapter")
    if not isinstance(config, dict) or config.get("name") not in {"fish", "fish-audio"}:
        raise AdapterError("voice.provider_adapter.name must be fish or fish-audio")
    for key in ("reference_id", "backend"):
        if not config.get(key):
            raise AdapterError(f"Fish provider adapter requires {key}")
    return config


def segment_path(root: Path, segment: dict[str, Any]) -> Path:
    relative = segment.get("audio_path") or f"audio/turns/{segment.get('id', '')}.wav"
    path = root / relative
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError as exc:
        raise AdapterError(f"Audio path escapes project root: {relative}") from exc
    return path


def update_measured_artifacts(root: Path, manifest: dict[str, Any], measurements: dict[str, dict[str, Any]]) -> None:
    segments = manifest.get("segments")
    if not isinstance(segments, list) or not segments:
        raise AdapterError("TTS manifest requires segments")
    for segment in segments:
        turn_id = segment.get("id")
        if turn_id not in measurements:
            raise AdapterError(f"No measurement for TTS segment {turn_id}")
        measured = measurements[turn_id]
        segment["audio_path"] = measured["audio_path"]
        segment["actual_duration_seconds"] = measured["actual_duration_seconds"]
        segment["duration_source"] = "measured"
        if measured.get("backend"):
            segment["backend"] = measured["backend"]
    write_json(root / "audio/tts-manifest.json", manifest)

    narration = load_object(root / "teaching/narration.json")
    turns = narration.get("teacher_turns")
    if not isinstance(turns, list):
        raise AdapterError("teaching/narration.json requires teacher_turns")
    for turn in turns:
        if turn.get("id") in measurements:
            turn["actual_duration_seconds"] = measurements[turn["id"]]["actual_duration_seconds"]
            turn["audio_path"] = measurements[turn["id"]]["audio_path"]
    write_json(root / "teaching/narration.json", narration)
    write_json(
        root / "audio/duration-report.json",
        {"schema_version": "1.0", "segments": list(measurements.values())},
    )


def measure_existing(root: Path) -> dict[str, dict[str, Any]]:
    manifest = load_object(root / "audio/tts-manifest.json")
    segments = manifest.get("segments")
    if not isinstance(segments, list) or not segments:
        raise AdapterError("TTS manifest requires segments")
    measurements: dict[str, dict[str, Any]] = {}
    for segment in segments:
        turn_id = segment.get("id")
        if not turn_id:
            raise AdapterError("Every TTS segment requires id")
        path = segment_path(root, segment)
        measurements[turn_id] = {
            "id": turn_id,
            "audio_path": str(path.relative_to(root)),
            "actual_duration_seconds": audio_duration(path),
            "backend": segment.get("backend"),
            "size_bytes": path.stat().st_size,
        }
    update_measured_artifacts(root, manifest, measurements)
    return measurements


def synthesize(root: Path, confirm_provider_call: bool, replace: bool = False) -> dict[str, dict[str, Any]]:
    if not confirm_provider_call:
        raise AdapterError("Fish synthesis requires --confirm-provider-call")
    manifest = load_object(root / "audio/tts-manifest.json")
    config = adapter_config(manifest)
    credential_env = str(config.get("credential_env", "FISH_API_KEY"))
    api_key = os.environ.get(credential_env)
    if not api_key:
        raise AdapterError(f"Environment variable {credential_env} is not set")
    for sdk_path in config.get("sdk_paths", []):
        if sdk_path and sdk_path not in sys.path:
            sys.path.insert(0, str(sdk_path))
    try:
        sdk = importlib.import_module("fish_audio_sdk")
    except ImportError as exc:
        raise AdapterError("fish_audio_sdk is not importable; configure provider_adapter.sdk_paths") from exc

    backends = [str(config["backend"]), *[str(item) for item in config.get("fallback_backends", [])]]
    speed = float(config.get("speed", 1.0))
    sample_rate = int(manifest.get("voice", {}).get("sample_rate", 44100))
    audio_format = str(manifest.get("voice", {}).get("audio_format", "wav"))
    if audio_format != "wav":
        raise AdapterError("The bundled Fish adapter currently requires WAV output")
    segments = manifest.get("segments")
    if not isinstance(segments, list) or not segments:
        raise AdapterError("TTS manifest requires segments")

    measurements: dict[str, dict[str, Any]] = {}
    with sdk.Session(api_key) as session:
        for segment in segments:
            turn_id = segment.get("id")
            text = segment.get("text")
            if not turn_id or not text:
                raise AdapterError("Every TTS segment requires id and text")
            destination = segment_path(root, segment)
            destination.parent.mkdir(parents=True, exist_ok=True)
            if destination.exists() and not replace:
                raise AdapterError(f"Refusing to replace existing audio without --replace: {destination}")
            request = sdk.TTSRequest(
                text=text,
                format="wav",
                sample_rate=sample_rate,
                reference_id=config["reference_id"],
                normalize=bool(config.get("normalize", True)),
                latency=str(config.get("latency", "normal")),
                prosody=sdk.Prosody(speed=speed),
            )
            last_error: Exception | None = None
            selected_backend: str | None = None
            for backend in backends:
                temporary = destination.with_suffix(".part.wav")
                temporary.unlink(missing_ok=True)
                try:
                    byte_count = 0
                    with temporary.open("wb") as handle:
                        for chunk in session.tts(request, backend=backend):
                            if chunk:
                                handle.write(chunk)
                                byte_count += len(chunk)
                    if byte_count < 800:
                        raise AdapterError(f"Fish returned only {byte_count} bytes for {turn_id}")
                    temporary.replace(destination)
                    selected_backend = backend
                    break
                except Exception as exc:  # provider SDK exceptions vary by version
                    last_error = exc
                    temporary.unlink(missing_ok=True)
            if selected_backend is None:
                raise AdapterError(f"Fish failed for {turn_id}: {last_error}")
            measurements[turn_id] = {
                "id": turn_id,
                "audio_path": str(destination.relative_to(root)),
                "actual_duration_seconds": audio_duration(destination),
                "backend": selected_backend,
                "speed": speed,
                "size_bytes": destination.stat().st_size,
            }
    update_measured_artifacts(root, manifest, measurements)
    return measurements


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    measure = sub.add_parser("measure")
    measure.add_argument("root", type=Path)
    synth = sub.add_parser("synthesize")
    synth.add_argument("root", type=Path)
    synth.add_argument("--confirm-provider-call", action="store_true")
    synth.add_argument("--replace", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "measure":
            result = measure_existing(args.root)
        else:
            result = synthesize(args.root, args.confirm_provider_call, args.replace)
        print(json.dumps({"segments": len(result), "measurements": result}, indent=2))
        return 0
    except (AdapterError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
