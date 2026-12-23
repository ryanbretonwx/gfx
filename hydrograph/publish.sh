#!/usr/bin/env bash
# Commit the new images. Repeat exports replace the last export commit, so the repo doesn't keep growing.
set -euo pipefail
MSG="Hourly hydrograph export"
BRANCH=$(git rev-parse --abbrev-ref HEAD)
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
KEEP=$(mktemp -d)
shopt -s nullglob   # a kind of graphic with no images yet is skipped
cp ./*_hydrograph.jpg ./*_tide_level.jpg "$KEEP"/
for try in 1 2 3; do
  git add -- *_hydrograph.jpg *_tide_level.jpg
  if git diff --cached --quiet; then echo "No change."; exit 0; fi
  OLD=$(git rev-parse HEAD)
  if [ "$(git log -1 --format=%s)" = "$MSG" ]; then
    git commit -q --amend --reset-author -m "$MSG"
  else
    git commit -q -m "$MSG"
  fi
  # The lease stops this from overwriting anything pushed in the meantime
  if git push --force-with-lease="$BRANCH:$OLD" origin "HEAD:$BRANCH"; then exit 0; fi
  echo "Someone else pushed first. Trying again on top of their change."
  git fetch --depth=2 origin "$BRANCH"
  git reset -q --hard FETCH_HEAD
  cp "$KEEP"/*.jpg .
done
exit 1
