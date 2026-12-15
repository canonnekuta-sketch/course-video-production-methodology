#!/bin/bash
# Recopy the methodology sources from the studio box into .sync-incoming/ and show what changed
# against this repository. It never writes into the tracked folders and never pushes.
#
# Usage: bash tools/sync_from_studio.sh [--apply]
#   default : copy sources to .sync-incoming/, apply the same privacy renames, print the diff.
#   --apply : also copy new or changed files from .sync-incoming/ into the repository
#             (no deletions). Review with git diff, redo path parameterisation of tools/ by hand
#             if a lesson script changed, update CHANGELOG.md, then commit and push.
#
# Environment overrides: STUDIO (default /workspace/studio), SKILLS (default /home/box/agent-data/workflows),
#                        EXAMPLE_LESSON (default videos/09-risk-based-testing-automate-first under mobile-qe).
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
STUDIO="${STUDIO:-/workspace/studio}"
SKILLS="${SKILLS:-/home/box/agent-data/workflows}"
MQE="$STUDIO/mobile-qe"
EXAMPLE="${EXAMPLE_LESSON:-$MQE/videos/09-risk-based-testing-automate-first}"
IN="$REPO/.sync-incoming"
APPLY=0; [ "${1:-}" = "--apply" ] && APPLY=1

rm -rf "$IN"; mkdir -p "$IN/methodology/playbook" "$IN/skills" "$IN/sources"

# 1. Owner playbook (text, scripts, templates; no videos)
PB="$MQE/playbook/big/video-production-playbook"
cp -a "$PB"/*.md "$IN/methodology/playbook/"
mkdir -p "$IN/methodology/playbook/artefacts"
( cd "$PB/artefacts" && find . -type f ! -name '*.mp4' ! -name '*.wav' ! -path '*/whiteboard-prototype/*' -exec cp --parents {} "$IN/methodology/playbook/artefacts/" \; )
cp "$MQE/SERIES-PLAYBOOK.md" "$MQE/prep-brief-common.md" "$IN/methodology/"

# 2. Skills (skip ones marked DISABLED)
for k in faceless-course-video storyboard-gate instructor-narration doodle-hand-whiteboard technical-tutorial-production; do
  if head -5 "$SKILLS/$k/SKILL.md" | grep -q 'DISABLED'; then echo "skip disabled $k"; continue; fi
  mkdir -p "$IN/skills/$k"; cp -a "$SKILLS/$k"/. "$IN/skills/$k/"
done
# 3. Original lesson and Drive scripts, for hand comparison with tools/ (not applied automatically)
mkdir -p "$IN/sources/lesson" "$IN/sources/drive-upload"
( cd "$EXAMPLE" && find . -type f \( -name '*.py' -o -name '*.sh' \) ! -path '*/archive/*' -exec cp --parents {} "$IN/sources/lesson/" \; )
[ -d "$MQE/drive-upload" ] && ( cd "$MQE/drive-upload" && find . -type f \( -name '*.py' -o -name '*.sh' \) -exec cp --parents {} "$IN/sources/drive-upload/" \; )
find "$IN" -name __pycache__ -prune -exec rm -rf {} +
# 4. Privacy renames (tools/sync_privacy_rename.py). Host and PC names are supplied at run time so they are not
#    stored in this repository:
#    SYNC_HOST_NAMES="name1,name2"    recording or server host names, replaced by "recording host"
#    SYNC_PC_OWNER=<owner PC name>    replaced by <owner-windows-pc>; any other DESKTOP-XXXXXXX name becomes <windows-pc>
#    SYNC_PRIVATE_WORDS="word1,word2" other private machine words, replaced by <excluded-build-host>
if [ -z "${SYNC_HOST_NAMES:-}${SYNC_PC_OWNER:-}${SYNC_PRIVATE_WORDS:-}" ]; then echo "WARNING: no SYNC_HOST_NAMES, SYNC_PC_OWNER or SYNC_PRIVATE_WORDS set; names are not renamed. Check the result with tools/delivery/privacy_scan.py"; fi
python3 "$REPO/tools/sync_privacy_rename.py" "$IN"

# 4b. Superseded-rules notices. The studio copies of the skills do not carry the notices that this
#     repository adds after each skill's frontmatter, so re-add them before the diff. Without this step
#     a sync would report the notices as removed, and --apply would wipe them.
python3 "$REPO/tools/apply_skill_notices.py" "$IN/skills"

# 5. Diff docs and skills against the repository
echo "== methodology and skills: changes against the repository =="
diff -ruN "$REPO/methodology/playbook" "$IN/methodology/playbook" || true
for f in SERIES-PLAYBOOK.md prep-brief-common.md; do diff -uN "$REPO/methodology/$f" "$IN/methodology/$f" || true; done
diff -ruN -x README.md "$REPO/skills" "$IN/skills" || true
echo "== lesson and Drive scripts (originals) are in $IN/sources; compare them with tools/ by hand =="

if [ "$APPLY" = 1 ]; then
  cp -a "$IN/methodology/playbook/." "$REPO/methodology/playbook/"
  cp "$IN/methodology/SERIES-PLAYBOOK.md" "$IN/methodology/prep-brief-common.md" "$REPO/methodology/"
  cp -a "$IN/skills/." "$REPO/skills/"
  echo "Applied docs and skills. Review: git -C $REPO status; git -C $REPO diff --stat"
fi
