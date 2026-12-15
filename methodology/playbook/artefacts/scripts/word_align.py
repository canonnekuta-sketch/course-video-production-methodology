#!/usr/bin/env python3
"""Word-level forced alignment of narration audio to known caption text.

Canon approved the transcription model download 2026-12-11.

Method: transcribe the master audio with faster-whisper (word timestamps,
cross-attention DTW), then align the transcript tokens to the ground-truth
caption/script tokens (script wording is authoritative and never changed).
Matched script words inherit transcript word start/end; unmatched runs
(numbers written as digits, names the model mishears) are interpolated
between matched neighbours proportionally to character length. Output:
word-timestamps.json and a word-aligned SRT retaining the original cue
grouping, retimed so each cue starts at its first spoken word and ends at
its last.

Model: Systran/faster-whisper-small.en, revision
d1d751a5f8271d482d14ca55d9e2deeebbae577f, model.bin sha256
62b2a45b05ee59acb4a5341b33ee35e041395d378d418a18acfe4c9e768ee37a
(verified against the Hugging Face LFS hash at download, 2026-12-11).
Runtime: faster-whisper 1.2.1, ctranslate2 4.9.2, CPU int8.
Environment: ~/workspace/tools/word-align-venv
(pip install faster-whisper==1.2.1).

Usage:
  word_align.py --video master.mp4 --srt captions.srt \
      --out-words word-timestamps.json --out-srt captions-word-aligned.srt
"""
import argparse, difflib, json, os, re, subprocess, sys, tempfile

MODEL_REPO = "Systran/faster-whisper-small.en"
MODEL_REVISION = "d1d751a5f8271d482d14ca55d9e2deeebbae577f"


def parse_srt(path):
    text = open(path, encoding="utf-8").read().strip()
    cues = []
    for block in re.split(r"\n\s*\n", text):
        lines = [l for l in block.splitlines() if l.strip()]
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)", block)
        if not m or len(lines) < 2:
            continue
        g = [int(x) for x in m.groups()]
        start = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000
        end = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        body = " ".join(lines[2:] if lines[0].strip().isdigit() else lines[1:])
        cues.append({"start": start, "end": end, "text": body.strip()})
    return cues


def norm(tok):
    return re.sub(r"[^a-z0-9]", "", tok.lower())


def extract_wav(video, wav):
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", video, "-vn", "-ac", "1",
         "-ar", "16000", wav], check=True)


def read_wav_16k_mono(wav):
    """16 kHz mono int16 WAV to float32 array (avoids PyAV version issues
    in faster-whisper's own decoder)."""
    import wave
    import numpy as np
    with wave.open(wav, "rb") as w:
        assert w.getframerate() == 16000 and w.getnchannels() == 1
        frames = w.readframes(w.getnframes())
    return np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0


def transcribe(wav, model_size, beam=5):
    from faster_whisper import WhisperModel
    model = WhisperModel(model_size, device="cpu", compute_type="int8",
                         cpu_threads=os.cpu_count() or 4)
    segments, info = model.transcribe(
        read_wav_16k_mono(wav), language="en", beam_size=beam, word_timestamps=True,
        vad_filter=False, condition_on_previous_text=False)
    words = []
    for seg in segments:
        for w in seg.words or []:
            if norm(w.word):
                words.append({"word": w.word.strip(), "start": w.start,
                              "end": w.end, "prob": round(w.probability, 3)})
    return words, info


def align(script_tokens, transcript):
    """Return list parallel to script_tokens: (start, end, matched_bool)."""
    s_norm = [norm(t) for t in script_tokens]
    t_norm = [norm(w["word"]) for w in transcript]
    sm = difflib.SequenceMatcher(a=s_norm, b=t_norm, autojunk=False)
    result = [None] * len(script_tokens)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                tw = transcript[j1 + k]
                result[i1 + k] = (tw["start"], tw["end"], True)
        elif tag == "replace":
            # Pair up positionally inside the replaced block when lengths
            # are close; timing of a misheard word is still its timing.
            n = min(i2 - i1, j2 - j1)
            for k in range(n):
                tw = transcript[j1 + k]
                result[i1 + k] = (tw["start"], tw["end"], False)
    return result


def interpolate(script_tokens, aligned, cue_bounds):
    """Fill None entries between matched neighbours; edges use cue timing."""
    n = len(script_tokens)
    out = list(aligned)
    i = 0
    while i < n:
        if out[i] is not None:
            i += 1
            continue
        j = i
        while j < n and out[j] is None:
            j += 1
        # run [i, j)
        prev_end = out[i - 1][1] if i > 0 else cue_bounds[i][0]
        next_start = out[j][0] if j < n else cue_bounds[j - 1][1]
        if next_start <= prev_end:
            next_start = prev_end + 0.05 * (j - i)
        weights = [max(len(norm(script_tokens[k])), 1) for k in range(i, j)]
        total = sum(weights)
        t = prev_end
        for k in range(i, j):
            dur = (next_start - prev_end) * weights[k - i] / total
            out[k] = (t, t + dur, False)
            t += dur
        i = j
    # enforce monotonic, positive durations
    fixed = []
    last = 0.0
    for start, end, matched in out:
        start = max(start, last)
        end = max(end, start + 0.02)
        fixed.append((start, end, matched))
        last = start
    return fixed


def fmt_ts(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build_srt(cues, cue_word_idx, words):
    """Retime original cue grouping from word times; split overlong cues."""
    out_cues = []
    for cue, idxs in zip(cues, cue_word_idx):
        if not idxs:
            continue
        start = words[idxs[0]]["start"]
        end = words[idxs[-1]]["end"]
        text = cue["text"]
        if end - start > 8.0 and len(idxs) > 6:
            # split near middle at a clause boundary if present
            mid = len(idxs) // 2
            split = mid
            for k in range(max(2, mid - 4), min(len(idxs) - 2, mid + 5)):
                if words[idxs[k - 1]]["word"].endswith((",", ";", ":")):
                    split = k
                    break
            left = " ".join(words[i]["word"] for i in idxs[:split])
            right = " ".join(words[i]["word"] for i in idxs[split:])
            out_cues.append((start, words[idxs[split - 1]]["end"], left))
            out_cues.append((words[idxs[split]]["start"], end, right))
        else:
            out_cues.append((start, end, text))
    # no overlaps, minimum duration, small gap preserved where possible
    fixed = []
    for start, end, text in out_cues:
        if fixed and start < fixed[-1][1]:
            start = fixed[-1][1]
        end = max(end, start + 0.4)
        fixed.append([start, end, text])
    for k in range(len(fixed) - 1):
        if fixed[k][1] > fixed[k + 1][0]:
            fixed[k][1] = fixed[k + 1][0]
    lines = []
    for n, (start, end, text) in enumerate(fixed, 1):
        lines.append(f"{n}\n{fmt_ts(start)} --> {fmt_ts(end)}\n{text}\n")
    return "\n".join(lines), fixed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--srt", required=True, help="ground-truth wording SRT")
    ap.add_argument("--out-words", required=True)
    ap.add_argument("--out-srt", required=True)
    ap.add_argument("--model", default=MODEL_REPO)
    ap.add_argument("--beam", type=int, default=5)
    args = ap.parse_args()

    cues = parse_srt(args.srt)
    script_tokens, cue_word_idx, cue_bounds = [], [], []
    for cue in cues:
        toks = cue["text"].split()
        idxs = list(range(len(script_tokens), len(script_tokens) + len(toks)))
        cue_word_idx.append(idxs)
        cue_bounds.extend([(cue["start"], cue["end"])] * len(toks))
        script_tokens.extend(toks)

    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "audio.wav")
        extract_wav(args.video, wav)
        transcript, info = transcribe(wav, args.model, args.beam)

    aligned = align(script_tokens, transcript)
    timed = interpolate(script_tokens, aligned, cue_bounds)
    words = [{"word": tok, "start": round(s, 3), "end": round(e, 3),
              "matched": m}
             for tok, (s, e, m) in zip(script_tokens, timed)]

    srt_text, fixed_cues = build_srt(cues, cue_word_idx, words)

    # verification
    assert [w["word"] for w in words] == script_tokens, "wording changed"
    starts = [w["start"] for w in words]
    assert starts == sorted(starts), "word starts not monotonic"
    for k in range(len(fixed_cues) - 1):
        assert fixed_cues[k][1] <= fixed_cues[k + 1][0] + 1e-9, "cue overlap"
        assert fixed_cues[k][0] < fixed_cues[k + 1][0], "cue starts not monotonic"
    matched = sum(1 for w in words if w["matched"])
    shifts = [abs(words[idxs[0]]["start"] - cue["start"])
              for cue, idxs in zip(cues, cue_word_idx) if idxs]
    report = {
        "video": os.path.basename(args.video),
        "model": args.model,
        "model_revision": MODEL_REVISION,
        "runtime": f"faster-whisper 1.2.1, ctranslate2 4.9.2, CPU int8, beam {args.beam}",
        "audio_duration_s": round(info.duration, 2),
        "script_words": len(words),
        "transcript_words": len(transcript),
        "matched_words": matched,
        "matched_pct": round(100 * matched / max(len(words), 1), 1),
        "cues_in": len(cues),
        "cues_out": len(fixed_cues),
        "mean_abs_cue_start_shift_s": round(sum(shifts) / len(shifts), 3) if shifts else None,
        "max_abs_cue_start_shift_s": round(max(shifts), 3) if shifts else None,
        "wording_identical_to_source_srt": True,
        "monotonic_no_overlap": True,
    }
    with open(args.out_words, "w", encoding="utf-8") as f:
        json.dump({"report": report, "words": words}, f, indent=1)
    with open(args.out_srt, "w", encoding="utf-8") as f:
        f.write(srt_text)
    print(json.dumps(report, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
