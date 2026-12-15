# Worked example: lesson 09, Risk-Based Testing: What Should You Automate First?

This is the latest finished lesson of the Mobile Quality Engineering Masterclass and the reference for the
quality level. Files are copied from the studio lesson folder without edits, except that PC and machine names
were replaced by placeholders such as <owner-windows-pc>.

## Where the finished media is
- Drive folder: https://drive.google.com/drive/folders/1RqunVZ9ss83wHMbETYCdGZpj2ZdApN_R
- Series Drive folder: https://drive.google.com/drive/folders/1Ocl2deRjfv6Q4LxPKFedrZdrFOGp28fv
- Master: 21:30.27, SHA-256 2802d854d763a348b385236b926b78a7ca660fc3eed2eed11dfd486009b936f0
- The owner chose to keep lesson 9 at 21:30.

## What is included
| Folder | Contents |
|---|---|
| teaching/ | SCRIPT-MASTER.txt (v9, with pronunciation table), TEACHING-APPROACH.md, SLIDES.md, FALLBACK.md (emulator plan), v1/ script versions from first draft to critic pass |
| review/ | BLIND-REVIEW.md, check_script.py |
| storyboard/ | boards JSON (approved and previous approved), world-state, html for all 25 frames, src/ frame generator, contact sheet, old next to new sheet, 7 representative frames |
| feasibility/ | box runs of the Python model and exercises, sources |
| emulator/ | REPORT.md and pc-runs/ E0 to E6 (Windows user path already redacted to %USERNAME%) |
| production/ | QC.md (gate G01 to G48 filled), HANDOFF.md (rebuild sequence), captions srt and vtt, checklist md, build/ scripts, spec.py and html, voice/ scripts, turns and logs, 12 QC key frames |

## What is left out
- The playable mp4, video-only.mp4, all wav takes, build/layers (157 PNGs), the other storyboard frames and the
  checklist PDF: large media. They are in the Drive folder (Raw zips) or rebuildable.
- production/voice/asr-raw.json was left out as a transcription log; QC.md summarises it.

## How to read it
1. teaching/TEACHING-APPROACH.md for the angle and the lesson order.
2. storyboard/boards/*.json and storyboard/contact-sheet.png for the approved board.
3. teaching/SCRIPT-MASTER.txt and review/BLIND-REVIEW.md for script and review.
4. production/build/spec.py for how narration phrases map to boards and highlights.
5. production/QC.md for the filled gate and the defects found.
6. production/HANDOFF.md for the rebuild sequence.

## Known open items recorded by the lesson
A person still had to watch and listen through the master (G23 to G25). Description, thumbnail, scorecard and
validators were open (G28, G30, G33, G47).
