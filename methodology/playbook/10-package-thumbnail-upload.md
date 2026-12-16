# 10. Package, thumbnail and upload

Purpose: package a finished lesson so the right student finds it, trusts
the promise, can follow it from the description, and sees exactly the
verified master that passed the gate. Packaging is teaching, not bait.
Run the package, audio and thumbnail QC scripts before upload and record
their output in the QC report. Nothing in this chapter replaces the
learner-view watch, the alignment gate, or owner review.

## 1. Title and the first 30 seconds: one promise, kept

Do:
- Write the title as the problem or outcome the lesson actually proves,
  problem-led first, series branding later if at all.
- State in the first 30 seconds: the whole-work goal, the payoff, what
  success looks like, and the measured result the student will be able
  to predict or reproduce by the end.
- Open a loop before the first demo result: ask the prediction question
  as a lecturer, then run the demo, then check the prediction against
  visible output.
- Keep pattern interrupts every 60 to 90 seconds: demo, prediction,
  misconception, or check. Allow no segment longer than 3 minutes
  without a practical task or an interpretation beat.
- Announce a result only when its output is already visible on screen.
- Close by checking the opening goal against the measured result and
  stating what a student following the steps should see.
- Make the end screen and next-video promise match the real playlist
  order.

Do not:
- Do not promise in title or thumbnail anything the lesson does not
  deliver, demonstrate and measure.
- Do not spend the opening on a channel intro, internal numbering,
  chapter lists, production errors or process narration.
- Do not use hype claims: guaranteed view, click or retention lifts,
  one-prompt finished lecture claims, or numbers with no source.
- Do not put a channel handle on slides, thumbnail or on-screen text.

Acceptance criteria:
- Title, thumbnail text and first-30-seconds script name the same
  promise in the same terms.
- Opening goal wording and closing achievement check are quoted in QC
  with panel numbers or timestamps.
- Retention checklist is recorded at storyboard and critic pass, not
  invented after render.

## 2. Thumbnail: 1280x720, legible at 168 pixels wide

Do:
- Produce the thumbnail at 1280x720 or larger, 16:9.
- Design for small size first: few words, large type, one idea, strong
  contrast, hierarchy obvious in two seconds.
- Run the thumbnail audit script. Inspect the contact sheet at 320x180,
  168x94 and smaller. Text must read at 168 pixels wide.
- Record a human verdict at small size; the script is a proxy for
  size, aspect, colour count and contrast, not a legibility judge.
- Keep the thumbnail honest to the lesson and in the house style.
  Check it with the same overflow audit as a slide panel.
- Prepare the thumbnail even if custom thumbnail upload is blocked by
  an account verification, so it is ready the moment the block clears.
  State the blocker and its owner plainly in the package.

Do not:
- Do not shrink a dense slide and call it a thumbnail.
- Do not add a handle, a face, stock clutter, or text that only reads
  at full size.
- Do not claim a custom thumbnail is live until the watch page shows it.

Acceptance criteria:
- Audit output, contact sheet file name, dimensions and small-size
  human verdict are in QC.
- Every word on the thumbnail is readable at 168 pixels wide.
- Upload status is stated honestly: accepted, or blocked with the
  exact blocker and whose action clears it.

## 3. Title and thumbnail variants: Test and Compare

Do:
- Prepare 2 to 3 genuinely different title and thumbnail variants at
  production time, different angles on the same honest promise, not
  cosmetic recolours.
- Use YouTube Test and Compare only when advanced features and
  impressions allow it. It supports up to 3 titles, thumbnails or
  combinations and can run up to two weeks.
- Judge the winner by watch-time share, meaning watch time per
  impression, not by clicks alone. A click that leaves at once is a
  broken promise, not a win.
- Prefer older evergreen videos with steady impressions for a test on a
  small channel. Expect inconclusive results at low impressions and
  keep the first, acceptable option in that case.
- Record variants, test dates, impressions and the decision in the
  scorecard.

Do not:
- Do not change title or thumbnail mid-test.
- Do not test a variant you would be ashamed to keep if it wins.
- Do not read a winner into noise. State the sample size.

Acceptance criteria:
- Variant files exist before upload, or QC records why no test is run.
- No mid-test change is made; the decision cites watch-time share and
  impressions, with n stated.

## 4. Description: under 5000 characters, copyable, attributed

Do:
- Keep the uploaded description under 5000 characters, upload notes
  excluded. Count characters with the package validator, not by eye.
  A real package failed at 6304 characters; the validator exists so
  that is caught before upload, not condensed by hand at upload time.
- Remove every greater-than sign character from the description text.
  YouTube rejects descriptions containing it, including inside shell
  redirects and comparison operators. Rewrite such lines in words or
  move the exact command to a linked evidence file and say so.
- Lead with outcome lines a searching student can match: what is
  built or proven, for whom, with what result.
- Include, in order where they apply:
  1. Goal and measured result in plain language.
  2. Chapters from real panel start times in the final master.
  3. Copyable commands and file layout, exact versions, prerequisites.
  4. Expected output at each stage, so a follower can self-check.
  5. Dataset, library and media attribution under the strictest
     licence that applies when sources conflict.
  6. Disclosure line: voice and typing are automated, every run and
     number is real, plus any take played at other than real speed.
  7. Repository or evidence link, previous lessons, playlist link.
  8. Limits: what the demo does not show and what differs on the
     viewer's machine.
- Make commands copyable exactly as shown on screen. If the on-screen
  command differs from the evidence command by alias, flag, working
  directory or environment, record every difference.
- Check that external links are clickable for this account before
  promising a link in narration. If link verification is pending, say
  what the student should search for instead.

Do not:
- Do not paste secrets, keys, tokens, personal paths, email addresses
  or signed-in session details into the description or on screen.
- Do not put internal numbering, production errors or process detail
  in the description as if it were teaching.
- Do not claim a score proves more than it does. State what the result
  does and does not prove in one sentence.
- Do not use em dashes. Do not add a handle.

Acceptance criteria:
- Package validator passes: title length, description at or under
  5000 characters, no greater-than sign, disclosure present, chapters
  valid, caption file monotonic with no overlaps, thumbnail size valid.
- Description quoted in the package matches the uploaded text exactly.
- Attribution, disclosure and copyable commands are present and were
  checked against the actual run, not a planned run.

## 5. Chapters: real timestamps from the final master

Do:
- Take chapter start times from real panel start times in the final
  master file, checked against that file and its hash.
- Start the first chapter at 00:00. Provide at least 3 chapters, each
  at least 10 seconds apart, in increasing order.
- Name chapters for the teaching step, so a learner can revisit one
  section without scrubbing blindly.
- Rerun the chapter check after any re-render, however small. Checks
  belong to one exact file hash, not to the video in general.

Do not:
- Do not copy chapters from the storyboard plan or an earlier render.
- Do not put a chapter list in slides or narration. Chapters belong
  in the description only.

Acceptance criteria:
- Chapter list with timestamps and check method is in QC, tied to the
  final master hash.
- On the unlisted watch page, chapters render as links and land on
  the named teaching step.

## 6. Upload order: unlisted first, verify, then public

Do, in this order:
1. Confirm the pre-publish gate passes with evidence for every item.
   A blank evidence field is a failed item and blocks publishing.
2. Upload unlisted with the final master, description, chapters and
   custom thumbnail.
3. Publish the caption track and confirm it is present and selectable.
   Captions are word-aligned; phrase timing needs explicit owner
   approval and disclosure.
4. Verify the unlisted watch page: title, description intact,
   chapters as links, captions selectable, thumbnail as expected,
   disclosure line intact, no handle, no secrets.
5. Add the video to the correct playlist in the correct position.
6. Make it public only after steps 1 to 5 pass.
7. Verify the public watch page and playlist order again, and record
   the public URL, playlist position and verification date.

Do not:
- Do not upload public first and fix packaging in public.
- Do not report upload status from the upload tool alone. Verify
  actual platform state on the watch page and playlist.
- Do not delete anything replaced until section 7 completes.

Acceptance criteria:
- Unlisted URL, verification notes with date, public URL and playlist
  position are recorded.
- Captions, chapters, thumbnail and disclosure are confirmed live,
  not assumed from the package.

## 7. Replacement order: never leave a gap or the wrong version

Do, in this order:
1. Record the old public URL and its playlist position.
2. Upload the corrected version unlisted and run the full gate on it.
3. Publish captions, set the custom thumbnail, verify the unlisted
   watch page in full.
4. Make the corrected version public and add it to the playlist in
   the right position.
5. Verify the public watch page, description, chapters, captions,
   thumbnail and disclosure.
6. Only then delete the replaced version.
7. Record both URLs, the order of operations and the dates.

Do not:
- Do not delete the old version first. That creates a playlist gap
  and breaks links if the replacement then fails.
- Do not leave two public versions competing, and do not leave the
  wrong version public during the swap.
- Do not batch-delete originals for a series until each replacement
  is individually verified.

Acceptance criteria:
- Playlist holds exactly the intended videos in order, no duplicates,
  no gaps, verified after deletion.
- QC or package note lists old URL, new URL, position, verification
  result and deletion as the last step.

## 8. Daily limits, sign-in and fallback: verify before reporting failure

Do:
- Check account-level requirements before production, not at upload:
  phone verification for custom thumbnails, external link
  verification, caption track upload, advanced features for Test and
  Compare. Name which items need the owner.
- Plan upload queues around daily upload and thumbnail limits.
  Sequence replacements and thumbnails in the agreed order and carry
  deferred items to the next day explicitly, with the reason.
- When a scheduled run hits a sign-in step, restart it interactively
  so the owner gets the secure sign-in card, then resume the queue
  in order rather than failing the whole batch. Warn the owner a
  sign-in card may appear.
- List every approval-dependent item at storyboard stage: downloads,
  account verifications, uploads. Request then, record outcomes with
  dates, and name the fallback for anything that times out.
- If the same approval times out twice, escalate for a standing
  approval instead of requesting a third time the same way.
- Before reporting any run as failed, verify actual platform state:
  check the channel, playlist and watch pages for what really
  uploaded. A run once reported as producing no uploads had in fact
  uploaded all four videos; only the reporting had failed. Verify
  first, then report, then restart only what is genuinely missing.
- Report status with evidence: URLs found live, items deferred and
  why, blockers and their owner, next scheduled attempt.

Do not:
- Do not declare failure, restart a batch, or re-upload on the word
  of a tool error alone. Duplicate uploads are the cost of guessing.
- Do not stall production on a timed-out approval. Disclose, use the
  named fallback, and keep the item open in the register.
- Do not work around sign-in, verification or limits by any route the
  owner has not approved.

Acceptance criteria:
- Upload report cites verified live URLs or a verified absence, with
  the check method and date.
- Deferred items name the limit or blocker, the owner of the next
  action, and the planned retry order.
- No duplicate public version exists after a retry.

## 9. Analytics loop: 7 and 28 days, honest sample sizes

Do:
- Record per video at 7 days and 28 days: impressions, click-through
  rate, average view duration, retention dips at chapter boundaries,
  traffic source, subscribers gained. State n every time.
- Treat retention as a diagnostic. Read intro retention after 30
  seconds, top moments, spikes and dips. A spike can mean value or
  confusion; check the timestamp before concluding.
- Wait for roughly 100 views before drawing retention conclusions;
  key-moment reporting needs about that scale and 1 to 2 days of
  processing.
- Feed real dips back into the mistakes register with timestamp and a
  cause hypothesis. Change one intended thing per lesson so the
  effect can be judged.
- Remember the search viewer: a student who solves the problem and
  leaves early is a success, not a retention failure. There is no
  universal good percentage for a long lecture.

Do not:
- Do not invent audience data before analytics or comments exist.
- Do not draw conclusions from tiny samples, and do not compare
  videos with wildly different impressions as if equal.
- Do not chase click-through rate at the expense of the promise.
  Half of channels sit between 2 and 10 percent; that range is
  context, not a target.
- Do not repeat creator-blog lift claims for chapters, thumbnails or
  Shorts as if they were controlled evidence.

Acceptance criteria:
- Analytics entries exist at 7 and 28 days, or QC states plainly that
  data does not exist yet.
- Every conclusion names its sample size and the one change it will
  cause in the next brief, or states that no change is justified.

## 10. Shorts and repurposing, bounded

Do:
- Use the Shorts candidate finder on the word-aligned captions to
  locate self-contained 25 to 55 second prediction and result windows.
- Give any Short its own hook, vertical reframe, burned captions and
  owner approval. Judge a bounded batch by subscribers per thousand
  views and long-form watch, not raw views.
- Keep code legible in vertical framing or do not cut that segment.

Do not:
- Do not auto-post Shorts, and do not promise Shorts convert to
  long-form viewers. That is unproven.
- Do not let repurposing delay or dilute the main lesson.

Acceptance criteria:
- Candidates are listed as candidates only, with approval recorded
  before any Short is made or posted.

## Verify platform state before reporting failure

- Verify actual platform state before reporting an upload failed, restarting a run, or declaring a queue incomplete. A reporting failure is not an upload failure.
- Check the playlist, watch page, caption track and thumbnail as published before acting on a worker report.
- Never re-upload, delete or restart solely because a scheduled run reported no uploads. Confirm first, then repair only what is actually missing.
- Pin exact caption, thumbnail and master filenames in upload instructions, naming superseded files as do-not-upload.

## Attribution from licence evidence

- Description attribution comes from the frozen licence evidence: source and contributor, dataset title and link, licence link, changes indicated.
- Do not claim a licence version the dataset field does not state.
