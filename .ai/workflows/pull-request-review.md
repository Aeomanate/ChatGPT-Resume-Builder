# Pull-request review

## Ownership

- The complete review progression, evidence requirements, pass-to-pass comparison and handoff are owned by [.harness/.ai/workflows/WORKFLOW.md](../../.harness/.ai/workflows/WORKFLOW.md).
- Task records, commit subjects and PR descriptions follow [.harness/.ai/workflows/TASKS_AND_COMMITS.md](../../.harness/.ai/workflows/TASKS_AND_COMMITS.md).
- This file owns only the target-specific PR stack, resume-generator constraints and consumer review commands.
- Review the exact base-to-head range and relevant callers/consumers. Keep confirmed defects separate from risks, assumptions and suggestions.
- For resume-generator changes, follow [.ai/standards/resume-content.md](../standards/resume-content.md). Never inspect generated DOCX/PDF content automatically.

## PR stack

- All source, tests, CI, repository rules, agent instructions and documentation changes go through focused PRs; never commit directly to main.
- Stack PRs bottom-up. The first PR targets main; each subsequent PR targets the immediately preceding lower PR branch. Keep the active resume-fit branch at the top.
- CI runs on every push and every PR, including PRs targeting intermediate stack branches.
- Merge lower PRs into main bottom-up only after their own checks pass, then merge the advanced lower stack into resume-fit using merge commits and rerun the top PR's checks.
- Before vacancy work, merge the latest main and every lower stack branch into the existing resume-fit branch with merge commits. Never rebase, reset or force-push.
- Keep generic experience facts and reusable engineering changes in lower PRs; keep vacancy-specific resume content on resume-fit.
- After all lower PRs are merged, retarget the top resume-fit PR to main. Merge it only after its own checks pass.
- Do not delete or recreate the ongoing resume-fit branch between vacancies.

## Consumer review commands

Run from the target repository root. Set PR_NUMBER to the pull request being reviewed; GitHub CLI authentication and jq are required.

```sh
set -euo pipefail
PR_NUMBER="${PR_NUMBER:-123}"
PR_DATA="$(gh pr view "$PR_NUMBER" --json body,baseRefOid,headRefOid)"
PR_BODY_FILE="$(mktemp)"
trap 'rm -f "$PR_BODY_FILE"' EXIT
printf '%s' "$(jq -r '.body' <<<"$PR_DATA")" > "$PR_BODY_FILE"
BASE_SHA="$(jq -r '.baseRefOid' <<<"$PR_DATA")"
HEAD_SHA="$(jq -r '.headRefOid' <<<"$PR_DATA")"

HARNESS_WORKSPACE_ROOT="$PWD" bash .harness/tools/harness/core/check_markdown_links.sh
HARNESS_WORKSPACE_ROOT="$PWD" bash .harness/tools/harness/utilities/check_english_only.sh --root .
HARNESS_WORKSPACE_ROOT="$PWD" bash .harness/tools/harness/utilities/check_pr_body.sh --file "$PR_BODY_FILE"
HARNESS_WORKSPACE_ROOT="$PWD" bash .harness/tools/harness/utilities/check_pr_commits.sh --range "$BASE_SHA..$HEAD_SHA"
python3 .harness/tools/harness/utilities/repeated_phrases.py "$PWD" --changed-from "$BASE_SHA" --head "$HEAD_SHA" --view clusters --top 30
HARNESS_WORKSPACE_ROOT="$PWD" bash .harness/tools/harness/core/run-adapter-checks.sh fast .github/harness/ci.json
```

The reusable Harness CI caller records exact target/Harness revisions and preserves the work-context package, validation output and repetition report as an artifact. Inspect the latest exact-head artifact before broad review scans when available.

PR-body and commit-range utilities are explicit review gates. Existing history that predates their task-linked format may fail them; report that evidence without rewriting history. New commits must use the task title and exact subtask label from the active task record and pass the Harness commit checker before publication.
