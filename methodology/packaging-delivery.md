# Packaging and delivery

## Master file
- 1920x1080, 30 fps, H.264 yuv420p, AAC, +faststart (moov before mdat). Silent video-only files have failed to play
  for the owner, so deliverables always carry audio.
- Before writing a new playable over an existing one, move the old one into production/archive/ with a timestamp.
  tools/build/audio_caps.py does this; tools/shared/archive_playable.py does it for any path.
- Sidecar captions: production/<slug>.srt and .vtt, word-aligned, at most 42 characters per cue, one line,
  no overlaps, last cue before the end.
- Lesson resource: production/resources/<checklist>.md and .pdf.

## Drive packaging (used for lessons 4 to 9)
Drive parent folder "Mobile Quality Engineering Masterclass":
https://drive.google.com/drive/folders/1Ocl2deRjfv6Q4LxPKFedrZdrFOGp28fv

- Upload only with the owner's own yes.
- Each lesson gets a folder named "NN Title" holding two subfolders, Final and Raw.
- Final: the playable, the .srt and .vtt captions, and the checklist .md and .pdf.
- Raw: zip groups raw-boards-and-frames.zip, raw-emulator-evidence.zip, raw-storyboard.zip, raw-scripts-and-qc.zip,
  and the voice takes split into raw-voice-partN-*.zip, plus a raw-voice-README.txt listing the parts and sha256.
- Files are limited to 100 MB by the upload path used. Split anything over 95 MB: narration wavs into byte parts
  (name.wav.part01-of-NN, joined with cat), voice takes into several zips.
- Left out by design: production/archive/, __pycache__, installed tool folders (venv, node_modules).
- Stage with tools/delivery/stage_drive.py, which also redacts Windows user paths to %USERNAME%.
- Scan the staged files (privacy_scan.py) and OCR them (ocr_extract.py, ocr_scan.py) before upload.
- After upload, download each file back and compare sha256 with the local copy, and confirm the intended sharing
  setting (lessons 4 to 9 were shared as anyone with the link can view).

Lesson 09 Drive folder: https://drive.google.com/drive/folders/1RqunVZ9ss83wHMbETYCdGZpj2ZdApN_R

## YouTube and Udemy packaging (playbook 10)
Title, description under 5000 characters with the disclosure line, chapters from the final master, honest
thumbnail 1280x720 readable at 168 px wide. The owner uploads unlisted first; nothing goes public without his yes.
Lesson 09 left the description, thumbnail and scorecard open (QC.md G28, G30, G33).
