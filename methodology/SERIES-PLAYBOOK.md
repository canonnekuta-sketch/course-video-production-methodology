# Mobile Quality Engineering Masterclass: series production playbook

Status: v2, updated 13 Dec 2026 12:15 (Africa/Windhoek, UTC+2) after the owner's decisions on look, Fish key and emulator host. Written by Course Development.
Scope: this series only. For this series the owner's playbook (below, "the playbook") and his decisions below win over Course Development house rules where they conflict. Honesty and safety rules win over everything.

Sources (all on the box):
- Playbook: `/workspace/studio/mobile-qe/playbook/big/video-production-playbook/` (00 to 12, PLAYBOOK.md, artefacts/). The 129 KB zip is the same 16 text files as the 13.4 MB zip, byte for byte; the big zip adds artefacts (scripts, templates, examples, QR whiteboard sample v4, two-memories prototype). Copies: `playbook/small/` and `playbook/big/`.
- Series repo: `/workspace/studio/mobile-qe/repo` (clone of mtjikuzu/mobile-quality-engineering-masterclass, PUBLIC), now at commit 5a55969 "Import complete mobile quality engineering production kits V1-V3": 20 lesson folders under `lessons/NN/`, HOUSE_STYLE.md, 00_MASTER_INSTRUCTIONS.md, COMPLETE_GUIDE.md, QC_GATE.md, `native/` (Android Kotlin/Espresso and iOS SwiftUI/XCTest lab, never built), `production/` (frame audit script, alignment example). See VIDEO-01-PREP.md for the series overview.
- House skills compared: faceless-course-video, instructor-narration, storyboard-gate, doodle-hand-whiteboard, technical-tutorial-production v6, house memory rules (Ink Stock, Fish Sophia, post-render-v1).

Words used in the playbook: "Canon" is the owner (Mbaunguraije). "Canon approval" means his own words, relayed as a quote. An agent's say-so is not approval.

## 0. Owner decisions in force for this series (13 Dec 2026, relayed)

1. Background is a pure white board, #FFFFFF. Vivid Paper and Ink Stock are dropped entirely. No #FAFAF7 default anywhere.
2. Video 1 goes ahead without an emulator decision. Emulator location is decided later.
3. The Fish key is available and is loaded in-process only (see section 3). Never printed, never written to a file.
4. Emulator host options on record (not touched, nothing installed): the owner's Windows desktop <owner-windows-pc> (i5-9400F, 6 cores, 16 GB, GT 1030, Windows 11 Pro, hypervisor running, Java 21 Adoptium, no Android SDK, 512 GB free; needs Android cmdline tools plus the Windows Hypervisor Platform feature, admin, maybe a reboot), or GitHub Actions emulator runners.

## 1. Precedence for this series

1. The owner's latest explicit decision (playbook 00, "Precedence").
2. Honesty and safety: never fake a run, invent a number, show a secret, publish a claim the demo did not prove. Plus standing owner constraints: no recording or timing on <excluded-build-host>; no upload, publish, repo visibility change or post without his yes; no sign-ups or payments.
3. The numbered playbook document for the stage (00 to 12). If PLAYBOOK.md disagrees with a numbered doc, the numbered doc wins.
4. PLAYBOOK.md, then artefacts/video-style-specification.md.
5. House rules from Course Development skills and memory, only where the playbook is silent.

## 2. Pipeline (stage gates, in order)

Each stage produces named evidence before the next starts (00, 03, 09, 11). Gate IDs are from 09 and artefacts/templates/pre-publish-gate-full.md.

| # | Stage | Output filed under `mobile-qe/videos/<slug>/` | Gate | Source |
|---|---|---|---|---|
| 0 | Read register M01 to M34, previous scorecards | brief cites at-risk IDs | - | 11 s1, templates/mistakes-register-full.md |
| 1 | Brief | brief.md (template 12 s1) | - | 12 s1 |
| 2 | Feasibility: run the real demo here, repeats plus a control | feasibility/ log, commands, counts, env, date | G01 | 03, 06 |
| 3 | Approval-dependent items requested early (downloads, accounts, spend, uploads) | approvals.md with dates, fallbacks | G02, G03 | 03, 10 s8 |
| 4 | World-state + storyboard (title, diagram, claim, plus highlight target, trigger word, forbidden content, transition reason) | storyboard/world-state/mobile-qe.json, boards/<slug>.json + contact sheet; owner approves | G04 | 03, 12 s2, house storyboard-gate |
| 5 | Sample frames of every panel type at final size | samples/ + overflow notes | G05, G35 | 09, 11 |
| 6 | Script: global master first, then turns; pronunciation table; banned-phrase grep zero | teaching/master-script.txt, pronunciation.md | G43 | 02, 07, TTP v6 |
| 7 | Fresh critic pass (separate context), rubric 1 to 5, fixes before voice | critic-review.md (template 12 s3) | G06 | 03 |
| 8 | Owner reads script before TTS (house decision carried from LedgerLite) | owner OK quoted | - | owner decision 2026-12 |
| 9 | Record real editor + terminal takes, event log on capture clock; verify end frames vs evidence | takes/, events.jsonl, end-frame checks | G13, G14, G16 | 06, TTP v6 |
| 10 | Voice: one Fish pass + small fixes, explicit voice params every turn | voice/ + per-turn table | G07, G42 | 07 |
| 11 | Word timing (faster-whisper 1.2.1 small.en), alignment manifest per sentence | word-timestamps.json, manifest.json | G20, G46 | 08 |
| 12 | Render from the manifest (reveals at trigger words) | master mp4 | - | 05, 08 |
| 13 | QC gate G01 to G48 with evidence, blind visual pass, learner-view watch | qc-report.md | all | 09 |
| 14 | Package: title, 2 to 3 variants, thumbnail 1280x720, description under 5000 chars, chapters from master | youtube-package.md, thumbnail.png | G26 to G32, G47 | 10 |
| 15 | Hand to owner. He uploads unlisted first. Nothing public without his yes | - | G31, G32 | 10 s6, owner rule |
| 16 | Scorecard vs previous video, register updates same day | scorecard.md | G33, G34 | 11 |

Never: render from a draft or waiting board; generate voice before the critic pass; publish with a blank gate field.

## 3. Tools on this box

| Need | Tool | Status here (13 Dec 2026) |
|---|---|---|
| Voice | Fish Audio s3-pro, Sophia ref 0efe38923c0b445ab09382e851ae1e30, speed 0.9 | Key loads in-process with `load_fish_key()` from /workspace/studio/mimo-doodle-pack/scripts/_load_fish_key.py (checked 13 Dec 12:08: set inside the Python process, not in the shell env). `fish_audio_sdk` not found in the studio venvs checked; install in a studio venv before the first voice pass (pip, free) |
| Word timing | faster-whisper 1.2.1, Systran/faster-whisper-small.en | Installed in /workspace/studio/.venv-asr and /workspace/.venv-whisper. small.en model cache not confirmed; first run may download it (playbook treats model download as an approval item, 03 and M09) |
| Alignment QC | playbook artefacts/scripts: word_align.py, build_manifest.py, sample_frames.py, trigger_frames.py, make_report.py | Present, not yet run here. Copy into mobile-qe/tools/ before first use |
| Package/audio/caption/thumbnail QC | package_validator.py, audio_qc.py, caption_qc.py, thumbnail_audit.py, shorts_candidates.py | Present, not yet run |
| MFA cross-check | Montreal Forced Aligner | Not installed. Optional per 08 ("where available") |
| Board (theory surface) | Own code. Repo ships `board.svg` + `board.dot` per lesson with fixed Graphviz paths and semantic node IDs; reveal along those paths. Pillow route: adapt artefacts/whiteboard-sample-qr/render_v4.py | google-chrome 157, ffmpeg, node, python present. Graphviz `dot` not installed (not needed: edit fills in the SVG directly) |
| Editor + terminal | VS Code with integrated terminal (06; repo HOUSE_STYLE.md agrees) | VS Code not installed on the box. Needed for video 1: install here and record on display :4 through the desktop helper |
| Encode | ffmpeg H.264 yuv420p + AAC, +faststart, 1920x1080 | Present |

## 4. Visual style: pure white board (owner decision, supersedes playbook defaults)

The theory surface is the playbook's whiteboard canvas (01, 04) on a pure white ground. By owner decision this is the series look. The playbook's "pilot, judged against a Vivid Paper version of the same segment" requirement is withdrawn because Vivid Paper is dropped. Where docs 01, 04 and 05 call Vivid Paper the house style or ask for a Vivid Paper comparison, that wording does not apply here. No Ink Stock paper, no oxide red, no warm tints, no #FAFAF7 or #E8E0D4 in frames, SVGs, thumbnails or slide source.

- Board ground #FFFFFF. Primary ink #161616.
- Five meaning colours, fixed for the whole series, legend explained at first use (repo HOUSE_STYLE.md section 3 has the same values): blue #1D4ED8 stored, remembered, input; green #047857 survives, restored, success; red #B91C1C deleted, failed, warning; orange #B45309 work actually runs, caution; purple #6D28D9 recap, key claim.
- Black plus at most two accents in any one board state, verified by pixel audit. Repo adds: the supplied concept map uses black plus blue (nodes, edges, pale blue fill) and purple (key claim); results go on separate states in green or red with black.
- Contrast on #FFFFFF (WCAG 2.x relative luminance, computed 13 Dec 2026 12:11): ink 18.10; blue 6.70; green 5.48; red 6.47; orange 5.02; purple 7.10. All five pass 4.5:1 for body text and 3:1 for large text and strokes. Smallest margin: orange 5.02.
- Accent text on its own pale tint: blue on #EFF6FF 6.16 (the tint board.dot uses). Proposed tints, not in the repo yet: green on #ECFDF5 5.21, red on #FEF2F2 5.91, orange on #FFFBEB 4.84, purple on #F5F3FF 6.48. Ink on any of these tints: 16.5 to 17.5. All pass 4.5:1.
- Tints against the white ground are only 1.04 to 1.10:1, so a box edge must come from its accent outline stroke, never from the tint alone.
- Greyscale: the five accents have similar luminance (about 25 to 41 out of 255, all dark), so in greyscale they are nearly indistinguishable from each other and from ink. Meaning must be carried by label, shape, position, icon or underline in every state. This is a hard design rule here.
- Type: clear sans-serif labels (the repo board uses DejaVu Sans; IBM Plex Sans is installed and acceptable), IBM Plex Mono for code labels. No handwriting font. Real code appears only in the real editor.
- No hand, pen, pointer, marker tip or dot. Whole-word free-flow reveals, fill before outline, stable precomputed paths revealed by arc length, round caps, supersampled. No stock doodles or clip art.
- Camera still while reading; pan or zoom only between ideas and in the final zoom-out recap (04).
- Panels about 78 percent of frame width, one idea per panel, every part labelled, values on bars, overflow audit of every state at full size.
- Bottom band: repo COMPLETE_GUIDE.md says keep the lower 200 px clear. Use 200 px for board states and demo frames (stricter than the old 160 px strip).
- Highlights: pale tint wash plus rounded outline in the item's accent, measured, starting with first content, landing on the trigger word, silent.
- Never on screen, in captions or on the thumbnail: channel handle, watermark, email, secret, token, personal path, signed-in session, notifications, episode numbers, chapter lists, AI or production talk. No em dashes. No footer brand.

## 5. Practical demos and honesty (06)

- Real editor and real terminal recorded live. Never a rendered terminal, typed fake output or pasted log.
- Feasibility first with repeats and a control; claim sized to what reproduced; record commands, versions, inputs, outputs.
- Counts are the proof. Label seconds noisy before any timing appears; never rest a claim on one timing.
- On-screen command equals evidence command flag by flag; description commands copied from the recording.
- Silent pre-roll: output visible before its result is narrated. Prediction asked while only the setup is visible.
- Substitutions disclosed on screen before the first affected run (for example a local emulator standing in for a device farm).
- Any non-real playback speed disclosed per segment in description and QC; keep demo speed-ups at or under about 2x (5.5 scorecard open item).
- Disclosure line in the description only: "Voice and typing are automated. Every run and number shown is real."
- Typing: human-paced in a real IDE (house LedgerLite decision, option a). Avoid pagers in recorded takes (M24); replace whole logical lines when editing (M25).

## 6. Voice and audio (07)

- One voice for the whole video: Fish Sophia, reference_id 0efe38923c0b445ab09382e851ae1e30, model s3-pro, speed 0.9, passed explicitly on every turn including fix turns days later. Helper fails closed if reference_id is missing (M29).
- Light direction tags [calm] and [thoughtful] as chosen by ear on 6 Dec and confirmed by the owner for LedgerLite ("s3-pro with calm and thoughtful direction tags, this sounds the best"). The playbook is silent on tags; keep them light and never inside a compound term.
- Generate after storyboard gate and critic pass only: one main pass plus small fix turns. Record script words and bytes, pass and fix counts, cost estimate and method (M21). Drafts or smoke tests may use s3-pro-free; nothing from s3-pro-free goes into a master.
- Per-turn median pitch table, listen to every join and every turn start (M29).
- Final master: about -16 LUFS integrated (within 1.5 LU), true peak at or below -1 dBTP, measured on the encoded master with audio_qc.py; record LUFS, dBTP, LRA, file name, SHA-256.
- Silences over 2.5 s explained (prediction pause or demo pre-roll); TTP v6 caps: no hold over 12 s, no silence over 20 s, total generated holds under 15 percent.
- Pronunciation table at script stage: screen form, spoken form, where. Respell only where Fish demonstrably mispronounces (02, 07). House respellings (for example CI-CD as C-I C-D) are candidates to test, not defaults. Captions and slides always show the correct written form.

## 7. Script rules (02, plus house where compatible)

Lesson arc in this order: goal (measurable success), prediction before each key result, definitions and mechanism, demonstration, misconception corrected with evidence, interpretation (what it does not prove), recap against the opening goal, practice exercise plus ordered checklist plus limits. Title and thumbnail promise delivered in the first 30 seconds.

- Lecturer standard: assume nothing; define every term and explain every screen element at or before first appearance; mechanism, not only outcome; worked example before abstraction.
- Interweave: concept, immediate demo, interpretation, next concept. No segment over 3 minutes without a practical or interpretation beat; pattern interrupt every 60 to 90 s (10 s1, G45).
- Transitions are subject logic ("this claim now needs proof"), never screen mechanics. This replaces the house "spoken handoff" wording but keeps its intent: every beat hands off to the next.
- Banned in narration and screen text (02): welcome, in this lesson, let us, here is, pause here and predict, as you can see, notice, watch, on screen are, I will point to, any mention of highlighting, outlines, layout, or how the video was made. Plus house bans: "in plain language", "by the end you will", "we are doing", "we move to". Grep before voice and in QC: zero hits (decimal "point" excepted).
- Complete sentences with verbs, varied length, no fragments or slogans, no staccato strings of tiny sentences (house instructor-narration, TTP v6). Pause only at sentence ends.
- Teach directly. No door or extended analogies (house). A brief comparison is fine only if it carries a mechanism, as in the QR sample's checksum line.
- Followable end to end: prerequisites, exact versions, installs, env vars (never values of secrets), file layout, exact commands and flags, meaning of each output line, failure points, cost.
- Never invent numbers. Every number on screen or spoken comes from the evidence log.

## 8. Alignment and captions (08)

- Sentence-level manifest before rendering (template 12 s4): scene, required_on_screen, highlight_target, forbidden_visible, trigger_word, verdict.
- Word timings from faster-whisper small.en against unchanged script wording; file matched percentage; investigate under 80 percent.
- Reveals and highlight moves at trigger-word start; never a uniform schedule.
- Captions: word-aligned SRT, lines at most 42 chars, at most 2 lines, monotonic, last cue before video end, caption_qc.py output filed. Delivered as a sidecar track (playbook route); no burned-in captions on long-form (see conflicts). Phrase-timed captions only with the owner's explicit approval.
- Frame sampling on the final master: sentence start, middle, end, both sides of cuts, trigger word plus and minus 0.35 s. Every sentence verdicted. No pass, no upload.

## 9. QC (09)

The gate G01 to G48 from artefacts/templates/pre-publish-gate-full.md is copied into qc-report.md and filled with evidence (file, timestamp, measured value, grep result, script output, watch notes). Blank field fails. Header: master file name, SHA-256, duration, date. Re-render reruns every affected item (G27).

Also required: panel-by-panel overflow audit at full size (G35), blind visual pass by a fresh reviewer with the known defect list, learner-view watch at normal speed with captions on (opening, one slide-to-demo transition, one demo result, recap), validators (package, audio, caption, thumbnail at 168 px wide), scorecard vs the previous video.

House post-render-v1 (18 questions) is folded in, not run separately: Q1 to Q6 map to G04, G35, G46 and world-state; Q4 and Q5 (paper, ink, oxide, footer) become: ground is #FFFFFF, only the five meaning colours plus #161616 ink appear, no footer brand. Q7 to Q9 (hand) and Q12 to Q14 (path tokens) are N/A or replaced by G48 rules; Q10 and Q11 map to geometry and caption band; Q15 delivery (H.264 yuv420p + AAC + faststart) kept; Q16 rewritten as "opens with goal, promise and success criteria; every beat has a subject-logic handoff"; Q17 maps to G42; Q18 kept (teach directly).

## 10. Delivery and packaging (10)

- Master: 1920x1080, 30 fps, H.264 yuv420p, AAC, +faststart. Archive the previous playable before writing a new one (house rule).
- Title: the problem or outcome the lesson proves. Thumbnail 1280x720, readable at 168 px wide, honest, no handle, house palette. 2 to 3 genuinely different variants.
- Description under 5000 chars, no greater-than sign, chapters from the final master (00:00 first, at least 3, 10 s apart), copyable commands, attribution, limits, disclosure line.
- End screen and next-video promise must match real playlist order. The owner uploads unlisted first; public only on his yes.
- Shorts: candidates only from shorts_candidates.py; any Short needs its own hook, vertical reframe, burned captions and owner approval. Not part of video 1.

## 11. Conflicts with house rules and how they were resolved

"House" means Course Development defaults. Rows marked **(owner, 13 Dec)** come from the owner's newest decisions.

| # | House rule | Playbook, repo or owner rule | Resolution for this series |
|---|---|---|---|
| C1 | Open with a spoken "Welcome to ..." plus hook and agenda | "welcome", "in this lesson", "let us", "here is" banned (02); no agenda in narration | Playbook wins. Open from the problem, then the goal and measurable success, then the first prediction. |
| C2 | Spoken handoff between beats | Transitions are subject logic, never screen mechanics | Compatible; handoffs phrased as subject reasons. |
| C3 | Ink Stock (paper #E8E0D4, ink #1A1714, oxide #9C2F16, no purple, sharp corners) | Vivid Paper, then whiteboard pilot | **(owner, 13 Dec)** Ink Stock and Vivid Paper dropped entirely. Pure white #FFFFFF board, ink #161616, five meaning colours. Supersedes my earlier provisional #E8E0D4 ground and the #FAFAF7 option. |
| C4 | Doodle-hand: photo hand rides every stroke | No hand, pen, pointer or dot | Playbook wins. Doodle-hand compositor not used. |
| C5 | Whiteboard is a house teach surface; the playbook's house look is Vivid Paper with whiteboard as a pilot judged against it | | **(owner, 13 Dec)** White board is the series look. The same-segment Vivid Paper comparison and cost-per-minute comparison are withdrawn. Learner-watch and blind-pass rules for board states stay. |
| C6 | Sub-pixel zoom on frozen panels (LedgerLite 5.1 QC) | Camera still while reading; freeze detection is diagnostic | Playbook wins. No motion on a board state being read. |
| C7 | Burned-in captions plus SRT | Word-aligned SRT track; caption band clear | Playbook wins: sidecar word-aligned SRT. Ask whether burn-in is still wanted for Udemy. |
| C8 | Captions by transcribing the voiceover | Forced alignment to known script wording | Playbook wins (word_align.py). |
| C9 | 160 px player-safe strip | Repo: lower 200 px clear | Use 200 px. |
| C10 | IntelliJ dark | Real editor, ideally VS Code | VS Code (repo HOUSE_STYLE.md agrees). |
| C11 | post-render-v1, 18 questions | Gate G01 to G48; repo QC_GATE.md has 11 items | Full G01 to G48 wins; post-render-v1 folded in; all 11 repo items are contained in it. |
| C12 | Storyboard: title, diagram, claim, world-state JSON | Adds highlight target, trigger word, forbidden content, transition reason | Merged. World-state brand block: ground #FFFFFF, ink #161616, five meaning colours. |
| C13 | Never speed up to rescue a weak take | Disclosed speed-ups allowed | Speech never sped; demo takes up to about 2x, disclosed per segment. Video 1's demo runs in well under a second, so no speed-up should be needed. |
| C14 | Footer print brand | Footer brand only, never spoken; no handle | No footer brand. |
| C15 | Shorts 20 to 35 s native 9:16 | Shorts need own hook, approval, never auto-posted | Out of scope for video 1. |
| C16 | Flagship 8 to 12 min, pain titles, generated thumbnails | Length follows teaching; repo: "Do not impose a target duration"; honest thumbnail | Playbook and repo win. No target length. Honest thumbnail. |
| C17 | Spoken subscribe / next video / playlist at the end | No channel intro or process narration | Not spoken. Owner adds the end screen in Studio. |
| C18 | Fish drafts on s3-pro-free | s3-pro, explicit params on every turn | s3-pro for every master turn. Free tier only for non-master tests. |
| C19 | Short sentences vs anti-staccato | Short sentences | Complete sentences, varied length. Not a real conflict. |
| C20 | No long silences | Prediction pauses and silent pre-rolls allowed if explained | Allowed under v6 caps. |
| C21 | Manim / HyperFrames stack | Own code | Any renderer if board rules hold. Chrome headless or Pillow. |
| C22 | **(owner, 13 Dec)** Emulator location open | Playbook: feasibility before script, substitutions disclosed | Video 1 proceeds on the Python model track, which needs no emulator. Native runs wait for the decision. |
| C23 | Repo HOUSE_STYLE.md section 3 allows warm off-white #FAFAF7 and section 4 describes Vivid Paper | **(owner, 13 Dec)** pure white only | Our working copy ignores both. Repo board.dot and board.svg files still carry #FAFAF7 (VIDEO-01-PREP.md section 10). We push nothing; the owner decides whether to update the repo. |
| C24 | Never open with "We are doing X" | Repo narration drafts use "We will use a small Python model to check the rule" in every lesson | Rewrite at script stage: state the question and the rule being checked. |
| C25 | | Repo STATUS.md and PUBLICATION.md say publication is BLOCKED (no accessible repo) | Stale: the repo exists and is public. Flag to owner; no action by us. |

Kept from the repo without conflict: Fish Sophia s3-pro 0.9 with explicit reference on every turn; unlisted upload first; word timings from actual speech; ffmpeg encode with loudnorm then measure; no fixed duration.

## 12. Mistakes register

Before every storyboard, read `playbook/big/video-production-playbook/artefacts/templates/mistakes-register-full.md` in full. Video 1 is at risk of: M03, M05, M08, M09, M13, M16, M17, M18, M20, M23, M24, M25, M26, M29, M30, M31, M33, M34. Record new mistakes the same day under a series register at `mobile-qe/register.md` (start from the playbook copy).
