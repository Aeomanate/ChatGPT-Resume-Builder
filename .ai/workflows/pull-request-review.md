# Pull-request review

## Authority and scope

- Follow the complete Harness session and PR review workflow in .harness/.ai/workflows/WORKFLOW.md and the Harness task/commit workflow in .harness/.ai/workflows/TASKS_AND_COMMITS.md.
- Use the exact PR base and head revisions. Review the complete base-to-head change range, including relevant callers and consumers.
- Keep review findings separate from implementation, approval and merge decisions. The reviewer does not approve or merge; the user retains those decisions.
- The first pass is an architecture inventory. Subsequent passes deepen implementation, contracts, error paths, security, portability, tests and documentation review; compare each pass with the exact earlier head.
- Classify confirmed defects separately from risks, assumptions and suggestions. Include reproduction/evidence, impact, required change and validation.
- For resume-generator changes, follow the target resume content and document policy. Never inspect generated DOCX/PDF content automatically.

## PR stack

- All source, tests, CI, repository rules, agent instructions and documentation changes go through focused PRs; never commit directly to main.
- Stack PRs bottom-up. The first PR targets main; each subsequent PR targets the immediately preceding lower PR branch. Keep the active resume-fit branch at the top.
- CI runs on every push and every PR, including PRs targeting intermediate stack branches.
- Merge lower PRs into main bottom-up only after their own checks pass, then merge the advanced lower stack into resume-fit using merge commits and rerun the top PR's checks.
- Before vacancy work, merge the latest main and every lower stack branch into the existing resume-fit branch with merge commits. Never rebase, reset or force-push.
- Keep generic experience facts and reusable engineering changes in lower PRs; keep vacancy-specific resume content on resume-fit.
- After all lower PRs are merged, retarget the top resume-fit PR to main. Merge it only after its own checks pass.
- Do not delete or recreate the ongoing resume-fit branch between vacancies.

## Harness checks

Run from the target repository root. Set HARNESS_WORKSPACE_ROOT so shared tools resolve consumer files rather than the submodule checkout.

~~~sh
HARNESS_WORKSPACE_ROOT="$PWD" bash .harness/tools/harness/core/check_markdown_links.sh
HARNESS_WORKSPACE_ROOT="$PWD" bash .harness/tools/harness/utilities/check_english_only.sh --root .
HARNESS_WORKSPACE_ROOT="$PWD" bash .harness/tools/harness/utilities/check_pr_body.sh --file "$PR_BODY_FILE"
HARNESS_WORKSPACE_ROOT="$PWD" bash .harness/tools/harness/utilities/check_pr_commits.sh --range "$BASE_SHA..$HEAD_SHA"
python3 .harness/tools/harness/utilities/repeated_phrases.py "$PWD" --changed-from "$BASE_SHA" --head "$HEAD_SHA" --view clusters --top 30
HARNESS_WORKSPACE_ROOT="$PWD" bash .harness/tools/harness/core/run-adapter-checks.sh full .github/harness/ci.json
~~~

The CI caller runs the reusable Harness workflow, which records exact target/Harness revisions, creates a work-context ZIP and preserves validation/repetition evidence as a workflow artifact. Inspect that exact-head artifact before broad review scans when available. The generated work-context package is the source snapshot for the reviewed target and Harness revisions.

PR-body and commit-range utilities are explicit review gates. Existing history that predates their task-linked format may fail them; report that evidence without rewriting history. New commits must use the task title and exact subtask label from the active task record and pass the Harness commit checker before publication.
