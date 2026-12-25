# NIX Middle C++ Developer — Ukrainian cover letter and English resume

## Original request

“New resume and cover in ukrainian” followed by clarification: “Resume en. Cover ukr.”

Vacancy: https://www.work.ua/jobs/7800543/ — NIX, Middle C++ Developer.

## Severity

Substantial

## Status

PDF generated and delivered from the preserved Linux target-build artifact. PR #71 is reopened as a draft for correction review and remains unmerged. Wait for the user's corrections before starting another vacancy variant; apply general factual corrections to the general baseline first.

## Scope and factual constraints

- Produce an English tailored resume PDF and a Ukrainian cover letter.
- Use the resume builder as the only resume-generation path; deliver the PDF, not raw resume text or an intermediate DOCX.
- Tailor to the vacancy's C/C++, OOP/design patterns, STL, multithreading, Linux, cross-platform development and CMake requirements.
- Preserve factual distinctions: commercial C++ experience is 3 years 3 months; overall commercial experience is 4+ years. Do not present personal Linux or WinSock2 practice as commercial experience.
- Linux experience is basic personal use of Ubuntu/Mint/Debian, Bash scripting and terminal workflows. Networking experience is basic WinSock2 TCP/UDP, RAII wrappers, custom binary message serialization/parsing, and troubleshooting NAT/port-forwarding/firewall issues.
- Preserve truthful C++ evidence from SoftServe and Gameloft. Do not invent embedded, video-processing, 3D graphics, Linux production, or cross-platform commercial experience.
- Use the approved branch domain `systems`; branch: `resume-tailoring/systems/nix/middle-cpp-developer`.
- Cover letter must be Ukrainian; resume must be English.

## Acceptance criteria

- Resume content is evidence-led and mapped to the vacancy without overstating proficiency or experience.
- The summary's second paragraph naturally states: “My experience aligns with 89% of the weighted requirements for this role.” Only “89%” is linked to the canonical calculation section.
- Cover letter is concise, specific to NIX and consistent with resume claims.
- Generator tests, semantic verification, DOCX package validation and PDF conversion pass.
- Inspect every page of the final PDF for layout defects; report actual page count.
- Final delivery includes the verified PDF and Ukrainian cover-letter draft.

## Subtasks

- [x] Restore natural, non-forcing role-alignment claim in summary | Follow the resume standard: express the weighted 89% alignment as a plain conversational claim, with only the percentage linked to its calculation; retain the detailed breakdown in the private tailoring report.
- [x] Add vacancy coverage to the tailored summary | Display the weighted keyword-coverage percentage as a clickable link to its canonical calculation, then rebuild and repeat the required DOCX/PDF QA.
- [x] Keep internal fit score out of resume | Use the approved natural alignment sentence rather than an isolated QA-like score label.

- [x] Record original request | Preserve the user's exact request and implementation plan.
- [x] Approve systems domain | Record the approved vacancy domain and branch taxonomy.
- [x] Tailor English resume | Emphasize evidence relevant to the NIX C++ role.
- [x] Record evidence mapping | Document criterion weights, evidence levels and coverage.
- [x] Map commit ownership | Preserve exact task ownership for earlier commits.
- [x] Record tailoring progress | Track completed work and verification state.
- [x] Record approved domain and create vacancy branch from dev. | Create the approved vacancy branch from dev.
- [x] Review vacancy and source evidence against each requirement. | Map each vacancy criterion to source-backed candidate evidence.
- [x] Tailor English resume content and calculate keyword coverage. | Update authoritative resume content and calculate weighted coverage.
- [x] Draft Ukrainian cover letter (delivered in the handoff). | Prepare a concise Ukrainian letter consistent with the resume.
- [x] Uncouple generator tests | Remove fixed content assertions from generator tests.
- [x] Uncouple baseline-dependent tests so tailored resumes can be built. | Keep generator tests independent of baseline-specific content and IDs.
- [x] Generate DOCX/PDF using the repository workflow. | Build both formats from the authoritative semantic source.
- [x] Run automated validation and inspect every PDF page. | Verify tests, semantic input, package integrity and rendered pages.
- [x] Update task QA record and open PR to dev. | Record final QA and keep the focused PR against dev.
- [x] Reopen tailoring PR for correction review | Keep the delivered vacancy variant available for user feedback without merging it into the general baseline.





## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 27659f65a50663e93f393d5e0a6d3d8a7f560f87 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Record original request | Initial task record and complete ordered implementation plan; the initial commit subject omitted Harness task metadata. |
| cc7df285338ba9913945081c037ae4eeccbdaf51 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Approve systems domain | Records the user's approved systems domain and branch taxonomy update. |
| b798a65d87112b213f9b0ed9a8a102c02d30488f | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Tailor English resume | Applies vacancy-specific changes to the authoritative semantic resume content. |
| 702f70d336026ec1975b204da4aef828e04360d0 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Record evidence mapping | Adds the weighted vacancy criterion-to-evidence report. |
| 9160b4474e6f57796457fcdc93c037271d927d92 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Record tailoring progress | Updates completion state for the task and its subtask checklist. |
| 8f0a005bf6a22abd552973713d6d0d88f1710c0a | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Map commit ownership | Repairs the earlier commit subjects with exact task/subtask mappings and corrects the PR description. |
| bb7c1ca6a775b473022987f368280bcbada63bf3 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Restore natural, non-forcing role-alignment claim in summary | Records the approved natural wording in the tailored summary; exact mapping required because multiple late task entries were possible owners. |
| 00a07b1ceedf1b4bd34e9f24f36d2cb133b012f2 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Restore natural, non-forcing role-alignment claim in summary | Adds the approved conversational role-alignment sentence; exact SHA mapping resolves ambiguous late task ownership without rewriting history. |
| b4c4ed2cc1d40cebb45d92569fbc861ea0949f72 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Add vacancy coverage to the tailored summary | Introduces the summary coverage subtask and records the approved scope for the clickable weighted-coverage claim. |
| d05434b54a5847337f099607f3560738564ce5db | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Add vacancy coverage to the tailored summary | Adds the linked weighted-coverage claim; maps the legacy subject to its canonical task item without rewriting history. |
| acc5429bf58d0fd5ab21a5f3246ed0cae9521ff2 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Add vacancy coverage to the tailored summary | The legacy subject lacks canonical task metadata and matches multiple late task entries; map this exact commit to the approved summary-coverage change without rewriting history. |
| 5c931c44a291913cca3b1c1b0c5d1cdfcabc3c5d | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Add vacancy coverage to the tailored summary | The legacy linked-coverage commit has multiple possible late task owners; map it to the approved weighted-coverage summary change without rewriting history. |
| 7f299360579a4a02c15c64216aefbdb841bc33fc | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Keep internal fit score out of resume | This legacy commit removed the isolated internal fit-score presentation; preserve its exact ownership under the conversational summary requirement without rewriting history. |
| 5f7fd7fab478902a57a6b371259e2ca81b791277 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Keep internal fit score out of resume | This follow-up legacy commit also removes the isolated internal fit-score label; map it to the same approved conversational summary requirement. |
| b4c4ed2cc1d40cebb45d92569fbc861ea0949f72 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Add vacancy coverage to the tailored summary | Legacy subject records the missing coverage-summary correction; map it to the approved linked weighted-coverage change. |
| d05434b54a5847337f099607f3560738564ce5db | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Add vacancy coverage to the tailored summary | Legacy subject introduces the linked vacancy-coverage change; preserve its exact ownership under the canonical summary subtask. |
| bb7c1ca6a775b473022987f368280bcbada63bf3 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Restore natural, non-forcing role-alignment claim in summary | Legacy commit records the approved natural role-alignment wording; map it to the final conversational summary requirement. |
| 00a07b1ceedf1b4bd34e9f24f36d2cb133b012f2 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Restore natural, non-forcing role-alignment claim in summary | Legacy commit refines the natural role-alignment phrase; map it to the final conversational summary requirement. |
| 3343204c8884950291ccb151ed47b716f9ee94eb | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Restore natural, non-forcing role-alignment claim in summary | Legacy commit records the user's approved role-alignment wording; map it to the final conversational summary requirement. |
| dce92da7692a515a8ed86a3631275fe98d7e9bb9 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Restore natural, non-forcing role-alignment claim in summary | Legacy commit updates the tailoring report to match the approved natural wording; map it to the final conversational summary requirement. |
| d0c45e63e5627e10c480cd6efd1846fd835d4651 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Uncouple baseline-dependent tests | Removes fixed general-resume assumptions from generator tests so tailored content is accepted. |
| a24ee4865e4f462bb11dfdc7655012a8325575e0 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Uncouple generator tests | Replaces fixed general-resume assertions with structure-focused validation for tailored content. |


## Current QA

- Full target build run `51803505299` generated the DOCX and PDF and completed the Linux generator, full target repetition inventory, work-context build, isolated target checks and artifact preservation. Its commit-subject gate failed on `b4c4ed2cc1d40cebb45d92569fbc861ea0949f72`; a later PR run `51804476954` exposed `d05434b54a5847337f099607f3560738564ce5db`. Exact task mappings and checklist ownership now exist for both, but the latest branch head did not receive another full run because the pinned Harness checker still needs its follow-up mapping fix.
- The generated PDF content did not change after artifact generation; later commits only updated task evidence and synchronized the post-delivery correction workflow. The delivered PDF remains the verified artifact from run `51803505299`.
- The current `dev` workflow is Ubuntu/Linux-only and contains no Windows build job. `linux-only-ci.test.js` explicitly rejects `windows-latest`, `windows-build`, `build.bat` and `setup-python`; no Windows job was skipped.
- PDF: 1 page, 10 × 14 inches; Nunito Sans and DejaVu Sans embedded. The natural 89% summary claim is present, with only the percentage linked to the canonical calculation. DOCX package integrity and hyperlink relationship passed; the rendered PDF was visually inspected with no clipping or overflow.
- PDF SHA-256: `06f9df349b5923619b0020eb10e585959f1e4d84c3427d93ec41e908e7ad73bb`.
