# Keeping this repository current

Standing request from the owner: whenever the methodology, gates, scripts, templates or house rules change,
push the update here so this repository stays current.

## Where the sources live on the studio box
| Source | Box path | In this repository |
|---|---|---|
| Owner playbook | /workspace/studio/mobile-qe/playbook/big/video-production-playbook/ | methodology/playbook/ |
| Series playbook and prep brief | /workspace/studio/mobile-qe/SERIES-PLAYBOOK.md, prep-brief-common.md | methodology/ |
| Skills | /home/box/agent-data/workflows/<skill>/ | skills/ |
| Latest lesson scripts | /workspace/studio/mobile-qe/videos/<latest lesson>/ | examples/ and tools/ |
| Drive upload scripts | /workspace/studio/mobile-qe/drive-upload/l0409/ | tools/delivery/ |
| Archive helper | /workspace/studio/mimo-doodle-pack/scripts/archive_playable.py | tools/shared/ |
| Fish key loader | not copied; replaced by an environment-variable template | tools/shared/fish_key.py |

## Update procedure
1. Run the sync with the private host and PC names supplied in the environment, so they are not stored in this repository:
   SYNC_HOST_NAMES="<recording host names>" SYNC_PC_OWNER="<owner PC name>" SYNC_PRIVATE_WORDS="<other private machine words>" bash tools/sync_from_studio.sh
   Without them the script warns and leaves names unchanged, so check the result with the privacy scan.
   It copies the sources into .sync-incoming/ (ignored by git), applies the same privacy renames as the first
   import, re-adds the superseded-rules notices to the incoming skills (tools/apply_skill_notices.py), and
   prints the diff for the playbook, series docs and skills. Lesson and Drive scripts are copied to
   .sync-incoming/sources/ as originals for a manual comparison with tools/.
2. Review the diff. Use --apply to copy changed docs and skills into the repository (it never deletes files).
   Superseded-rules notices: the sync re-adds them automatically, so --apply keeps them. If a skill's rules
   changed, update its notice text in tools/skill-notices/<skill>.md and run
   python3 tools/apply_skill_notices.py to refresh skills/. If a notice is ever missing, run the same command.
3. If a lesson script changed, update the matching file in tools/ and redo its parameterisation:
   LESSON_DIR instead of the hardcoded lesson path, LESSON_SLUG for file names, command arguments for Drive
   scripts, and tools/shared/fish_key.py instead of the studio key loader. Keep the unchanged original in examples/.
4. If a newer lesson is more complete than lesson 09, add it under examples/ or replace the example, and update
   the links in README.md and examples/*/README-METHODOLOGY.md.
5. Update the methodology docs you authored if a rule changed, and add an entry to CHANGELOG.md.
6. Run the privacy scan before committing:
   PRIVACY_NAMES="<private names and machine names>" python3 tools/delivery/privacy_scan.py .
   Then OCR the images: python3 tools/delivery/ocr_extract.py . and python3 tools/delivery/ocr_scan.py ./-ocr.jsonl
7. Check for files over 50 MB, videos and wavs. Commit as Mbaunguraije Tjikuzu <mtjikuzu@users.noreply.github.com>
   and push to main.
8. Pushing changes to this public repository needs the owner's yes, like any public repo change.
