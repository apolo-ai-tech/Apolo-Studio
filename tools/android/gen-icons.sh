#!/usr/bin/env bash
# Generates the Apolo Studio icon PNGs into assets/icons/ from the master
# logo (assets/icons/apolo-studio-master.png, or its .b64 text copy).
# The sized PNGs are build products, not kept in git.
set -euo pipefail
OUT="${1:?usage: gen-icons.sh <assets/icons dir>}"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
mkdir -p "$OUT"
if python3 -c "import PIL" >/dev/null 2>&1; then
    python3 "$ROOT/tools/android/gen_icons.py" "$OUT" "$ROOT/assets/icons"
else
    echo "gen-icons: need Pillow (python3 -m pip install Pillow)" >&2
    exit 1
fi
