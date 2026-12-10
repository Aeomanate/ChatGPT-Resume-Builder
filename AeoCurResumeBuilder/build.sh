#!/bin/sh
set -eu
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$SCRIPT_DIR"
PYTHON=${PYTHON:-python3}
printf '%s\n' '[resume] Generating DOCX...'
"$PYTHON" generate_resume.py "$@"
printf '%s\n' '[resume] Done.'
