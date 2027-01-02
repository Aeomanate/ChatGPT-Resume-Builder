# Pull-request review

## Ownership

- The complete review progression, evidence requirements, pass-to-pass comparison and handoff are owned by [.harness/.ai/workflows/WORKFLOW.md](../../.harness/.ai/workflows/WORKFLOW.md).
- Task records, commit subjects and PR descriptions follow [.harness/.ai/workflows/TASKS_AND_COMMITS.md](../../.harness/.ai/workflows/TASKS_AND_COMMITS.md).
- This file owns only the target-specific branch/release flow, resume-generator constraints and consumer review commands.
- For resume-generator code review, inspect the semantic source, generator, tests and diagnostics; generated DOCX/PDF inspection is not a substitute for source review. Before delivering a resume to the user, follow the mandatory DOCX/PDF artifact QA in [.ai/workflows/resume-generation.md](resume-generation.md).

## Branch and release flow

- `main` is the published release branch; `dev` is the integration branch for the next release.
- All feature, maintenance, CI, repository-rule, agent-instruction and documentation PRs target `dev`; do not open ordinary change PRs directly to `main`.
- Merge focused PRs into `dev` after their own checks pass. Keep independent changes in separate PRs; use merge commits and preserve branch history.
- Keep generic experience facts and reusable engineering changes on feature branches targeting `dev`.
- Ordinary task, maintenance, CI, documentation and repository-policy branches use `task/<task-name>`, with a short lowercase kebab-case slug. Do not include task priority (`P0`–`P4`) or subpriority numbers in branch names; those belong only in task-folder names and task records.
- New vacancy branches must use `resume-tailoring/<company-domain>/<company-name>/<vacancy-name>` as defined by Task 06; this is the only target-specific branch namespace exception. Do not create `resume-fit` or `resume/*` branches.
- A `resume-tailoring/*` branch and PR are limited to one vacancy's tailoring derived from the current general-resume baseline: the tailored resume and requested vacancy-specific cover letter, plus that vacancy's task record, tailoring report and QA artefacts. Do not add shared reference examples, general-resume changes, domain-catalogue updates, reusable project documentation, standards/workflows, generator code, tests, tooling or CI changes to a vacancy branch. Put each shared/general/project-wide change in its own `task/<lowercase-kebab-case>` branch and focused PR targeting `dev`. General factual corrections follow the baseline-update checkpoint in [resume generation](resume-generation.md#post-delivery-correction-checkpoint).
- Existing branches outside these patterns are legacy refs, not naming templates. Preserve unique history and classify them explicitly; do not rename or delete them as part of routine work without verifying PR state, ancestry and ownership.
- Follow the [Task 06 vacancy-branch lifecycle](../tasks/06-development-release-batching/README.md#follow-up-requirements) for per-vacancy branch naming, isolation, domain approval, PR closure and branch retention. The [domain catalogue](../resume-tailoring/domains.md) owns tag descriptions and selection guidance.
- Never delete `main`, `dev` or any `resume-tailoring/*` branch. Only ordinary temporary feature branches are eligible for cleanup.
- Open one `dev`-to-`main` PR only when the accumulated integration branch is ready for a release. That PR is the sole release boundary; do not merge individual feature PRs into `main`.
- The first Markdown table in the `dev`-to-`main` PR body is the release-note source. Keep it as the first table, use the established `Severity | Original tasks` structure, and list every accumulated user-visible change.
- The general-resume publishing workflow runs only on pushes to `main`. It reads the first table from the merged `dev`-to-`main` PR; pushes and PR merges into `dev` must not publish releases.
- Follow the [Task 06 dev-first Harness refresh policy](../tasks/06-development-release-batching/README.md): update consumer dev in a focused reviewed PR, wait for each feature PR's post-merge Harness freshness failure, then refresh that feature branch's gitlink and every reusable workflow caller to the exact current Harness dev SHA.
- `.github/workflows/ci.yml` is the sole consumer CI entrypoint. It calls Harness reusable CI once: fast target checks run on branch pushes and draft PRs; full Linux target checks run through the Harness adapter on non-draft PRs. No Windows build job or Windows runner is part of consumer CI. The caller passes the generated DOCX/PDF paths to the selected Harness reusable workflow for artifact handoff.

## CI ownership

- The sole consumer CI entrypoint is `.github/workflows/ci.yml`; it invokes Harness reusable CI exactly once for fast and full validation.
- Use that one entrypoint for all consumer CI. Do not add or dispatch another CI workflow.
- CI runs from its configured push and pull-request events; never trigger Actions manually.
- `publish-general-resume.yml` is a separate main-only release publisher, not a CI workflow.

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
