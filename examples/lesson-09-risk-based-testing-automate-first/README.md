# Lesson 9: Risk-Based Testing: What Should You Automate First? (prep, 13 Dec 2026)

Status: boards approved by the owner on 13 Dec 2026; emulator checks E0 to E6 run on the PC the same evening and all placeholders filled. render_allowed true; video produced, see production/QC.md and production/HANDOFF.md. No voice, render, upload, commit or push.

| What | Path |
|---|---|
| Script (v9, 2,587 spoken words, master 21:30 at speed 0.9, no placeholders) | teaching/SCRIPT-MASTER.txt |
| Teaching approach | teaching/TEACHING-APPROACH.md |
| Slide list | teaching/SLIDES.md |
| PC and emulator checks (E0 to E6), plan | teaching/FALLBACK.md |
| Emulator report, raw PC captures, restore read-back, ISTQB check | emulator/REPORT.md, emulator/pc-runs/ |
| Version trail | teaching/v1/ |
| Blind critic review | review/BLIND-REVIEW.md, review/check_script.py |
| Board JSON | storyboard/boards/risk-based-testing-automate-first.json |
| Contact sheet, old next to new | storyboard/contact-sheet.png, storyboard/changed-panels-old-new.png (25 frames in storyboard/frames/; approved boards kept in storyboard/frames-prev-approved/) |
| World-state | storyboard/world-state/mobile-qe.json (inherits lesson 7) |
| Sources and box runs | feasibility/ |

## Open questions for the owner
1. Show the filled panels 15 to 19 and 21 old next to new (storyboard/changed-panels-old-new.png): approved as filled, or change?
2. Produce the final lesson 9 video (voice, render)? Not started; render_allowed stays false until he says yes.
3. The official ISTQB glossary page needs a browser; its wording is paraphrased and agrees with the mirror and with astqb.org. A browser check of glossary.istqb.org is optional.
4. A fresh full-context critic pass (human or agent) is still recommended before the voice, as for lessons 5 to 7.
5. Recording note: the off-script adb input check on copy B (wrong password gives Home) is used in the script and on panels 18 and 19, so the recording must rerun it (one more emulator job).
