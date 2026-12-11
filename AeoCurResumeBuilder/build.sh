#!/bin/sh
set -eu
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$SCRIPT_DIR"
PYTHON=${PYTHON:-python3}
printf '%s\n' '[resume] Checking Python >= 3.10...'
if ! "$PYTHON" -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)'; then
    printf '%s\n' '[resume] ERROR: Python 3.10 or newer is required.' >&2
    exit 1
fi
printf '%s\n' '[resume] Running generator tests...'
"$PYTHON" -m unittest discover -s tests -v
printf '%s\n' '[resume] Building DOCX...'
"$PYTHON" generate_resume.py "$@"
printf '%s\n' '[resume] Done.'
