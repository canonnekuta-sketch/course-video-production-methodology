#!/usr/bin/env python3
"""Sample frames either side of highlight trigger words (word-level gate).

For every manifest sentence row carrying a `trigger_word` (the spoken word
at which a reveal or highlight move must happen), look the word up in
word-timestamps.json inside the sentence's time range and extract frames
just before and just after its spoken start. The reviewer verdicts: before
frame must not yet show the revealed item / moved highlight (no spoiler),
after frame must show it with the highlight on the exact narrated item.

Rows without trigger_word are reported, not sampled: future storyboards
must name a trigger word for every reveal/highlight move.

Usage:
  trigger_frames.py --video master.mp4 --manifest alignment-manifest.json \
      --words word-timestamps.json --outdir alignment-trigger-frames
"""
import argparse, json, os, re, subprocess, sys


def norm(tok):
    return re.sub(r"[^a-z0-9]", "", tok.lower())


def extract(video, t, out):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{max(t, 0):.3f}",
                    "-i", video, "-frames:v", "1", "-q:v", "3", out],
                   check=True)


def contact_sheet(frames, labels, out, cols=4):
    if not frames:
        return
    rows = (len(frames) + cols - 1) // cols
    # old ffmpeg xstack grid needs inputs == cols*rows exactly; pad by
    # repeating the last frame
    while len(frames) < cols * rows:
        frames.append(frames[-1]); labels.append("")
    inputs = []
    for f in frames:
        inputs += ["-i", f]
    filt = []
    for i, label in enumerate(labels):
        safe = label.replace("'", "").replace(":", " ")[:60]
        filt.append(f"[{i}:v]scale=480:-1,drawtext=text='{safe}':x=8:y=8:"
                    f"fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6[v{i}]")
    stack_inputs = "".join(f"[v{i}]" for i in range(len(frames)))
    filt.append(f"{stack_inputs}xstack=inputs={len(frames)}:"
                f"grid={cols}x{rows}[sheet]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs,
                    "-filter_complex", ";".join(filt),
                    "-map", "[sheet]", "-frames:v", "1", out], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--words", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--offset", type=float, default=0.35)
    ap.add_argument("--max-sample", type=int, default=0,
                    help="cap sampled triggers, evenly spaced (spot check)")
    args = ap.parse_args()

    manifest = json.load(open(args.manifest, encoding="utf-8"))
    rows = manifest["sentences"] if isinstance(manifest, dict) else manifest
    words = json.load(open(args.words, encoding="utf-8"))["words"]
    os.makedirs(args.outdir, exist_ok=True)

    if args.max_sample:
        trig_rows = [r for r in rows if r.get("trigger_word")]
        if len(trig_rows) > args.max_sample:
            step = len(trig_rows) / args.max_sample
            keep = {trig_rows[int(i * step)]["id"] for i in range(args.max_sample)}
            for r in rows:
                if r.get("trigger_word") and r["id"] not in keep:
                    r = dict(r); r.pop("trigger_word", None)
            rows = [r if (not r.get("trigger_word") or r["id"] in keep)
                    else {k: v for k, v in r.items() if k != "trigger_word"}
                    for r in rows]
    sampled, missing_trigger, not_found = [], [], []
    frames, labels = [], []
    for row in rows:
        trig = row.get("trigger_word")
        if not trig:
            missing_trigger.append(row["id"])
            continue
        occ = int(row.get("trigger_occurrence", 1))
        hits = [w for w in words
                if norm(w["word"]) == norm(trig)
                and row["start"] - 2.5 <= w["start"] <= row["end"] + 2.5]
        if len(hits) < occ:
            not_found.append((row["id"], trig))
            continue
        t = hits[occ - 1]["start"]
        for tag, ft in (("before", t - args.offset), ("after", t + args.offset)):
            out = os.path.join(args.outdir,
                               f"s{row['id']:03d}-{norm(trig)}-{tag}.jpg")
            if not os.path.exists(out):
                extract(args.video, ft, out)
            frames.append(out)
            labels.append(f"s{row['id']} {trig} {tag} {ft:.1f}s")
        sampled.append({"sentence": row["id"], "trigger_word": trig,
                        "word_start": t, "highlight_target":
                        row.get("highlight_target", "")})

    for i in range(0, len(frames), 12):
        contact_sheet(frames[i:i + 12], labels[i:i + 12],
                      os.path.join(args.outdir, f"trigger-sheet-{i // 12 + 1:02d}.jpg"))

    report = {"sampled": sampled, "rows_without_trigger_word": missing_trigger,
              "trigger_not_found": not_found}
    with open(os.path.join(args.outdir, "trigger-report.json"), "w") as f:
        json.dump(report, f, indent=1)
    print(f"sampled {len(sampled)} trigger words; "
          f"{len(missing_trigger)} rows without trigger_word; "
          f"{len(not_found)} triggers not found in word timings")
    return 0 if not not_found else 1


if __name__ == "__main__":
    sys.exit(main())
