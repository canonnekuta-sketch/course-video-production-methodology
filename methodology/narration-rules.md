# Narration and script rules

Sources: playbook 02 and 07, SERIES-PLAYBOOK.md sections 6 and 7, prep-brief-common.md, and lesson 09's
teaching/TEACHING-APPROACH.md and review/BLIND-REVIEW.md. The playbook wins over the older instructor-narration skill.

## Lesson order
goal, prediction, mechanism, demo, misconception, interpretation, recap, exercise, checklist, limits.
Predictions come before each key result and are answered only after the run. Lessons may repeat the
prediction, demo, interpretation group, as lesson 09 does three times.

## Opening and flow
- Open from the problem in the learner's world, then the goal and measurable success, then the first prediction.
- The playbook bans "welcome", "in this lesson", "let us" and "here is", so the older house rule "open with a
  spoken welcome" does not apply to this series (SERIES-PLAYBOOK.md conflict C1).
- Never open with "We are doing X".
- Every beat hands off to the next with a subject reason, never screen mechanics.

## Teaching
- Teach what and why before the mechanism. Worked example before abstraction.
- Define every term and explain every screen element at or before first use.
- Teach directly. No door or extended analogy standing in for a mechanism.
- Narration adds reasoning, prediction, interpretation and misconception repair. It does not read the screen.
- Complete sentences with verbs, varied length, no fragments or slogans. Pause only at sentence ends.
- Keep the repo lesson title.

## Banned phrases
welcome, in this lesson, let us, here is, pause here and predict, as you can see, notice, watch, on screen are,
I will point to, any mention of highlighting, outlines, layout or how the video was made, "in plain language",
"by the end you will", "we are doing", "we move to". tools/review/check_script.py greps a wider list.
Zero hits before voice and in QC.

## Honesty
- Never invent numbers, statistics, prices or vendor claims. Every number comes from the evidence log or a cited source.
- Invented teaching values (such as lesson 09's risk ratings) are labelled as invented on screen and in narration.
- No em dashes or en dashes in scripts or on-screen text.

## Humanize, then blind review
1. Draft the global master script (teaching/SCRIPT-MASTER.txt), keeping earlier versions in teaching/v1/.
2. Humanize it: make it read like a teacher talking, in complete connected sentences.
3. Run a blind critic review with a reader that sees only the script, the rules and the evidence list.
   Record it in review/BLIND-REVIEW.md, trace every flag by hand, and revise.
4. A fresh full-context critic pass is recommended before voice.

## Voice (Fish Audio)
- Voice Sophia, reference_id 0efe38923c0b445ab09382e851ae1e30, model s3-pro, speed 0.9, passed explicitly on every
  request including retakes.
- Light direction tags [calm] and [thoughtful] at the start of a turn. Lesson 09 used [thoughtful] for answer and
  recap paragraphs and [calm] elsewhere.
- One request per whole paragraph (long paragraphs split at sentence ends). Lesson 09 had 24 turns.
- Speed 0.9 runs near 120 words per minute. Estimate length with that rate, not with faster rates from older lessons.
- One main pass plus small retakes for slips found by transcription. Log spend (voice/spend-log.jsonl).
- Drafts may use s3-pro-free; nothing from s3-pro-free goes into a master.
- The key is read from the environment only (tools/shared/fish_key.py). Never print it or write it to a file.

## Spoken forms
- Slides, titles, captions and descriptions keep the standard written form.
- Respell only where Fish demonstrably mispronounces. In lesson 09 the only respelling was QE Lab as "Q E Lab".
- Older house respellings, used as candidates to test rather than defaults for this series: SOC 2 as sock two,
  SIEM as sim, PIX as picks, TPRM as tee-pee-are-em, SBOM as ess-bom, GDPR as gee-dee-pee-are, HIPAA as hip-uh,
  SaaS as sass, CI-CD as C-I C-D, NIST as nist, DORA as DOR-ah. Status codes are spelled out in speech
  (five-oh-threes, four-two-nines), never "503s".
- Keep a pronunciation table at the end of the script (after "=== PRONUNCIATION").
- Fish reads identifiers as written ("backslash", "underscore", "dash"); the owner decides such readings by ear.

## Audio delivery
- Final master about -16 LUFS integrated (within 1.5 LU), true peak at or below -1 dBTP, measured on the encoded master.
- Silences over about 2.5 s must be explained (prediction pause or demo pre-roll).
