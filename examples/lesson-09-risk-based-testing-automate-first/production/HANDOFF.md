# Video 09 handoff: Risk-Based Testing: What Should You Automate First?

Written 13 Dec 2026, 23:25 (Africa/Windhoek, UTC+2). Nothing uploaded or published. No repo change. Box only; no PC or emulator work in this pass.

## Deliverables
- production/09-risk-based-testing-automate-first-playable.mp4: 21:30.27, 1920x1080 H.264 yuv420p 30 fps, AAC 48 kHz, +faststart, SHA-256 2802d854d763a348b385236b926b78a7ca660fc3eed2eed11dfd486009b936f0
- production/09-risk-based-testing-automate-first.srt and .vtt: 451 cues
- production/resources/09-risk-based-testing-checklist.md and .pdf
- production/QC.md (gates, visual defects, chapters); production/qc-frames/kf-0 to kf-11; production/archive (two intermediate playables)

## Numbers
-16.0 LUFS integrated, true peak -4.1 dBFS, LRA 3.5 LU. 2,587 spoken words, 24 turns, 162 steps. Fish spend about 0.27 USD estimated (30 requests, 18,245 bytes; wallet 3.333280 to 3.024670, shared with other jobs).

## Rebuild sequence
1. voice: python3 make_turns.py; python3 gen_main.py [turn ids] (retakes: name the ids); bash trim.sh; /workspace/studio/.venv-asr/bin/python asr_check.py; /workspace/studio/.venv-asr/bin/python align.py (run detached, about 6 minutes)
2. build: python3 boards_fill.py; /workspace/studio/mobile-qe/.venv-pw/bin/python check_needles.py; python3 timeline.py; /workspace/studio/mobile-qe/.venv-pw/bin/python render.py; python3 audio_caps.py (archives any old playable first); python3 qc.py; /workspace/studio/mobile-qe/.venv-pw/bin/python make_resources.py
3. Source of truth: teaching/SCRIPT-MASTER.txt (v9) and storyboard/html (approved). Production html is build/html (fix in boards_fill.py).
4. Removed to save disk after the final was verified (all rebuildable): build/segs, build/narration-raw.wav, build/narration.wav, voice/fixed, voice/take1 (superseded takes). Kept: voice/main and voice/trim (paid raw takes), build/layers, build/video-only.mp4.

## Open
- The master runs 21:30 against the approved "about 18.8 minutes" (and the owner's about 18.5): speed 0.9 speech is near 120 words per minute. A shorter cut needs a trim of roughly 300 words and a re-voice; the owner decides.
- A person must watch and listen through the master (G23 to G25; G39 small mono text on boards 17 and 18; pacing).
- Fish reads identifiers as written ("backslash", "underscore", "dash"); decide by ear (owner rule: no respelling except QE Lab).
- The ISTQB definition is paraphrased in the script and on board 03; the owner verified the official wording separately.
- Description, thumbnail, scorecard and validators not in this brief.
