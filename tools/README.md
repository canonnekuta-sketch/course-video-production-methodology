# Tools

Scripts copied from the lesson 09 production (the latest lesson), lesson 09 storyboard and review folders,
lesson 01 voice helper, the shared studio scripts, and the Drive upload folder. Copies in tools/ differ from the
lesson originals only where a hardcoded box path was replaced by LESSON_DIR, a lesson slug, or a command
argument, and where the Fish key loader was replaced by the environment-variable template.
The unchanged originals are in examples/lesson-09-risk-based-testing-automate-first/.

## Paths
- Set LESSON_DIR to the lesson folder (the one holding teaching/, storyboard/ and production/), or run from
  inside it. Set LESSON_SLUG if the folder name is not the slug used in file names
  (for example 09-risk-based-testing-automate-first).
- Lesson-specific files stay in the lesson: production/build/spec.py (step list), storyboard/src/build_frames.py
  (frame drawing), production/build/boards_fill.py fixes. Copy them from the example and adapt.

## Environments used on the studio box
| Need | Interpreter or program |
|---|---|
| Playwright HTML rendering, highlight placement, PDF | a Python with playwright and Chrome (studio: mobile-qe/.venv-pw) |
| faster-whisper small.en, numpy, PIL | a Python with faster-whisper 1.2.1 (studio: studio/.venv-asr) |
| OCR | a Python with rapidocr_onnxruntime, plus pdftoppm |
| Storyboard frame screenshots | google-chrome headless |
| Encode, loudness, frame scans | ffmpeg and ffprobe (use -nostdin in loops) |
| Fonts | IBM Plex Sans, IBM Plex Mono |

The box has limited memory and no swap: run heavy steps one at a time, detached with nohup for long jobs.

## Voice (tools/voice)
| Script | Use |
|---|---|
| fishlib.py | Fish TTS request with explicit Sophia reference, s3-pro and speed 0.9; credit() reads the wallet. Imports shared/fish_key.py. |
| make_turns.py | Build production/voice/turns.json from teaching/SCRIPT-MASTER.txt: one turn per paragraph, tags, respelling. Lesson 09 specific lists (THOUGHT, FORCE) must be edited per lesson. |
| gen_main.py [turn ids] | Generate main takes, or retake named turns. Logs spend to spend-log.jsonl. Needs FISH_API_KEY. |
| trim.sh | Re-mux Fish wavs (stream headers report a wrong length) and trim edge silence. |
| asr_check.py | Transcribe every trimmed turn to asr-raw.json for the listening check. |
| asr_multi.py <turn ids> | Compare each turn with the script under two decoder settings. |
| align.py | Word timestamps aligned to the script words, gaps interpolated; prints matched percentage. |

Order: make_turns, gen_main, trim, asr_check, asr_multi on suspect turns, align. Run align detached; it takes minutes.

## Build (tools/build)
| Script | Use |
|---|---|
| boards_fill.py | Copy approved storyboard/html into production/build/html and apply production fixes. Lesson specific. Clears build/html first. |
| check_needles.py | Every spec needle found, unambiguous, highlight at least 2 px clear. Writes placement.json. |
| dump.py | Print visible text of each storyboard HTML. |
| timeline.py | Turn start times and trigger-phrase step times from word timestamps. |
| render_html.py | Playwright renderer and ink-based highlight placement (library used by the others). |
| render.py [--plan or --stills] | Render each step still, encode segments, concat to build/video-only.mp4, write segments.json. |
| audio_caps.py | Place turns, two-pass loudnorm to -16 LUFS, archive old playable, mux AAC +faststart, write SRT and VTT. |
| qc.py | Master checks: streams, faststart, bottom band, corners, blank frames, static stretches, sha256, dashes, paths, key leak (if FISH_API_KEY is set), banned phrases, captions, loudness, silences. |
| monosize.py | Smallest mono font per board (must be at least 22 px). |
| overflow.py | Content overflowing its box or below y 880. |
| make_resources.py [md] | Checklist markdown to PDF. |

Order: boards_fill, check_needles, timeline, render, audio_caps, qc, make_resources.

## Storyboard (tools/storyboard)
contact_sheet.py, changed_panels.py (old next to new) and qc_frames.py. contact_sheet.py and changed_panels.py
carry lesson 09 titles and panel lists; edit them per lesson.

## Review (tools/review)
check_script.py <script>: word count, placeholders, banned phrases, dashes. Code indexes such as [1] are reported
as placeholders; check them by eye.

## Delivery (tools/delivery)
| Script | Use |
|---|---|
| stage_drive.py <videos root> <output root> <lessons.json> | Build stage-NN/Final and Raw with the 95 MB split rule, path redaction and raw-voice README. Re-staging lesson 09 reproduced the uploaded package file lists. |
| privacy_scan.py <folder or file> ... | Secrets, tokens, Windows user paths, emails, box paths, zip contents. PRIVACY_NAMES adds private names. Exit 1 on hits. |
| ocr_extract.py <folder> [tmp] [out.jsonl] | OCR images, PDF pages, zip contents and sampled video frames. |
| ocr_scan.py <jsonl> ... | Flag privacy patterns in OCR text. Review hits by eye. |

## Shared (tools/shared)
- lesson_paths.py: LESSON_DIR resolution.
- fish_key.py: FISH_API_KEY from the environment only.
- archive_playable.py <playable>: move an existing playable into archive/ with a timestamp.

## Playbook scripts
methodology/playbook/artefacts/scripts/ holds the playbook's own validators (word_align.py, build_manifest.py,
sample_frames.py, trigger_frames.py, audio_qc.py, caption_qc.py, package_validator.py, thumbnail_audit.py,
shorts_candidates.py, make_report.py). Lessons 4 to 9 used the lesson scripts above for alignment and QC.
