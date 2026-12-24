# Resume marketing cleanup

## Original task

“Remove the vacancy-gap sentence, make the security skill concrete, and check for weak or awkward resume content before delivery.”

## Severity

Substantial

## Context and constraints

- Keep the general resume broadly positioned for software engineering; keep vacancy-specific wording on the persistent resume-fit branch.
- Preserve factual accuracy and proficiency qualifiers. Do not claim medical-device, clinical, regulatory or quality-system experience.
- Keep vacancy-gap analysis in the tailoring report, never in candidate-facing resume copy.
- Preserve the Windows-system details present in the supplied original resume, including Session 0, restricted virtual accounts and DACL/ACE configuration. Do not add further specifics without source evidence.
- Remove low-value details without deleting relevant technical evidence.

## Acceptance criteria

- General headline presents one coherent software-engineering identity.
- Summary follows the canonical three-paragraph policy: professional identity/path, evidence-based employer hiring case and long-term Team Lead/Tech Lead or Architect direction.
- Windows-system skills preserve the original resume's ETW, IPC, Session 0, restricted virtual account and DACL/ACE claims without adding unsupported details.
- Omit low-value standalone Linux/networking rows from the general resume; retain Bash in Languages.
- Experience bullets are concise, factual and free of internal jargon, duplicated claims, awkward fragments and unsupported self-praise.
- The Gameloft role and education remain clearly presented with no orphaned headings; page count is not a quality target.
- MedTech summary contains no self-disqualifying gap language and retains the accurate 79% vacancy keyword-coverage link.
- MedTech C++ wording does not imply unverified standards experience.
- Both DOCX/PDF outputs pass final content, link and rendered-page inspection before delivery.

## Subtasks

- [x] Polish general resume | Align positioning, skills and experience with evidenced engineering work; remove weak wording and page-flow defects.
- [x] Keep skill cells readable | Limit skill cells to two visual lines without deleting source terms.
- [x] Rephrase summary and skill grouping | Remove repeated generic claims and group programming languages with their Python ecosystem.
- [x] Update MedTech resume-fit | Remove gap language and make Windows-system/C++ skills concrete without overstating evidence.
- [x] Correct baseline evidence | Preserve the original source's Windows security details without adding unsupported claims.
- [x] Inspect and deliver both resume formats | Verify DOCX/PDF parity, links, page count, rendered layout and candidate-facing quality.

- [x] Record task and scope | Capture the original marketing-cleanup request and acceptance criteria.
- [x] Fixes | Improve general resume positioning and skill claims.

## Pull-request allocation

- This task: general resume semantic content and shared task record, targeting dev.
- PR #5: vacancy-specific MedTech resume content on the persistent resume-fit branch.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 28e8cd9879564bdb02dd588bb46973d66daa7554 | Resume marketing cleanup | Polish general resume | Replaces weak general-resume positioning and skill claims with source-grounded wording. |
| 362c419eb496922e6513c30b30895c5dfb4618db | Resume marketing cleanup | Record task and scope | Adds the canonical Task 09 request, scope and acceptance criteria after implementation began. |
