#!/usr/bin/env bash
# Commit the new image. Repeat exports replace the last export commit, so the repo doesn't grow by 1 MB an hour.
set -euo pipefail
MSG="Hourly hydrograph export"
BRANCH=$(git rev-parse --abbrev-ref HEAD)
OLD=$(git rev-parse HEAD)
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add saco_conway_hydrograph.png
if git diff --cached --quiet; then echo "No change."; exit 0; fi
if [ "$(git log -1 --format=%s)" = "$MSG" ]; then
  git commit -q --amend --reset-author -m "$MSG"
else
  git commit -q -m "$MSG"
fi
# The lease stops this from overwriting anything you pushed in the meantime
git push --force-with-lease="$BRANCH:$OLD" origin "HEAD:$BRANCH"
