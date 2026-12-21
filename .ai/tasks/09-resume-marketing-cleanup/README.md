# Resume marketing cleanup

## Original task

“Remove the vacancy-gap sentence, make the security skill concrete, and check for weak or awkward resume content before delivery.”

## Severity

Substantial

## Context and constraints

- Keep the general resume broadly positioned for software engineering; keep vacancy-specific wording on the persistent resume-fit branch.
- Preserve factual accuracy and proficiency qualifiers. Do not claim medical-device, clinical, regulatory or quality-system experience.
- Keep vacancy-gap analysis in the tailoring report, never in candidate-facing resume copy.
- Windows-system wording stays within supported evidence: ETW, IPC, asynchronous/multithreaded work and limited-permission environments. Do not claim Session 0, restricted virtual accounts, DACL/ACE, process tracking or session recovery without primary evidence.
- Remove low-value details without deleting relevant technical evidence.

## Acceptance criteria

- General headline presents one coherent software-engineering identity.
- Summary is evidence-led and avoids generic self-praise.
- Windows-system skills use only source-supported ETW, IPC and limited-permission claims; unverified Session 0, restricted virtual accounts, DACL/ACE, process tracking and session recovery are excluded.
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
- [x] Update MedTech resume-fit | Remove gap language and make Windows-system/C++ skills concrete without overstating evidence.
- [x] Correct baseline evidence | Remove unsupported Windows security details and keep only source-supported ETW/IPC and limited-permission wording.
- [x] Inspect and deliver both resume formats | Verify DOCX/PDF parity, links, page count, rendered layout and candidate-facing quality.

## Pull-request allocation

- This task: general resume semantic content and shared task record, targeting dev.
- PR #5: vacancy-specific MedTech resume content on the persistent resume-fit branch.
