# Storyboard gate

No playable is rendered from a draft or waiting board. The board is approved first.

## Inputs
- The lesson brief, the repo lesson folder (keep the repo title), the previous lesson's world-state, and the
  mistakes register (playbook/artefacts/templates/mistakes-register-full.md, M01 to M34).
- Feasibility evidence: the real demo run with repeats, and a control where the claim needs one.

## Build the board
1. Load or inherit the world-state: storyboard/world-state/mobile-qe.json. Later lessons set "inherits" and copy
   canvas, brand, colours, voice and delivery unchanged; they add only the locks the new claim needs.
   Schema: templates/world-state.schema.json.
2. Cut the lesson into beats in the lesson order (goal, prediction, mechanism, demo, misconception,
   interpretation, recap, exercise, checklist, limits).
3. Each panel has a title (the beat name), a diagram, and one claim the diagram proves. Lesson boards also record
   the highlight target, trigger words, forbidden visible content and the transition reason.
   Schema: templates/board.schema.json.
4. Draw the frames at 1920x1080 on #FFFFFF with templates/white-canvas/ helpers, write storyboard/html/ and
   storyboard/frames/, then the contact sheet (storyboard/contact-sheet.png).
5. Run tools/storyboard/qc_frames.py: size 1920x1080, bottom 200 px clear, corners white, at most two accents on
   boards, no dashes, no user paths, placeholder frames never claim a result, no hand or pointer words.
6. Placeholders for runs not yet made are written as [E2_RESULT] style markers or shown as dashed orange TO RUN
   boxes. Fill them only from saved run output.
7. Set status "waiting" and render_allowed false. Show the contact sheet to the owner. Stop.

## Approval
- Only the owner's own words approve a board. An agent's say-so is not approval.
- Record approved_by and approval_quote in the board JSON, then set status "approved".
- The owner's standing position on later changes: changes to an approved board are fine as long as the quality and
  the information conveyed stay high, and he still wants old shown next to new. Lesson 09 did this with
  storyboard/changed-panels-old-new.png and kept the earlier frames in storyboard/frames-prev-approved/.
- Production fixes to approved boards are allowed only when they add no new claim (lesson 09: code size 22 px,
  highlight placement). List them in QC.md.

## Reject a panel that is
a word list, a slogan over icons, a title with no drawing, or a metaphor standing in for the mechanism.
