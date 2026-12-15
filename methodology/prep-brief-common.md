# Common prep brief (Mobile QE Masterclass)

Prep a lesson the same way lesson 7 was prepped, up to boards that wait for approval. Do NOT voice, render the final video, or touch the PC or emulator. Another job is using them.

Context
- Repo: mtjikuzu/mobile-quality-engineering-masterclass (PUBLIC), clone at /workspace/studio/mobile-qe/repo. Run `git pull` first; main is a42b039 or later. The playbook is in 00_MASTER_INSTRUCTIONS.md, HOUSE_STYLE.md, QC_GATE.md and COMPLETE_GUIDE.md, and it beats older house rules. Keep the repo's lesson title.
- Model lessons: /workspace/studio/mobile-qe/videos/07-cloud-device-farms-explained/ (closest) and 06-appium-vs-espresso-vs-xcuitest/. Copy their structure: feasibility/, review/, storyboard/ (boards JSON, frames, contact-sheet.png, world-state inheriting lesson 6/7), teaching/ (SCRIPT-MASTER.txt with versions in v1/, TEACHING-APPROACH.md, SLIDES.md, FALLBACK.md), README.md.
- Run the lesson's own Python demo and exercises on the box (several runs) and account for every output line. Never claim native execution for a Python model.

Playbook rules
- Lesson order: goal, prediction, mechanism, demo, misconception, interpretation, recap, exercise, checklist, limits.
- Banned phrases: welcome, in this lesson, let us, here is, as you can see, notice, and any talk about how the video was made.
- No em dashes anywhere on screen or in scripts. Never invent numbers, statistics, prices or vendor claims. Cite real sources or leave clear placeholders.
- Stills on a pure white #FFFFFF background with silent highlights in five meaning colours: blue input, green success, red failed, orange runs, purple recap. No hand or pointer. Bottom 200 px clear. No frame uses more than two accent colours.
- Voice will be Fish Sophia; QELab is spoken as "Q E Lab".
- Humanize the script with the unslop skill, then run a blind critic review and revise.

Demo plan
- If a real emulator demo with the QE Lab app (emulator-5554 qe_api34 on PC <owner-windows-pc>) would genuinely help teach the lesson, plan it in teaching/FALLBACK.md as numbered checks E0... in a neutral folder C:\qe-lNN, with result placeholders like [E2_RESULT] in the script. Otherwise a box-only demo is fine; say which and why. Prefer no PC installs. No sign-ups, accounts or payments.
- FALLBACK must end with a restore: reinstall the original APK if removed (sha256 4b462dd07c2d986a8fc2c56e5ae21238f8168c1217b79a3b46fbe6957cf0b8d5), set fixed-to-user-rotation default before user_rotation 0, reset size, density and font, and leave the emulator running.

Security: never show secrets or the Windows user path (write %USERNAME%). No repo commits or pushes. Nothing uploaded.

Deliverables: script (words, estimated minutes at lesson 5's rate), boards JSON with status waiting and render_allowed false, storyboard/contact-sheet.png passing frame QC, FALLBACK.md, BLIND-REVIEW.md, README with open questions.

Report back: paths, runtime, a 3 to 4 sentence summary of the teaching angle and demo, placeholders, whether the emulator is needed, any installs or accounts, and any open decisions for the user. Settle minor choices yourself.
