# Video 09 QC: Risk-Based Testing: What Should You Automate First?

Written 13 Dec 2026, 23:25 (Africa/Windhoek, UTC+2). Not uploaded, not published, no repo change, no PC or emulator work in this production pass (box only; the existing PC captures of 13 Dec 2026 were used).

## Final master (G26)
- File: production/09-risk-based-testing-automate-first-playable.mp4
- SHA-256: 2802d854d763a348b385236b926b78a7ca660fc3eed2eed11dfd486009b936f0, 48,009,685 bytes
- 1920x1080, H.264 yuv420p, 30 fps; AAC 48 kHz stereo about 189 kb/s; +faststart (moov before mdat)
- Duration 21:30.27 (1290.27 s); speech at speed 0.9. This is longer than the "about 18.8 minutes" estimate for script v8: that estimate used lesson 5's rate of 137.5 words per minute, and speed 0.9 speech runs near 120 words per minute (lesson 7 ran 2,398 words in 19:30). The script is 2,587 spoken words plus three 3 s prediction pauses.
- Captions: production/09-risk-based-testing-automate-first.srt and .vtt, 451 cues, max 42 characters, one line, no overlaps, none longer than 7 s, last cue ends 1288.78 s, sidecar only
- Earlier renders in this pass were archived with timestamps in production/archive (two intermediate playables, 22:53 and 23:04 file times). No earlier published playable existed.
- Build: production/build (spec.py, timeline.py, render.py, render_html.py, boards_fill.py, check_needles.py, audio_caps.py, qc.py, make_resources.py, monosize.py, overflow.py); voice: production/voice

## Audio (G22)
- ebur128 on the master: integrated -16.0 LUFS, LRA 3.5 LU, true peak -4.1 dBFS (limit -1 dBTP): pass. loudnorm target I=-16, TP=-1.5 (input measured -17.30 LUFS).
- Silences of 2.2 s or more: 166.7 s, 585.3 s and 743.3 s (each 3.0 s). These are the three prediction pauses. No others.
- Voice: Fish s3-pro, Sophia reference 0efe38923c0b445ab09382e851ae1e30, speed 0.9, explicit on every request, [calm] and [thoughtful] tags, 24 whole-paragraph turns (one forced split after the second-prediction question). 30 requests in total: 24 main, plus retakes of t03 (twice), t04, t13, t16 and t17, 18,245 UTF-8 bytes, estimated 0.27 USD at 15 USD per million bytes (the shared wallet fell from 3.333280 to 3.024670, which also includes other jobs on the account). 0 request errors. Key loaded in-process by load_fish_key(), never printed, found in 0 files.
- Retakes (slips heard by small.en): t03 "In the In the" (then "In the the", so the sentence was reworded to "In ISTQB terms, it is a test approach in which"), t04 a stray "highest?", t13 a doubled "1. 1.", t16 "Copy copy", t17 missing words in the Gradle paragraph. Each retake was checked with two decoder settings; t17's "A P K" was confirmed by transcribing the slice alone.
- Fish text equals the script; only QE Lab is spoken as "Q E Lab". Identifiers are read as written by Fish (ASR heard C:\qe-l9 as "c colon backslash qe dash l nine", qe_api34 as "qe underscore api thirty four", and the adb flags with "dash"). "5 x 4 = 20" is spoken as "five times four equals twenty".
- Listening check: faster-whisper small.en transcript of every turn (voice/asr-raw.json) compared with the script: no missing, doubled or wrong words; remaining differences are ASR spellings (second as "two", judgment as "judgement", sign-in as "signin", "valid login", "okay" for OK, "a db" for adb, "8th"). Alignment matched 2,418 of 2,587 words (93.5%), the rest interpolated (turn t14 is 71%, because five numeric lines are read as words; its trigger phrases all matched). A person has not yet listened through the master.

## Frame checks (1 fps scan, 1,290 frames)
- Bottom 200 px clear (all white) in every frame: 0 failures. Corners white in every frame. No near-blank frames.
- Static stretches of 10 s or more (diagnostic, G10): 145 to 155, 257 to 268, 449 to 461, 610 to 621, 653 to 668, 827 to 839, 1084 to 1100 and 1109 to 1125 s. Longest 16 s. Eight extra highlight steps were added to break up two earlier stretches of 30 s and 23 s. The remaining ones are boards waiting for the next trigger phrase, and the goal-check rows (one row is one element).
- Mono and code text on every demo panel is 22 px or larger (board 05 was 21 px in the approved board and was raised to 22 px, with wider code panels). Smallest: 22 px on boards 05, 17 and 18.
- Highlights: placed from the rendered ink of the target, with a 3 px border in the gap between the target and its neighbours. Every one of the 162 steps has at least 2 px clear on all sides of target ink, neighbour lines and panel borders (9 tight mono lines use a 2 px border). None touches a neighbouring line or a border. This fixes the lesson 7 defects.
- No em or en dashes in script, captions, boards, resource or docs. No Windows user path, user name or handle: the scan flags pc-runs/E0 and E1 only because of the redacted form C:\Users\%USERNAME%\... (the sanctioned redaction). Banned phrases in the spoken text: 0 (welcome, in this lesson, let us, here is, as you can see, notice, watch, video, production talk). Digits in spoken text: 136 (standard written forms, owner rule). Words: 2,587.
- Key frames: production/qc-frames/kf-0 to kf-11 (code walk, exit status, lab copy, install, copy A error and Got lines, copy B, interpretation, goal check, build) and a 36-frame contact sheet reviewed by eye.

## Visual QC notes (defects seen)
1. Spoken length 21:30 against the approved "about 18.8 minutes" (speed 0.9). The owner asked for about 18.5 minutes of script; a shorter master needs another trim and a re-voice.
2. Long Espresso lines on boards 17 and 18 are shortened with "..." (marked on the panel). Mono text on those panels is 22 px, small on a phone (G39, HUMAN WATCH).
3. Goal-check board 21: one row is one element, so the three highlights are whole rows; two static stretches of 16 s remain there.
4. Board 12 and 17 highlights on single mono lines use a 2 px border where the gap to the next line is 6 px.
5. Board 16 and 05 show the serial emulator-5554 and the PC path C:\qe-l9 as typed; narration reads them as written.
6. Board 03 says "ISTQB wording, paraphrased"; the owner verified the official glossary entry separately (https://glossary.istqb.org/en_US/term/risk-based-testing), which the checklist cites. The script stays paraphrased.

## Gate G01 to G48
| Gate | Result | Note |
|---|---|---|
| G01 Demo feasibility | Pass | emulator/REPORT.md (E0 to E6), restore read-back equal to E0, sha 4b462dd0...b8d5 |
| G02, G03 Approvals, upload account | Pass / not applicable | boards approved 13 Dec 2026; production approved ("Yes, produce lesson 9"); no upload |
| G04 Storyboard gate | Pass | approved 25 frames kept; one production fix (board 05 code size) |
| G05 Sample frames at final size | Pass | every step rendered 1920x1080; 36-frame sheet reviewed |
| G06 Fresh script critic | Pass with limit | one full-context re-read of v8 before voice; two real fixes (ISTQB sentence reworded, UI spelled out at first use); not a human critic |
| G07 Voice after gates | Pass | voice made after the critic and the E runs |
| G08 No secrets or session | Pass | key in-process, 0 files |
| G09 Slides locked still | Pass | stills only; only highlights change |
| G10 Freeze detection | Pass (diagnostic) | list above, longest 16 s |
| G11 Palette | Pass | white ground, five meaning colours (blue input, green success, red failed, orange runs, purple recap), one highlight at a time |
| G12 Panels sparse | Pass | |
| G13 Real recordings | Pass with disclosure | demo panels are typeset text of real PC output (pill "Real output, PC, 13 Dec 2026"), not editor or terminal captures |
| G14 Takes verified | Pass | E1 matched the box runs; copy A and copy B installed APK sha equals built APK; whole-class cross-check OK (3 tests) |
| G15 Claims backed by a run or source | Pass | numbers on screen are in pc-runs, REPORT.md or feasibility/sources/SOURCES.md; ratings are labelled invented |
| G16 Command matches evidence | Pass | commands are the ones run in C:\qe-l9 |
| G17 Substitutions disclosed | Pass | one emulator, two hand-edited copies, playback not tested: said in goal and limits |
| G18 Playback speed | Pass | no motion footage |
| G19 Stable callouts | Pass | |
| G20 Captions word-aligned | Pass | 93.5% matched, rest interpolated; captions use the script's written forms |
| G21 Captions vs master | Pass | |
| G22 Audio | Pass | -16.0 LUFS, -4.1 dBFS true peak |
| G23 to G25 Learner-view watch | Partial, HUMAN WATCH | frame and contact-sheet checks only; a person must watch and listen through |
| G26, G27 Master, re-render | Pass | previous renders archived with timestamps |
| G28 Description, G30 Thumbnail | Open | not in this brief |
| G29 Chapters | Pass (draft) | below |
| G31, G32 Upload, publishing | Not applicable | nothing uploaded |
| G33 Scorecard, G34 Register | Open | |
| G35 Overflow audit | Pass | bottom 200 px clear in all frames; box overflow scan clean |
| G36 Goal at start, checked at end | Pass | board 02, board 21 |
| G37 No assumed knowledge | Pass | risk, impact, likelihood, ordinal, tuple, loop, lambda, APK, Gradle, adb, flag, package name defined at first use; exit status, flakiness, commit, cadence defined |
| G38 Highlight follows narration | Pass | each highlight 0.12 s before its trigger phrase; 162 steps |
| G39 Slide content for learning | Pass, HUMAN WATCH | mono text 22 px or larger; long lines shortened on boards 17 and 18 |
| G40 No production detail | Pass | |
| G41 Series framing | Pass | links to lessons 3, 6 and 7 |
| G42 One voice | Pass | |
| G43 Banned phrases | Pass | 0 |
| G44 Reproducible | Pass | resources/09-risk-based-testing-checklist.md and .pdf, boards 23a and 23b |
| G45 Theory and practice interwoven | Pass | first demo panel at 2:49 |
| G46 Sentence alignment | Pass | steps keyed to phrases in the aligned words |
| G47 Validators | Partial | package and thumbnail validators not run |
| G48 Whiteboard hybrid | Not applicable | still slides, no hand, no pointer |

## Mistakes (the at-risk ones)
- M09 model download: small.en already cached.
- M13 rerun and compare: not repeated in this pass (box only by brief); the E runs of 13 Dec 2026 are the evidence. The adb wrong-password check on copy B (E5x) is a single run.
- M20, M33, M34 personal paths and secrets: neutral folder C:\qe-l9, %USERNAME% redaction in pc-runs, 0 hits other than the redaction form.
- M21 voice spend: recorded above. M29 voice params: explicit on every request.
- HUMAN WATCH: pacing and tone can only be confirmed by listening.

## Production fixes to the approved boards
1. Board 05 code text 21 px raised to 22 px; code panels widened from 1100 to 1180 px and the read-on panel narrowed to 600 px.
2. Highlights placed from rendered ink (render_html.py) instead of the element box.
3. Spec adds eight highlight steps (t17 board 16, t20 board 20) to break up long static stretches.

## Draft chapters (G29)
0:00 Which behaviour first; 0:37 Goal; 1:17 Five terms; 2:17 First prediction; 2:49 Environment and code; 3:38 The run; 4:53 The answer; 5:23 Where ratings come from; 6:02 Choose the layer; 7:02 Feasibility and cadence; 8:11 A limit of the product; 9:15 Saved data lost ranks fourth; 9:48 QE Lab and the third prediction; 10:10 Build; 11:09 Install and run one test; 12:26 Copy A; 14:24 Copy B; 15:31 What one passing test proves; 16:35 Two beliefs; 17:41 Goal check; 18:46 Practice; 19:46 Checklist; 20:43 Limits
(From the timeline's turn starts; the chapter marks are approximate: some start a few seconds after the first words of their paragraph.)
