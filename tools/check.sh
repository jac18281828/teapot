#!/bin/bash
# usage: tools/check.sh SHOT...
# Path traces each shot at 16 samples into build/check/SHOT.pnm and fails when a render fails or comes
# out black. Run from the project root.
set -euo pipefail

gman=${GMAN:-gman}
mkdir -p build/check build/frames

for shot in "$@"; do
    output="build/check/$shot.pnm"
    frame="build/frames/check_$shot.rib"
    rm -f "$output"
    {
        echo "Display \"$output\" \"file\" \"rgb\""
        sed -e 's/"integer samples" \[[0-9]*\]/"integer samples" [16]/' \
            -e "s|ReadArchive \"\([^.]\)|ReadArchive \"../../shots/$shot/\1|" "shots/$shot/shot.rib"
    } > "$frame"
    start=$(date +%s)
    "$gman" -r gmanpathtracer "$frame"
    python3 -I tools/lit.py "$output"
    echo "$shot: ok ($(($(date +%s) - start)) s)"
done
