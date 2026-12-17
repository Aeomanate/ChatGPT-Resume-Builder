# Resume marketing cleanup

## Original task

“Remove the vacancy-gap sentence, make the security skill concrete, and check for weak or awkward resume content before delivery.”

## Severity

Substantial

## Context and constraints

- Keep the general resume broadly positioned for software engineering; keep vacancy-specific wording on the persistent resume-fit branch.
- Preserve factual accuracy and proficiency qualifiers. Do not claim medical-device, clinical, regulatory or quality-system experience.
- Keep vacancy-gap analysis in the tailoring report, never in candidate-facing resume copy.
- Security wording names evidenced Windows service controls and access-management capabilities, not broad unsupported claims.
- Remove low-value details without deleting relevant technical evidence.

## Acceptance criteria

- General headline presents one coherent software-engineering identity.
- Summary is evidence-led and avoids generic self-praise.
- Security skills describe Windows service hardening, least privilege, restricted virtual accounts, Session 0 isolation and DACL/ACE permissions.
- Omit low-value standalone Linux/networking rows from the general resume; retain Bash in Languages.
- Experience bullets are concise, factual and free of internal jargon, duplicated claims, awkward fragments and unsupported self-praise.
- The Gameloft role and education remain clearly presented with no orphaned headings or sparse second page.
- MedTech summary contains no self-disqualifying gap language and retains the accurate 79% vacancy keyword-coverage link.
- MedTech C++ wording does not imply unverified standards experience.
- Both DOCX/PDF outputs pass final content, link and rendered-page inspection before delivery.

## Subtasks

- [x] Polish general resume | Align positioning, skills and experience with evidenced engineering work; remove weak wording and page-flow defects.
- [x] Enforce strict row occupancy | Reject final-line fills at or below 50% for every build; test the exact boundary.
- [x] Rephrase summary and skill grouping | Remove repeated generic claims and group programming languages with their Python ecosystem.
- [x] Update MedTech resume-fit | Remove gap language and make Windows security/C++ skills concrete without overstating evidence.
- [x] Inspect and deliver both resume formats | Verify DOCX/PDF parity, links, page count, rendered layout and candidate-facing quality.

## Pull-request allocation

- This task: general resume semantic content and shared task record, targeting dev.
- PR #5: vacancy-specific MedTech resume content on the persistent resume-fit branch.
