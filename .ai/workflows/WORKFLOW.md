# Consumer workflow

This is the only consumer-specific agent workflow. Harness shared procedures remain mandatory; this file adds resume-generator domain procedures and target-specific repository/release rules.

## Resume generation

### Intake and source review

1. Resolve the active target branch, PR and exact head. Follow the repository's complete mandatory reading order before editing.
2. Read the complete vacancy, not only its title or a short recruiter summary. Capture the role title, seniority, responsibilities, must-have qualifications, preferred qualifications, working context and explicit ATS terms. Use the vacancy text or a source link supplied by the user; do not reconstruct a missing vacancy from a PR title.
3. Read the full authoritative baseline at `AeoCurResumeBuilder/definitions/content.json`. A vacancy-tailored branch or previously generated document is comparison material, never a replacement for the complete baseline.
4. Read supporting user-provided sources available in the current project/session:
   - `My-additional-knowledge-out-of-resume.txt` for supplementary experience not yet represented in the baseline; preserve stated limits such as basic proficiency.
   - `My-cover-letters.txt` for the candidate's motivations, preferred positioning and additional self-reported context. Treat aspirations and self-assessments as context, not proof of professional proficiency unless independently supported.
   - Read any newer user-provided resume notes or corrections that supersede these sources. Do not assume an attachment exists when it is not available.
5. Read `.ai/standards/resume-content.md` and this workflow. Inspect `formatting.json` and generator documentation/code only when layout, formatting or build behavior is in scope; ordinary tailoring changes semantic content only.
6. Build an evidence map from each material vacancy criterion to the exact supporting candidate evidence and its proficiency level. Mark each as direct, partial/adjacent, unsupported or unknown.
7. Ask targeted questions before editing/generating when a material requirement is unclear, only partially evidenced, or could change the keyword score, summary, skills or role selection. Ask about the exact missing fact and required depth (for example, professional vs personal use, duration, ownership, standard/version or proficiency). Do not ask for facts already established by the sources and do not turn aspirations into experience.
8. Do not generate until the user answers material questions or explicitly authorizes proceeding with the documented gaps. If the vacancy itself is missing or incomplete, request its full text or link first.

### Tailoring

1. Use the existing generator and authoritative baseline to prepare the complete professional-experience baseline for the vacancy.
2. Tailor the headline, three-paragraph summary, skills emphasis and role-specific wording according to the vacancy and resume-content standard.
3. Calculate vacancy keyword coverage using the exact criteria, weights and evidence scores defined in the [resume-content standard](../standards/resume-content.md). Keep a criterion-to-evidence table, category totals, unsupported/partial gaps and final percentage in the tailoring report. Do not describe the percentage as an ATS score or overall hiring fit.
4. Draft exactly three summary paragraphs, in this order:
   - **Paragraph 1 — Who I am:** role identity, relevant specialization and verified experience context.
   - **Paragraph 2 — Why hire me:** strongest documented evidence, the concrete contribution it supports and the vacancy keyword-coverage percentage.
   - **Paragraph 3 — Skills, adjacent experience and career direction:** relevant skill groups in prose, a short, selective mention of omitted/compressed roles or experience that could support adjacent or future delegated work, and one concise sentence expressing the candidate's stated career direction. For this baseline, include long-term engineering work, exposure to production-scale system design across teams, and gradual growth in technical ownership toward Lead Engineer or Software Architect responsibilities. Frame these as goals, not existing experience.
5. Make the percentage in summary paragraph 2 a clickable link to the canonical [vacancy keyword coverage calculation](../standards/resume-content.md#vacancy-keyword-coverage); link the percentage run itself using its `link` property.
6. Review the summary independently. Confirm there are exactly three paragraphs in the required order; each experience claim is evidenced; the percentage matches the report; paragraph 3 includes the candidate's stated career-direction sentence without implying unheld experience or authority; it mentions only useful adjacent background; and no paragraph is a generic trait list, tool inventory or duplicate of the skills/experience sections. Revise until it meets the [resume-content standard](../standards/resume-content.md).
7. Run a marketing-quality review across the complete resume text (headline, summary, experience, skills and education). Reject AI-generated self-sabotage: vacancy-gap commentary, missing-requirement statements, apologies, defensive caveats or wording that gives an employer reasons not to interview the candidate. Check meaning, not only a phrase list; examples include "X years and industry experience remain gaps" and "I lack direct experience".
8. Keep gap analysis and unsupported/partial criterion details in the tailoring report for the user, never in the resume. Replace negative framing with the strongest truthful relevant evidence and transferable contribution, or omit the point. Do not invent or inflate qualifications; preserve proficiency qualifiers and resolve material ambiguity with the user before generation.
9. Read the final semantic resume content as an employer would. It must make a clear, confident case for hiring the candidate, not read like an ATS audit or a critique of the candidate. Revise before building if any sentence undermines that purpose without being essential factual disclosure.
10. Compare a semantic inventory against the complete baseline and vacancy. Classify each material item as retained, compressed/combined or omitted; every meaningful omission needs a vacancy-based reason. Separately identify omitted roles or experience worth briefly surfacing as adjacent capabilities in paragraph 3.
11. Treat one page as optional. Do not remove relevant evidence merely to meet a page target.
12. Read the complete layout diagnostic from the generator and resolve every reported paragraph ID. For every general and vacancy-tailored build, keep skill cells to one line where practical and never above two visual lines; enforce final table-row occupancy strictly above 50% and single-line value occupancy at or below 90%. Skill-table constraints are mandatory even when vacancy-only paragraph tail-fill checks are disabled. Passing unit tests or converting DOCX to PDF does not prove skill rows are balanced.

### Final artifact QA (mandatory before delivery)

Run this gate after the final build and before sending any resume files or claiming the result is ready. It applies to both general and vacancy-tailored resumes.

1. Inspect the generated DOCX and PDF, not only the semantic JSON or build log. Extract DOCX text/structure to confirm content and ordering; render the PDF and inspect every page at normal reading size. When DOCX rendering is available, compare its rendered pages with the delivered PDF.
2. Cross-check both formats against the final semantic content: no missing, duplicated, truncated or stale paragraphs; correct dates, titles, metrics, links, section order and proficiency qualifiers. Verify the keyword-coverage link target and visible percentage.
3. Perform a candidate-facing marketing review of the complete document: headline, summary, every skill row, every experience bullet and education. Reject vacancy-gap commentary, ATS-audit wording, apologies, defensive caveats, self-disqualification, internal notes, placeholders, keyword stuffing, awkward fragments, empty claims and wording that weakens the case without a factual necessity. Search for known bad patterns, then read for meaning; phrase searches alone are insufficient.
4. Review skill claims as actual competencies, not labels or keyword lists. Each category must contain concrete, evidenced capabilities; remove generic claims that are unsupported, too broad, or merely describe ongoing study/review activity. Keep basic/introductory qualifiers where relevant, but avoid standalone low-value disclosures and hobby details that do not strengthen the target application. Prefer concrete demonstrated security or platform work over vague claims such as "secure coding" unless the source evidence supports them.
5. Inspect every rendered page for clipping, overflow, broken links, awkward wrapping, sparse final lines, crowded rows, inconsistent bullets, isolated headings, orphaned role headings, bad page breaks, excessive blank space and inconsistent typography. Inspect the skills table specifically: compact single spacing, no cell beyond two lines, every row tail above 50%, and single-line values no wider than 90% of the value column. Confirm that page count and any one-page claim match the actual PDF.
6. If any issue is found, fix the canonical semantic content or generator/layout source, rebuild both formats, and repeat the complete QA gate. Do not patch generated OOXML as a shortcut and do not deliver a known-defective artifact.
7. Include a short QA result in the handoff: both formats inspected, PDF page count, material issues found, and whether they were resolved. Do not claim checks that were skipped.

### Delivery

- Deliver the generated resume in both DOCX and PDF.
- Include a concise tailoring report outside the resume: overall section/role structure; keyword-coverage percentage and weighted criterion breakdown; strongest matched evidence and material gaps; content retained; wording compressed or combined; skills/technologies removed; roles/bullets omitted and reasons; and adjacent omitted experience surfaced in paragraph 3. State whether a one-page target was used and achieved; claim page count only when the generated PDF confirms it.
- Prepare a cover letter only when explicitly requested. It must contain only the letter body in ordinary Word paragraphs with untouched default Word settings: no title, contact block, address/date, subject, header/footer, tables, logos, decorative elements or separate signature block; do not customize fonts, margins or paragraph spacing.

### Build commands

Run from the repository root:

~~~sh
AeoCurResumeBuilder/build.sh
~~~

On Windows:

~~~bat
AeoCurResumeBuilder/build.bat
~~~

For explicit validation from the generator directory:

~~~sh
python3 verify.py
python3 -m unittest discover -s tests -v
python3 generate_resume.py
~~~


## Pull-request review

### Ownership

- The complete review progression, evidence requirements, pass-to-pass comparison and handoff are owned by [.harness/.ai/workflows/WORKFLOW.md](../../.harness/.ai/workflows/WORKFLOW.md).
- Task records, commit subjects and PR descriptions follow [.harness/.ai/workflows/TASKS_AND_COMMITS.md](../../.harness/.ai/workflows/TASKS_AND_COMMITS.md).
- This file owns only the target-specific branch/release flow, resume-generator constraints and consumer review commands.
- For resume-generator code review, inspect the semantic source, generator, tests and diagnostics; generated DOCX/PDF inspection is not a substitute for source review. Before delivering a resume to the user, follow the mandatory DOCX/PDF artifact QA in [resume-generation section of WORKFLOW.md](WORKFLOW.md#resume-generation).

### Branch and release flow

- `main` is the published release branch; `dev` is the integration branch for the next release.
- All feature, maintenance, CI, repository-rule, agent-instruction and documentation PRs target `dev`; do not open ordinary change PRs directly to `main`.
- Merge focused PRs into `dev` after their own checks pass. Keep independent changes in separate PRs; use merge commits and preserve branch history.
- Keep generic experience facts and reusable engineering changes on feature branches targeting `dev`.
- Keep vacancy-specific resume content on the ongoing `resume-fit` branch. Its PR targets `dev`, never `main`.
- When `dev` advances while `resume-fit` is open, merge `dev` into `resume-fit` with a merge commit and rerun its checks. Never rebase, reset or force-push; do not delete or recreate `resume-fit` between vacancies.
- Open one `dev`-to-`main` PR only when the accumulated integration branch is ready for a release. That PR is the sole release boundary; do not merge individual feature PRs into `main`.
- The first Markdown table in the `dev`-to-`main` PR body is the release-note source. Keep it as the first table, use the established `Severity | Original tasks` structure, and list every accumulated user-visible change.
- The general-resume publishing workflow runs only on pushes to `main`. It reads the first table from the merged `dev`-to-`main` PR; pushes and PR merges into `dev` must not publish releases.
- The existing consumer CI requires the `.harness` gitlink to match the latest numeric Harness release tag. If stale, update the pin on the same feature/maintenance PR being validated; never create a standalone Harness bump branch or PR.
- `.github/workflows/ci.yml` calls Harness `consumer-ci.yml@main`. Harness routes `fast` checks for branch pushes and draft PRs, and `full` checks for non-draft PRs; target adapter commands receive the same mode.
- Current `.github/harness/ci.json` has no full-mode target commands, while `resume-builder.yml` runs the long target tests, DOCX/PDF build and Windows checks on every push and PR. Task 10 owns moving those checks into Harness full mode after Harness PR #17 adds artifact handoff; until then, do not claim long target checks are routed through Harness or create another parallel CI path.

### Consumer review commands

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

