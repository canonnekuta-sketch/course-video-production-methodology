# Video NN QC: <repo lesson title>

Written <date, time> (Africa/Windhoek, UTC+2). <state: uploaded or not, published or not, repo change or not>.

## Final master (G26)
- File: production/<slug>-playable.mp4
- SHA-256: <sha256>, <bytes> bytes
- 1920x1080, H.264 yuv420p, 30 fps; AAC 48 kHz; +faststart (moov before mdat)
- Duration <mm:ss>; spoken words <n>; turns <n>; steps <n>
- Captions: production/<slug>.srt and .vtt, <n> cues, max 42 characters, overlaps <n>, last cue ends <s> of <s>
- Earlier playables archived with timestamps in production/archive: <list>

## Audio (G22)
- ebur128 on the master: integrated <x> LUFS (target -16, within 1.5 LU), true peak <x> dBFS (limit -1 dBTP), LRA <x> LU
- Silences of 2.2 s or more: <timestamps and durations>, each explained (prediction pause or demo pre-roll)
- Voice: Fish s3-pro, Sophia reference 0efe38923c0b445ab09382e851ae1e30, speed 0.9, explicit on every request; requests <n>; UTF-8 bytes <n>; estimated cost and method
- Retakes: <turn ids and the slip heard>
- Listening check: faster-whisper small.en transcript compared with the script; alignment matched <n> of <n> words (<pct>%)

## Frame checks (1 fps scan)
- Bottom 200 px clear in every frame: <failures>
- Corners white; near-blank frames: <n>
- Static stretches of 10 s or more (diagnostic, G10): <list>, longest <s>
- Mono and code text: smallest <px> (must be at least 22 px)
- Highlights: every step at least 2 px clear on all sides: <result from check_needles.py>
- Em or en dashes: <files>; user path or handle: <files>; banned phrases: <hits>
- Key frames reviewed by eye: production/qc-frames/

## Visual QC notes (defects seen)
1. <defect, where, and whether it was fixed or left for the owner>

## Gate G01 to G48
Copy the gate from methodology/playbook/artefacts/templates/pre-publish-gate-full.md and fill every evidence field.
A blank evidence field fails. methodology/qc-gates.md lists the 48 items in short form.

| Gate | Result | Evidence |
|---|---|---|
| G01 Demo feasibility | | |
| ... | | |
| G48 Whiteboard hybrid | | |

## Mistakes (the at-risk ones)
- <register id>: <what was checked>

## Production fixes to the approved boards
1. <fix, and why it adds no new claim>

## Draft chapters (G29)
<mm:ss chapter; ...>
