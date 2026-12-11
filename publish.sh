#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/Aeomanate/ChatGPT-Resume-Builder.git"
BASE_BRANCH="main"
BRANCH="add-resume-builder-project"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

command -v git >/dev/null 2>&1 || { echo "ERROR: git is required." >&2; exit 1; }
git lfs version >/dev/null 2>&1 || { echo "ERROR: Git LFS is required. Install it before publishing." >&2; exit 1; }

WORK_DIR="$(mktemp -d)"
trap 'rm -rf "$WORK_DIR"' EXIT

echo "[1/6] Fetching repository history..."
git -C "$WORK_DIR" init -b "$BASE_BRANCH" >/dev/null
git -C "$WORK_DIR" remote add origin "$REPO_URL"
git -C "$WORK_DIR" fetch --depth=50 origin \
  "refs/heads/${BASE_BRANCH}:refs/remotes/origin/${BASE_BRANCH}"

if git -C "$WORK_DIR" ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1; then
  git -C "$WORK_DIR" fetch --depth=50 origin \
    "refs/heads/${BRANCH}:refs/remotes/origin/${BRANCH}"
  git -C "$WORK_DIR" checkout -B "$BRANCH" "origin/$BRANCH" >/dev/null
else
  git -C "$WORK_DIR" checkout -b "$BRANCH" "origin/$BASE_BRANCH" >/dev/null
fi

# Refuse to publish if the feature branch no longer includes the current base.
if ! git -C "$WORK_DIR" merge-base --is-ancestor "origin/$BASE_BRANCH" HEAD; then
  echo "ERROR: $BRANCH is behind or diverged from $BASE_BRANCH. Update the branch before publishing." >&2
  exit 1
fi

echo "[2/6] Copying prepared project files..."
cp -a "$ROOT_DIR/." "$WORK_DIR/"

# Remove temporary Python caches before staging.
find "$WORK_DIR" -type d -name __pycache__ -prune -exec rm -rf {} +
find "$WORK_DIR" -type f -name '*.py[co]' -delete

echo "[3/6] Enabling Git LFS for the public example DOCX..."
git -C "$WORK_DIR" lfs install --local >/dev/null
git -C "$WORK_DIR" lfs track "MyCurrentResume.docx" >/dev/null

echo "[4/6] Staging project..."
git -C "$WORK_DIR" add -A
if git -C "$WORK_DIR" diff --cached --quiet; then
  echo "No changes to publish on $BRANCH."
  exit 0
fi

echo "[5/6] Creating commit..."
git -C "$WORK_DIR" -c user.name="Resume Builder Publisher" -c user.email="noreply@users.noreply.github.com" commit -m "Add resume builder project"

echo "[6/6] Pushing ${BRANCH} (base: ${BASE_BRANCH})..."
git -C "$WORK_DIR" push origin "HEAD:refs/heads/${BRANCH}"
echo "Published branch successfully. Open a pull request from ${BRANCH} into ${BASE_BRANCH}."
