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

## Optional visual flow patterns
- methodology/visual-flow-patterns.md lists optional, additive patterns (spatial zones, syntax-synced code to
  diagram links, roadmap transitions, terminal pop-out callouts, state and path vocabulary, same-input two-outcome
  splits, a recurring failure case, and an end-of-lesson stress-test replay with a cheat sheet). Use one only when it
  makes a beat clearer.
- Real demos (emulator captures, terminal or IDE runs, live app proofs) are boarded full screen on their own by
  default. Split screen and multi-zone staging are situational, never a default, and are used only when side by side
  directly teaches causality or contrast and stays readable. After a full-screen demo, board the return to the board
  where the result and interpretation are recorded.
- A board may declare the patterns it uses with optional fields in templates/board.schema.json:
  board level `recurring_failure_case`; panel level `demo_staging` (`"full_screen"`, the default when omitted, or
  `"split_contrast"`), `spatial_zones`, `code_to_diagram_links`, `system_state_transitions`, `terminal_popouts`,
  `split_proof`, `roadmap_transition` and `stress_test_replay`. Boards without these fields stay valid.
- A panel with `demo_staging: "split_contrast"` names the contrast it teaches in `split_proof.reason` or
  `spatial_zones.reason`. Check this when reviewing the board.
- These fields do not change approval: the owner still approves the board from the contact sheet.
