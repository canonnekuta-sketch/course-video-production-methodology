# Artefacts index

Reference artefacts for the Video Production Playbook. Artefacts show how a rule was met once; the numbered documents state the rule. Watch the reference videos before producing, copy the templates, run the scripts, and compare your output against these examples at each gate. No secrets are included; voice and account credentials stay in secure storage and are never copied here.

## Whiteboard sample: How a QR code survives damage

Folder: `whiteboard-sample-qr/`. The pilot visual reference, 2 minutes 42 seconds, held for review and not published.

- `whiteboard-sample-qr-v4.mp4` demonstrates the final standard: white board, black ink, black plus at most two accents per state, no hand, pen or pointer, free-flow whole-word writing, solid filled shapes, stable lines, measured highlights starting with their content, camera still while reading, real editor and terminal demo interwoven in the middle, caption-safe framing. Watch it in full before any whiteboard production.
- `whiteboard-sample-qr-word-aligned-wrapped42.srt` demonstrates word-aligned captions re-wrapped to 42 characters at phrase boundaries, wording identical to the script.
- `contact-sheet-v4.png` demonstrates frame sampling across the whole video for the blind visual pass.
- `CHANGELOG-v2.md`, `CHANGELOG-v3.md`, `CHANGELOG-v4.md` record each feedback round: pointer removal and sizing, flicker root cause and colour discipline, blind-pass defects and fixes. Read them to avoid repeating the defects.
- `QC.md` demonstrates measured QC evidence: loudness, voice settings, caption match rate, alignment verdicts, validator results, disclosed demo speeds and known limits.
- `alignment-manifest.json` and `alignment-qc.md` demonstrate the sentence manifest and the per-sentence pass report required by document 08.
- `script.md` demonstrates lecturer script craft with no meta-narration.
- `youtube-package.md` and `thumbnail.png` demonstrate the package and honest thumbnail required by document 10.
- `render_v4.py` is the renderer code: stable precomputed paths, arc-length reveals, solid shapes, measured highlights. Adapt it; do not copy its topic content.

## Whiteboard prototype: two memories

Folder: `whiteboard-prototype/`. The 47 second prototype that led to the pilot decision.

- `whiteboard-prototype-two-memories-v2.mp4` demonstrates the clarified palette: white board, black primary ink, semantic colours for writing and drawing.
- `contact-sheet-v2.png` demonstrates board-state sampling.
- `make_prototype_v2.py` is the prototype renderer.

## Style specification

- `video-style-specification.md` is the short copy-paste style brief. Use it for a quick handover; use the full playbook for production.

## Scripts

Folder: `scripts/`. Original house scripts, run them and file their outputs as gate evidence.

- `build_manifest.py` builds the alignment manifest from captions.
- `word_align.py` produces word timestamps and the word-aligned SRT from the known script wording.
- `sample_frames.py` samples sentence start, middle and end frames plus scene cuts into contact sheets.
- `trigger_frames.py` samples either side of each trigger word.
- `make_report.py` generates the alignment QC report and fails unless every sentence passes.
- `package_validator.py` checks title, description length and rejected characters, chapters, disclosure, SRT and thumbnail.
- `audio_qc.py` measures integrated loudness, true peak and long silences on the final master.
- `caption_qc.py` flags caption line length and reading-speed problems.
- `thumbnail_audit.py` builds the small-size legibility contact sheet.
- `shorts_candidates.py` finds self-contained prediction and result windows for Shorts planning. Candidates only; never auto-post.

## Templates

Folder: `templates/`. Copy, fill in, and file with each video.

- `templates-and-checklists.md` holds the brief, storyboard, critic, manifest, gate, scorecard, package and upload templates from document 12.
- `pre-publish-gate-full.md` is the full gate checklist G01 to G48 with evidence fields. A blank field is a failed item.
- `mistakes-register-full.md` is the full register M01 to M34: mistake, cause, permanent rule, verifying check. Read it before storyboarding.
- `continuous-improvement-check.md` is the standing improvement loop and rubric.

## Examples

Folder: `examples/`. Worked examples from a finished house-style video.

- `example-scorecard-ledgerlite-5-5.md` demonstrates scoring against the previous video with evidence.
- `example-youtube-package-ledgerlite-5-5.txt` demonstrates a complete upload package.
