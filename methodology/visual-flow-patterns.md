# Visual flow patterns (additive, opt-in)

Optional animation and layout patterns that add to the workflow. They do not replace any house rule, playbook
stage, storyboard gate step or QC gate. Reach for a pattern only when it makes a beat clearer. A lesson that uses
none of them is still correct.

The ideas come from a study of a long CI/CD explainer whose clarity came from spatial continuity and visible cause
and effect. We take the flow ideas only. We keep our own look and teaching rules: pure white #FFFFFF canvas, ink
#161616, the five meaning colours, IBM Plex Sans and IBM Plex Mono (mono at least 22 px), 2 to 3 px highlight
clearance, bottom 200 px clear, direct technical teaching, and real demos and emulator captures as proof. We do not
copy its colour scheme, cartoon characters, or door and padlock analogies.

## Owner rule: split screen only where it is needed, real demos full screen on their own

This rule governs every pattern below.

- **Split screen and the persistent 3-zone canvas are situational and opt-in. They are never a blanket default.**
- **Dedicated real demos run full screen on their own.** An emulator capture, a terminal or IDE run, or a live app
  proof takes the whole frame whenever the viewer needs full readability, real UI detail, or undivided focus on the
  live proof. Do not squeeze a real demo into a slideshow panel and do not mix it into a multi-zone board.
- **Use split screen or multi-zone staging only when side by side directly teaches causality or contrast.** Examples:
  a short config or code change updating an adjacent diagram on the same beat, or the same input shown with two
  outcomes. If the side-by-side view does not teach that, use a normal board or a full-screen demo.
- **After a full-screen demo, return cleanly to the board** and write the result and its interpretation there
  (playbook 04 and 06 already ask for this).
- **Default for every demo panel (kind "demo"): full screen, standalone.** A demo is staged in a split only when the
  board names the contrast it teaches (board field `demo_staging: "split_contrast"` with a reason).
- Anything shown beside or over a demo is a labelled overlay or callout, and it still keeps the demo readable
  (playbook 06: label any overlay placed on the demo frame).

## Motion rule (reconciled with playbook 01 and 04)

- **Still while read.** A frame stays completely still while it is being read: no pan, zoom, drift, Ken Burns, crop
  animation or background motion. Title and body stay in the same position for the whole panel.
- **Motion only where it teaches.** Selective instructional motion is allowed: board draw-ons, diagram tokens moving
  along drawn links, syntax-synced diagram updates, state transitions, row reveals, highlighted diffs, and proof-line
  or pop-out callouts. A callout is itself stable while it is read.
- **Camera moves only between ideas.** Slow, eased pans or zooms are allowed as transitions between ideas (for example
  the recurring roadmap transition) and for the final zoom-out recap, inside board segments only.
- No hand, pen, pointer, marker tip or dot, ever.

## The eight patterns

### 1. Persistent 3-zone spatial canvas (opt-in)
- Layout: code or config on the left, system or architecture diagram in the middle, live result or status on the
  right. Inactive zones dim to about 30 percent opacity while the active zone stays crisp, so viewers keep their
  spatial bearings instead of re-orienting after a cut.
- Dimmed zones must stay readable enough to recognise, and dimming never replaces a label.
- Use only for a stretch of board where the link between code, system and result is the lesson. It does not host a
  real demo that needs full readability: real demos stay full screen (see the owner rule).
- Each zone still follows the type sizes, the two-accent limit per board state, and the bottom 200 px clear band.
- Board field: `spatial_zones`.

### 2. Syntax-synced visual causality
- When a line of code or config is revealed or highlighted (for example a trigger, a dependency or a guard), update
  the diagram beside it on the same beat, and draw a direct connector from that line to the node, arrow or UI element
  it controls.
- The connector is a drawn link, not a pointer, and it disappears or settles once the beat is read.
- Builds on the existing trigger-word highlight timing (a highlight lands 0.12 s before its trigger phrase).
- The code shown is a short excerpt; real code in an editor is still shown in the real demo (playbook 06).
- Board field: `code_to_diagram_links`.

### 3. Recurring roadmap transitions
- Establish the chapter map early in the lesson.
- At a chapter boundary: zoom back out to the map, check off the completed block, dim it, shift focus to the next
  block, and zoom in. Slow ease, predictable left-to-right order, no drift.
- Only between ideas, never while a frame is being read. The transition reason stays subject logic, never screen
  mechanics, and the narration does not describe the camera.
- House style lists chapter lists among things never shown on screen, so draw the roadmap as a concept map of the
  argument (the ideas and how they connect), not as an episode or chapter list.
- Board field: `roadmap_transition` (panel level).

### 4. Terminal and log pop-out callouts
- Show the real command run briefly in the real terminal or capture, then lift the 1 or 2 proof lines that matter
  (for example expected versus actual, or the exact error) into clean callout cards in mono at 22 px or larger.
- Proof lines are copied exactly from saved output. Never retype, trim into a different meaning, or invent a line.
- The callout is stable while read. Full logs stay in the evidence package.
- If the proof lines are only readable at full size, keep the demo full screen and place the callout after it on the
  board, or as a labelled overlay that does not cover the proof.
- Board field: `terminal_popouts`.

### 5. Standard visual vocabulary for system states and pathing
- A token (a commit dot, file icon, request or artifact) travels along a drawn path from source to target.
- States:
  - **Passing:** token reaches the target; green success treatment plus a label or tick.
  - **Blocked:** token stops at the failing node; red failed treatment plus a label.
  - **Skipped:** downstream connector turns dashed grey and the node gets a `skipped` badge.
  - **Ephemeral or disposed:** node turns translucent with a brief label (for example `thrown away`) before clearing.
  - **Non-destructive revert:** a curved arrow loops forward to a new node; history is not erased.
- Meaning is carried by label, shape and line style, not colour alone, so it reads in greyscale.
- Use direct technical labels. Never cartoon characters, and never door or padlock analogies.
- Board field: `system_state_transitions`.

### 6. Side-by-side "same input, two outcomes" proof splits
- Replay the same input or bug twice, side by side: for example an automated check catching it on one side and a
  manual check missing it on the other, or before versus after a safeguard.
- Map it to the lesson order: prediction (ask which side catches it), demo (show both), misconception (name the wrong
  belief), interpretation (say what the contrast proves and does not prove).
- Both sides use the same input and the same real evidence. Label each side.
- A real demo inside a split must still be fully readable. If splitting makes real UI detail too small, run each demo
  full screen in turn, then show the contrast on a board with the two recorded results.
- Board field: `split_proof`.

### 7. Recurring concrete failure case threaded across chapters
- Choose one tiny, reproducible failure early and carry it through the lesson: it slips past one approach, is caught
  by the next, is blocked by a safeguard, and so on.
- Each new tool or check then earns its place by what it does to that same case.
- The case must come from real runs or saved evidence. Do not invent its numbers.
- Board field: `recurring_failure_case` (board level).

### 8. End-of-lesson stress-test replay and 3-column cheat sheet
- Right before the checklist, replay the earlier failure cases into the finished system in quick succession, so the
  viewer sees the complete system handle each one.
- Then show a stripped-down 3-column table: `Problem | Fix | Code/Config`, and optionally a zoom-out view of how the
  pattern scales.
- The replay uses real recorded results, sped up only within the disclosed demo speed limits (about 2x).
- This sits before the checklist; it does not replace the recap against the opening goal.
- Board field: `stress_test_replay` (panel level).

## When to use, when to skip

| Pattern | Use when | Skip when |
|---|---|---|
| 1. Persistent 3-zone canvas | A board stretch teaches how code, system and result relate, and each zone stays readable | By default; when the beat is one idea; when a real demo needs the full frame |
| 2. Syntax-synced causality | A specific line of code or config causes a visible change in the system | The code is decorative, or the link would be unclear at player size |
| 3. Roadmap transitions | A longer lesson with several chapters where viewers can lose the thread | Short lessons, Shorts, or when it would read as a chapter list |
| 4. Terminal pop-out callouts | A real run produces long output and only 1 or 2 lines prove the claim | The whole output is short and already readable |
| 5. State and path vocabulary | Something moves through stages and can pass, block, skip, expire or be reverted | Static definitions or tables where nothing travels |
| 6. Same input, two outcomes split | The contrast between two outcomes is the claim | The demo needs full-screen readability or focus; then show demos full screen and contrast the results on a board |
| 7. Recurring failure case | Several chapters build safeguards around one problem | A lesson with unrelated topics, or no real reproducible case |
| 8. Stress-test replay and cheat sheet | The lesson built a system or procedure with several checks | Short lessons, or when the replay would repeat without adding proof |

Split screen in any form (patterns 1, 2 and 6) follows the owner rule above: demos default to full screen on their
own, and a split is used only when the side-by-side view teaches causality or contrast and stays readable.

## Declaring patterns on a board

All hooks are optional and backward compatible (templates/board.schema.json). Existing boards without them stay
valid. Suggested shapes:

~~~json
{
  "recurring_failure_case": {"name": "short name", "source": "evidence file", "appears_in": ["02", "07", "15"]},
  "panels": [
    {
      "id": "07",
      "demo_staging": "full_screen",
      "code_to_diagram_links": [{"code": "line or excerpt", "target": "diagram node or arrow", "trigger_words": "spoken words"}],
      "system_state_transitions": [{"token": "request", "path": "client to server", "state": "blocked", "label": "blocked at validation"}],
      "terminal_popouts": [{"source": "saved output file", "proof_lines": ["exact line"]}],
      "split_proof": {"left": "outcome A", "right": "outcome B", "same_input": "input", "reason": "what the contrast teaches"},
      "spatial_zones": {"left": "code or config", "center": "system diagram", "right": "result or status", "active": "center", "reason": "why side by side teaches here"},
      "roadmap_transition": {"from": "block done", "to": "next block"},
      "stress_test_replay": {"cases": ["case 1", "case 2"], "table": "Problem | Fix | Code/Config"}
    }
  ]
}
~~~

`demo_staging` is `"full_screen"` (the default when omitted) or `"split_contrast"`. A panel with
`"split_contrast"` must say in `split_proof.reason` or `spatial_zones.reason` what the side-by-side view teaches.

Declaring a pattern does not change approval: the board still goes to the owner as a contact sheet, and changes to an
approved board are still shown old next to new.
