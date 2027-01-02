# Cover-letter reference examples

## Original request

**Reconstructed from the user's request:** Move the sanitized candidate-authored cover-letter examples out of the MWDN vacancy-tailoring work and publish them in a separate shared-reference PR targeting dev. Remove confidential client/product identities and associated tags from the published examples.

## Severity

Additive

## Priority

P2 — A reusable writing reference that should be available independently of any one vacancy application.

## Context and constraints

- Use the user's original My-cover-letters.txt attachment as the source authority and the sanitized reference file on the closed MWDN branch as the reviewed copy.
- Preserve all four distinct examples. The low-level C++/Windows-service example appears twice verbatim in the source attachment and is stored once.
- Preserve the candidate's original voice, motivations and truthful technical context. Generalize confidential client/product identities and remove excluded identifiers, tags and links.
- Do not place confidential identifiers in the examples, metadata, tests, commit messages or PR text.
- Treat examples as voice and positioning references only. Verify every factual claim against the general resume baseline and supporting evidence; do not transfer vacancy-specific claims into another application.
- Read the full canonical reference set before drafting a cover letter. Record the examples consulted in the vacancy's private tailoring report. Stop drafting if the reference set is missing or inaccessible.
- Prepare a cover letter only when requested and preserve the existing default Word formatting and letter-body-only contract.
- Keep this shared asset and its workflow guidance in a task branch and PR targeting dev. Do not merge or cherry-pick the MWDN vacancy branch.

## Acceptance criteria

- The canonical file exists at AeoCurResumeBuilder/definitions/reference/cover-letter-examples.md on dev.
- All four distinct examples are present, with the duplicated low-level example stored once.
- The examples preserve the candidate's voice and factual meaning while containing no excluded confidential identities, tags or links.
- The resume-generation workflow requires the full canonical reference set before drafting, records which examples informed the letter and stops when the source is unavailable.
- The workflow keeps factual claims grounded in the general baseline and supporting evidence.
- No MWDN vacancy-specific resume content, tailoring report or generated artefact is included in this PR.
- Exact-head CI passes and the reference content is manually reviewed for confidentiality and coverage.

## Subtasks

- [x] Publish canonical cover-letter references | Add the sanitized examples and require them for drafting.
- [x] Verify reference confidentiality | Check all examples, metadata and PR text for excluded identifiers and tags.
- [x] Record validation evidence | Record exact-head CI and paired preflight results.
- [ ] Merge reference PR | Confirm required checks and merge the reviewed three-file change.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 48fb7d4fe682089ee233ef8772120f4f82489d8b | Cover-letter reference examples | Record validation evidence | This commit records the completed exact-head validation and paired preflight for the cover-letter reference PR. |
| 7e64d6e993b4279af90530e85bfa3fd5a81cdcff | Cover-letter reference examples | Record validation evidence | This task-record commit restores the canonical task record and adds the exact validation evidence mapping after the earlier incomplete update. |
| c6969d0a107080cbbc24d417dc785b2b18728932 | Cover-letter reference examples | Record validation evidence | This commit repairs the task record by adding the exact mapping for the earlier validation-evidence update. |
| 12320de610195067de291c129fa5f3e8eaf4ad19 | Cover-letter reference examples | Record validation evidence | This commit records the exact mapping for the task-record mapping-repair commit. |
