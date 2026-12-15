#!/usr/bin/env python3
"""Render an alignment report (Markdown) from a manifest with verdicts.

Gate rule: PASS only if every sentence verdict == 'pass'. Any 'fail' or
'pending' blocks upload. Fixes must be recorded and neighbours rechecked.
"""
import argparse, json, sys

def fmt(t):
    return f"{int(t//60):02d}:{t%60:05.2f}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--video", default="")
    ap.add_argument("--checksum", default="")
    a = ap.parse_args()
    man = json.load(open(a.manifest))
    rows = man["sentences"]
    counts = {}
    for r in rows:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    gate = "PASS" if counts.get("pass", 0) == len(rows) else "BLOCKED"
    lines = [f"# Narration-to-screen alignment report: {man.get('title','')}", "",
             f"- Video: `{a.video}`",
             f"- SHA-256: `{a.checksum}`",
             f"- Sentences: {len(rows)}  Verdicts: {counts}",
             f"- **Gate G46: {gate}** (upload only if PASS)",
             f"- Timing method: {man.get('timing_method','')}",
             f"- Timing limits: {man.get('timing_limits','')}", "",
             "| # | Time | Sentence | Required on screen | Highlight target | Forbidden | Verdict | Notes |",
             "|---|------|----------|--------------------|------------------|-----------|---------|-------|"]
    for r in rows:
        esc = lambda s: str(s).replace("|", "/")
        lines.append(f"| {r['id']} | {fmt(r['start'])}-{fmt(r['end'])} | {esc(r['text'])} "
                     f"| {esc(r['required_on_screen'])} | {esc(r['highlight_target'])} "
                     f"| {esc(r['forbidden_visible'])} | {r['verdict']} | {esc(r['notes'])} |")
    lines += ["", "## Defects found and fixes", "",
              "List each fail, root cause, fix applied, and neighbour recheck result.", ""]
    open(a.out, "w").write("\n".join(lines) + "\n")
    print(f"gate {gate}: {counts} -> {a.out}")
    sys.exit(0 if gate == "PASS" else 2)

if __name__ == "__main__":
    main()
