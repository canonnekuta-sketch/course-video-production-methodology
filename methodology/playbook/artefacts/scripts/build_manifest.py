#!/usr/bin/env python3
"""Build a sentence-level narration-to-screen alignment manifest.

Inputs: an SRT (phrase-timed captions derived from narration turn timings)
and optionally the narration script. Sentences are reconstructed by merging
SRT cues until terminal punctuation. Sentence start/end come from cue
boundaries; with --video, boundaries are refined to the nearest silence
detected in the audio track (energy/silence analysis, no model download).

Output: JSON manifest with one row per sentence: id, start, end, text,
spoken_numbers, required_on_screen (to fill), highlight_target (to fill),
forbidden_visible (to fill), scene (to fill), verdict (pending).
Rows with empty required/highlight fields are NOT passable: the reviewer
must fill them from the storyboard before frame checks count as evidence.
"""
import argparse, json, re, subprocess, sys

NUM_WORDS = ("zero one two three four five six seven eight nine ten eleven twelve "
             "thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty "
             "thirty forty fifty sixty seventy eighty ninety hundred thousand million").split()

def parse_srt(path):
    text = open(path, encoding="utf-8").read().strip()
    cues = []
    for block in re.split(r"\n\s*\n", text):
        lines = [l for l in block.splitlines() if l.strip()]
        if len(lines) < 2:
            continue
        m = re.search(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)", block)
        if not m:
            continue
        g = [int(x) for x in m.groups()]
        start = g[0]*3600 + g[1]*60 + g[2] + g[3]/1000
        end = g[4]*3600 + g[5]*60 + g[6] + g[7]/1000
        body = " ".join(lines[2:] if lines[0].isdigit() else lines[1:])
        cues.append((start, end, body.strip()))
    return cues

def sentences_from_cues(cues):
    rows, buf, start = [], "", None
    for s, e, body in cues:
        if start is None:
            start = s
        buf = (buf + " " + body).strip()
        # sentence ends at terminal punctuation not part of a decimal/abbrev
        while True:
            m = re.search(r"[.!?](?=\s|$)", buf)
            if not m:
                break
            sent = buf[:m.end()].strip()
            rest = buf[m.end():].strip()
            # interpolate end time by character share of this cue span
            frac = len(sent) / max(len(buf), 1)
            end = s + (e - s) * frac if rest else e
            rows.append({"start": round(start, 3), "end": round(end, 3), "text": sent})
            buf, start = rest, (end if rest else None)
            if not rest:
                break
    if buf:
        rows.append({"start": round(start or 0, 3), "end": round(cues[-1][1], 3), "text": buf})
    return rows

def silences(video):
    """Return list of (start,end) silence spans from ffmpeg silencedetect."""
    p = subprocess.run(["ffmpeg", "-i", video, "-af", "silencedetect=noise=-35dB:d=0.25",
                        "-f", "null", "-"], capture_output=True, text=True)
    spans, cur = [], None
    for line in p.stderr.splitlines():
        m = re.search(r"silence_start: ([\d.]+)", line)
        if m: cur = float(m.group(1))
        m = re.search(r"silence_end: ([\d.]+)", line)
        if m and cur is not None:
            spans.append((cur, float(m.group(1)))); cur = None
    return spans

def refine(rows, spans, tol=1.5):
    """Snap sentence boundaries to nearest silence midpoint within tol."""
    mids = [(a+b)/2 for a, b in spans]
    for r in rows:
        for key in ("start", "end"):
            near = [m for m in mids if abs(m - r[key]) <= tol]
            if near:
                r[key] = round(min(near, key=lambda m: abs(m - r[key])), 3)
    rows.sort(key=lambda r: r["start"])
    for a, b in zip(rows, rows[1:]):
        if a["end"] > b["start"]:
            a["end"] = b["start"]
    return rows

def spoken_numbers(text):
    toks = re.findall(r"[A-Za-z]+|\d+(?:\.\d+)?", text.lower())
    return [t for t in toks if t in NUM_WORDS or re.fullmatch(r"\d+(\.\d+)?", t)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--srt", required=True)
    ap.add_argument("--video", help="refine boundaries against audio silences")
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    a = ap.parse_args()
    cues = parse_srt(a.srt)
    if not cues:
        sys.exit("no cues parsed")
    rows = sentences_from_cues(cues)
    method = "SRT cue boundaries (phrase-timed captions from turn timings)"
    if a.video:
        spans = silences(a.video)
        if spans:
            rows = refine(rows, spans)
            method += f"; boundaries snapped to {len(spans)} detected silences (ffmpeg silencedetect -35dB/0.25s)"
    out_rows = []
    for i, r in enumerate(rows, 1):
        out_rows.append({
            "id": i, "start": r["start"], "end": r["end"], "text": r["text"],
            "spoken_numbers": spoken_numbers(r["text"]),
            "scene": "", "required_on_screen": "", "highlight_target": "",
            "forbidden_visible": "", "verdict": "pending", "notes": ""})
    manifest = {"title": a.title, "timing_method": method,
                "timing_limits": "Sentence boundaries approximate spoken boundaries; "
                                 "word-level timing needs a transcription/forced-alignment "
                                 "model, which requires Canon approval to download. "
                                 "Frame checks use start/mid/end samples, so sub-second "
                                 "highlight lag inside a sentence can still hide; sample "
                                 "either side of every highlight move to cover it.",
                "sentences": out_rows}
    json.dump(manifest, open(a.out, "w"), indent=1, ensure_ascii=False)
    print(f"{len(out_rows)} sentences -> {a.out}")

if __name__ == "__main__":
    main()
