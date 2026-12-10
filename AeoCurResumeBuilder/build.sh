#!/bin/sh
set -eu
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$SCRIPT_DIR"
PYTHON=\${PYTHON:-python3}
printf '%s\n' '[resume] Running generator tests...'
"$PYTHON" -m unittest discover -s tests -v
printf '%s\n' '[resume] Building DOCX...'
"$PYTHON" generate_resume.py "$@"
