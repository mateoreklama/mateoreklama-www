#!/bin/sh
# Buduje trzy wersje wzoru i kopiuje do repo strony: sh tools/wczep_publikuj.sh <repo-strony>
set -e
cd "$(dirname "$0")/.."
REPO="$1"; mkdir -p "$REPO/src/demo/calowka"
for W in rozbudowana firmowa one-page; do
  T=/tmp/site/demo/calowka/$W
  rm -rf "$T"; sh tools/wczep_build.sh "$T" $W
  python3 tools/wczep_critical.py /tmp/site "$REPO" demo/calowka/$W
  rm -rf "$REPO/src/demo/calowka/$W"; cp -a "$T" "$REPO/src/demo/calowka/"
done
