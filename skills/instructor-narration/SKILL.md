---
name: Instructor narration
description: >-
  Use when writing faceless course voiceover or lesson slides. Teach the idea.
  Complete sentences. Pause only at sentence ends. Never open with "We are
  doing".
---

<!-- SUPERSEDED-NOTICE:START (managed by tools/apply_skill_notices.py) -->
> **Superseded rules notice (added in this repository, not part of the original skill).**
> Where this skill conflicts with the owner's playbook, methodology/playbook wins. The series resolutions are in
> methodology/SERIES-PLAYBOOK.md section 11 and methodology/narration-rules.md.
> - Open with "Welcome to ..." (C1): replaced by an opening from the problem in the learner's world, then the goal and measurable success, then the first prediction. The playbook bans "welcome", "in this lesson", "let us" and "here is".
> - "Footer may sit on the player-safe bottom": no footer brand (C14), and the bottom 200 px stays clear (C9).
> - The spoken respellings (PIX, SOC 2, SIEM, status codes) are candidates to test by ear, not defaults. Respell only where Fish demonstrably mispronounces.
<!-- SUPERSEDED-NOTICE:END -->

# Instructor narration

Write as a teacher in the room.

## Voice
- Teach the idea. Open with "Welcome to …" or start from the problem in the world. Never open with "We are doing X".
- Forbidden meta: "in plain language", "here is what you will see", "then we will read the code", "now the editor", "two knobs", "by the end you will", "we are doing".
- Do not announce the cut. The picture follows the idea.
- Define a term the first time it is spoken. Do not assume semaphore, 503, 429, burst, refill, or downstream.
- Say why the idea exists before the mechanism. Learning objectives stay off-camera.

## Spoken house (Fish)
- Write PIX as picks so Fish says the word, not P-I-X. Slides stay PIX.
- Write SOC2 as sock two so Fish says sock two, not S-O-C. Slides stay SOC 2 / SOC2.
- Write SIEM as sim so Fish says sim, not S-I-E-M. Slides stay SIEM.
- Never write 503s or 429s in spoken VO (five-oh-threes, four-two-nines). Slides may keep 503s / 429s.

## Sentences
- Every spoken line is a complete sentence with a verb.
- Never a one-word sentence (not "Rate." "Capacity." "Workers.").
- Keep compounds together in one breath: rate limiting, token bucket, time.monotonic, Semaphore four, retry budget, idempotency key.
- Do not split a definition across two periods ("Rate. Tokens added each second."). Write "Rate is how many tokens we add each second."
- Never say live/lives/alive (say stays up). Never say pour/poor/pouring (say refill).

## Pacing
- Pause only after a finished sentence.
- Same thought, next sentence: 80–150 ms or none.
- New beat / new idea: 250–350 ms.
- Never insert silence in the middle of a sentence or between two words that belong together.
- Do not add a hold after every period. That is how "rate … limiting" happens.

## Slides
- Technical fact on screen, plus why it exists. Not a title-only card unless it is a named hold (503, 429, Thank you).
- Center the type block in the frame. Do not pin a short title to the top-left and leave the middle empty.
- Footer may sit on the player-safe bottom. The teaching block is vertically centered.
- Enhance existing beats. Do not rewrite a working lesson from scratch.
