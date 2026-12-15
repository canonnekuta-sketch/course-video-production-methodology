# Video NN handoff: <repo lesson title>

Written <date, time> (Africa/Windhoek, UTC+2). <uploaded or not, published or not, repo change or not, where the work ran>.

## Deliverables
- production/<slug>-playable.mp4: <duration>, 1920x1080 H.264 yuv420p 30 fps, AAC 48 kHz, +faststart, SHA-256 <sha>
- production/<slug>.srt and .vtt: <n> cues
- production/resources/<checklist>.md and .pdf
- production/QC.md; production/qc-frames/; production/archive/

## Numbers
<LUFS>, true peak <dB>, LRA <LU>. <words> spoken words, <turns> turns, <steps> steps. Voice spend and method.

## Rebuild sequence
1. voice: python3 make_turns.py; python3 gen_main.py [turn ids]; bash trim.sh; <asr python> asr_check.py; <asr python> align.py
2. build: python3 boards_fill.py; <playwright python> check_needles.py; python3 timeline.py; <playwright python> render.py; python3 audio_caps.py (archives any old playable first); python3 qc.py; <playwright python> make_resources.py
3. Source of truth: teaching/SCRIPT-MASTER.txt and storyboard/html (approved). Production html is build/html.

## Open
- <items a person must watch, listen to or decide>
