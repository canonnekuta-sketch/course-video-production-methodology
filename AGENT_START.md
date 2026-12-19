# AGENT_START: topic to delivered video

Read this first. It is the ordered procedure used for Mobile Quality Engineering Masterclass lessons 4 to 9.
Then read methodology/SERIES-PLAYBOOK.md (the series decisions and precedence), and the stage document in
methodology/playbook/ for the stage you are in.

Precedence:
1. The owner's latest explicit decision.
2. Honesty and safety: never fake a run, invent a number, show a secret, or publish without his yes.
3. The numbered playbook documents (00 to 12). If PLAYBOOK.md disagrees with a numbered document, the numbered one wins.
4. PLAYBOOK.md, then artefacts/video-style-specification.md.
5. Older house skills in skills/, only where the playbook is silent.

The older skills in skills/ are kept, but they are superseded wherever they conflict with the playbook.
Each copied skill starts with a notice that names the superseded rules and what replaces them. Where a skill
and methodology/playbook disagree, methodology/playbook wins.

"The owner" is the person who approves boards, production, uploads and publishing. Only his own words count as
approval. An agent's say-so is not approval.

Lesson folder layout (copy the example):

    videos/<slug>/
      README.md
      feasibility/        real runs, repeats, sources
      teaching/           SCRIPT-MASTER.txt, TEACHING-APPROACH.md, SLIDES.md, FALLBACK.md, v1/ versions
      review/             BLIND-REVIEW.md, check_script.py
      storyboard/         boards/, world-state/, html/, frames/, src/, contact-sheet.png
      emulator/           REPORT.md, pc-runs/      (only if an emulator run is used)
      production/         voice/, build/, resources/, qc-frames/, archive/, <slug>-playable.mp4, srt, vtt, QC.md, HANDOFF.md

## Stage 0. Prepare
- Read methodology/playbook/artefacts/templates/mistakes-register-full.md (M01 to M37) and the previous lesson's QC.md.
- Read methodology/prep-brief-common.md for the prep brief used for lessons 6 to 9.
- Pull the series repo and keep the repo lesson title.
- Output: a brief that cites the at-risk register IDs.

## Stage 1. Feasibility (G01)
- Dataset-led lesson: satisfy methodology/dataset-licence-gate.md before feasibility sign-off and before any dataset download or training launch. Training video: run the ceiling-and-refusal probe (M37, G49) before training launch and lock the prediction after the probe.
- Run the real demo before writing the script, several times plus a control where needed. Save commands, versions,
  inputs, outputs and date under feasibility/. Account for every output line.
- Never claim native execution for a Python model.
- Pass: every claimed result reproduced and logged.

## Stage 2. Approvals needed early (G02, G03)
- List anything that needs the owner: emulator time on his PC, downloads, accounts, spend, uploads.
- If an emulator run helps, write teaching/FALLBACK.md from templates/FALLBACK-emulator-plan-template.md and follow
  methodology/emulator-capture-rules.md. Plan numbered checks E0 to E-last and placeholders such as [E2_RESULT].
- Pass: approvals listed with fallbacks.

## Stage 3. World-state and storyboard (G04, G05)
- Follow methodology/storyboard-gate.md.
- Inherit the previous world-state; keep canvas #FFFFFF, ink #161616, the five meaning colours, voice and delivery.
- Panels: title, diagram, one claim, plus highlight target, trigger words, forbidden visible content, transition reason.
- Optional: consider the additive flow patterns in methodology/visual-flow-patterns.md. Board real demos full screen
  on their own by default; use split screen or multi-zone staging only where side by side teaches causality or
  contrast. Declare any pattern used with the optional board fields.
- Render frames at 1920x1080 and the contact sheet; run tools/storyboard/qc_frames.py.
- Show the contact sheet. status "waiting", render_allowed false. Stop until the owner approves.
- When panels change after approval, show old next to new.
- Pass: board approved in the owner's words; frame QC passes.

## Stage 4. Script (G06, G43)
- Follow methodology/narration-rules.md and templates/script-template.txt.
- Lesson order: goal, prediction, mechanism, demo, misconception, interpretation, recap, exercise, checklist, limits.
- Write the global master first (teaching/SCRIPT-MASTER.txt), keep versions in teaching/v1/.
- Humanize the script, then run a blind critic review (templates/BLIND-REVIEW-template.md) and revise.
- Run tools/review/check_script.py. Pass: zero banned phrases, zero dashes, no invented numbers, every placeholder
  either filled from evidence or still clearly marked.

## Stage 5. Real runs for placeholders
- Run the planned emulator or PC checks only with the owner's OK and respecting emulator rules.
- Fill placeholders only from saved output. Update panels, show old next to new, keep the approved frames.

## Stage 6. Voice (G07, G42)
- Only after the board is approved and the critic pass is done.
- export LESSON_DIR=<lesson folder>. Needs FISH_API_KEY in the environment.
- cd production/voice; python3 make_turns.py; python3 gen_main.py; bash trim.sh; then asr_check.py and align.py with
  the faster-whisper Python, detached. Check suspect turns with asr_multi.py and retake slips with gen_main.py <ids>.
- Pass: every turn matches the script, explicit voice settings on every request, spend logged.

## Stage 7. Timeline, render, assemble
- Write production/build/spec.py: each step is (turn, trigger phrase, board, highlight needle, colour).
  See templates/step-spec-example-lesson-09.py.
- boards_fill.py, check_needles.py (bad 0, min clear at least 2), timeline.py, render.py, audio_caps.py.
- audio_caps.py archives the previous playable with a timestamp, muxes AAC with +faststart and writes SRT and VTT.
- Never render from a board that is not approved.

## Stage 8. QC (G01 to G49)
- Run tools/build/qc.py, monosize.py, overflow.py. Look at key frames and a contact sheet of the master.
- Fill production/QC.md from templates/QC-template.md and the full gate
  methodology/playbook/artefacts/templates/pre-publish-gate-full.md. See methodology/qc-gates.md.
- Pass: every field has evidence; bottom 200 px clear; mono text at least 22 px; captions at most 42 characters;
  about -16 LUFS and true peak at or below -1 dBTP; H.264 yuv420p + AAC + faststart.
- Mark learner-view watch items (G23 to G25) as HUMAN WATCH until a person has watched and listened.
- Failures: localized recut of the failing panels only.

## Stage 9. Resource and handoff
- Write the checklist resource and build its PDF (make_resources.py).
- Write production/HANDOFF.md from templates/HANDOFF-template.md: deliverables, numbers, rebuild sequence, open items.
- Deliver the playable (with audio), captions, checklist, QC and HANDOFF to the owner.

## Stage 10. Package and upload (only with the owner's yes)
- Follow methodology/packaging-delivery.md: stage Final and Raw, scan and OCR, upload, download back and compare sha256.
- Nothing is published, uploaded or pushed to a public repo without the owner's yes.

## Stage 11. Improve (G33, G34)
- Scorecard against the previous video; add new mistakes to the register the same day.
- If the methodology changed, update this repository (SYNC.md).
