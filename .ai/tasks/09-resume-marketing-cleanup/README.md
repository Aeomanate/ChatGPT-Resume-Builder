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

- [x] Record historical MedTech tailoring commits | Preserve exact ownership of earlier commits for audit history only; this does not restore previous resume content, layout rules or generator behavior.

- [x] Polish general resume | Align positioning, skills and experience with evidenced engineering work; remove weak wording and page-flow defects.
- [x] Keep skill cells readable | Limit skill cells to two visual lines without deleting source terms.
- [x] Rephrase summary and skill grouping | Remove repeated generic claims and group programming languages with their Python ecosystem.
- [x] Update MedTech resume-fit | Remove gap language and make Windows-system/C++ skills concrete without overstating evidence.
- [x] Correct baseline evidence | Preserve the original source's Windows security details without adding unsupported claims.
- [x] Inspect and deliver both resume formats | Verify DOCX/PDF parity, links, page count, rendered layout and candidate-facing quality.

- [x] Record task and scope | Capture the original marketing-cleanup request and acceptance criteria.
- [x] Fixes | Improve general resume positioning and skill claims.

- [x] Correct general resume positioning and weak skill wording | Tighten the headline, summary and evidence-based skills without losing supported detail.
- [x] Polish general experience wording and remove low-value details | Clarify role evidence and remove weak or irrelevant claims.
- [x] Polish general resume positioning, skills and experience | Align the general resume with documented engineering experience.
- [x] Improve general resume page flow | Keep role headings and their supporting content together across pages.
- [x] Add a continuation cue for the split Gameloft entry | Identify the continued role clearly at the start of the next page.
- [x] Rebalance page flow before the Gameloft role | Keep the complete role heading and bullets together.
- [x] Keep education with the main resume body | Avoid isolating education on a separate page.
- [x] Remove duplicated game and AI skill detail | Retain useful terms without repeating experience claims.
- [x] Keep concise game and AI skills | Preserve relevant tools while removing redundant role details.
- [x] Review final output against the marketing-quality gate and deliver both formats | Record final DOCX/PDF quality review and delivery.
- [x] Preserve commit audit trail | Retain historical task labels and commit ownership during cleanup.
- [x] Add project stack rows | Historical project-stack organization is recorded for provenance only; no old behavior or code is restored.
- [x] Separate project stack rows | Historical separation of project technology lists is recorded for provenance only; no old behavior or code is restored.
- [x] Record additional historical commit mappings | Preserve exact ownership for additional historical MedTech commits; provenance only.

## Pull-request allocation

- This task: general resume semantic content and shared task record, targeting dev.
- PR #5: vacancy-specific MedTech resume content on the persistent resume-fit branch.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 35ba86e493359d0803b4b659e5b691b431ecfcd9 | Resume marketing cleanup | Record additional historical commit mappings | Adds exact mappings for additional historical MedTech tailoring commits; provenance only. This mapping does not restore previous behavior. |
| 0028cf1775f4132bc420b899d38f9aa2eda014c8 | Resume marketing cleanup | Separate project stack rows | Earlier removal of duplicated inline technology lists; audit provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| ee0884f7734b12b6404cd6f64f2436b872d41e4e | Resume marketing cleanup | Add project stack rows | Earlier project stack row organization; audit provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| 28e8cd9879564bdb02dd588bb46973d66daa7554 | Resume marketing cleanup | Polish general resume | Replaces weak general-resume positioning and skill claims with source-grounded wording. |
| 362c419eb496922e6513c30b30895c5dfb4618db | Resume marketing cleanup | Record task and scope | Adds the canonical Task 09 request, scope and acceptance criteria after implementation began. |
| eaa45f04d864f87569571c8cc20772e9b2e55cb2 | Resume marketing cleanup | Add a continuation cue for the split Gameloft entry | The commit adds the continuation cue for the Gameloft role on page two. |
| 65f83df9b73a0f766fb124cce8d3aab42fc29393 | Resume marketing cleanup | Add a continuation cue for the split Gameloft entry | The commit identifies the continued Gameloft role at the start of page two. |
| 260f139c406307b7dece4ad133240e354ef2054d | Resume marketing cleanup | Review final output against the marketing-quality gate and deliver both formats | The commit records the final DOCX/PDF quality review and delivery outcome. |
| c244351be8624f3d8996eeca636013edc6f878b4 | Resume marketing cleanup | Record historical MedTech tailoring commits | Restored evidence-backed C++ systems skills in the earlier MedTech tailoring pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| 45125bdac645f25b5ec5b1188b01efbcdcaffd7b | Resume marketing cleanup | Record historical MedTech tailoring commits | Balanced tailored summary and skills layout in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| c13fc20317d7b9a1e9dc70fbb52e0ecfb45a860e | Resume marketing cleanup | Record historical MedTech tailoring commits | Rebalanced contribution summary and engineering skills in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| f720fbb253498c135320c62e926637b6c466648a | Resume marketing cleanup | Record historical MedTech tailoring commits | Shortened the Windows systems skill row in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| dbdb68560b279c745892a7f6fa300967758a9cec | Resume marketing cleanup | Record historical MedTech tailoring commits | Restored C++ standards and synchronization keywords in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| cc868f35509b01733a54a3d15a281874254d53a3 | Resume marketing cleanup | Record historical MedTech tailoring commits | Rebalanced C++ standards and concurrency rows in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| 2f98938426dd0dc33723fe3016013286469153df | Resume marketing cleanup | Record historical MedTech tailoring commits | Balanced profile-switching evidence in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| a15136009bd27fcbe051015a66e8d5bfa8d0f471 | Resume marketing cleanup | Record historical MedTech tailoring commits | Fixed skill and experience row balance in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| 98d443b6205c28b3438cfdd5405fd76c93dc60c6 | Resume marketing cleanup | Record historical MedTech tailoring commits | Restored architecture and AI engineering relevance in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| f042fd2e7db406ff9ddfb8ff067483996486336b | Resume marketing cleanup | Record historical MedTech tailoring commits | Rebalanced architecture and networking rows in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| 602f7e26adec87cc60fd07acbeb4978618a608d7 | Resume marketing cleanup | Record historical MedTech tailoring commits | Retained Qt and explicit vacancy C++ standards in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| 2620a2b5b0fb308436a51eb920843de981e87ea0 | Resume marketing cleanup | Record historical MedTech tailoring commits | Scoped C++ skill claims to verified evidence in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
| d48ba8272e947f86f45abe024c0ae42a8cf39563 | Resume marketing cleanup | Record historical MedTech tailoring commits | Scoped the code-review claim to AI-assisted work in the earlier MedTech pass; provenance only. This mapping preserves provenance only and does not reinstate prior behavior. |
