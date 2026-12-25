# NIX Middle C++ Developer — Ukrainian cover letter and English resume

## Original request

“New resume and cover in ukrainian” followed by clarification: “Resume en. Cover ukr.”

Vacancy: https://www.work.ua/jobs/7800543/ — NIX, Middle C++ Developer.

## Severity

Substantial

## Status

In progress.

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
- Cover letter is concise, specific to NIX and consistent with resume claims.
- Generator tests, semantic verification, DOCX package validation and PDF conversion pass.
- Inspect every page of the final PDF for layout defects; report actual page count.
- Final delivery includes the verified PDF and Ukrainian cover-letter draft.

## Subtasks

- [x] Record original request
- [x] Approve systems domain
- [x] Tailor English resume
- [x] Record evidence mapping
- [x] Map commit ownership
- [x] Record tailoring progress
- [x] Record approved domain and create vacancy branch from dev.
- [x] Review vacancy and source evidence against each requirement.
- [x] Tailor English resume content and calculate keyword coverage.
- [x] Draft Ukrainian cover letter (delivered in the handoff).
- [x] Uncouple generator tests | Remove fixed content assertions from generator tests.
- [x] Uncouple baseline-dependent tests so tailored resumes can be built.
- [ ] Generate DOCX/PDF using the repository workflow.
- [ ] Run automated validation and inspect every PDF page.
- [ ] Update task QA record and open PR to dev.


## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 27659f65a50663e93f393d5e0a6d3d8a7f560f87 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Record original request | Initial task record and complete ordered implementation plan; the initial commit subject omitted Harness task metadata. |
| cc7df285338ba9913945081c037ae4eeccbdaf51 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Approve systems domain | Records the user's approved systems domain and branch taxonomy update. |
| b798a65d87112b213f9b0ed9a8a102c02d30488f | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Tailor English resume | Applies vacancy-specific changes to the authoritative semantic resume content. |
| 702f70d336026ec1975b204da4aef828e04360d0 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Record evidence mapping | Adds the weighted vacancy criterion-to-evidence report. |
| 9160b4474e6f57796457fcdc93c037271d927d92 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Record tailoring progress | Updates completion state for the task and its subtask checklist. |
| 8f0a005bf6a22abd552973713d6d0d88f1710c0a | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Map commit ownership | Repairs the earlier commit subjects with exact task/subtask mappings and corrects the PR description. |
| d0c45e63e5627e10c480cd6efd1846fd835d4651 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Uncouple baseline-dependent tests | Removes fixed general-resume assumptions from generator tests so tailored content is accepted. |
| a24ee4865e4f462bb11dfdc7655012a8325575e0 | NIX Middle C++ Developer — Ukrainian cover letter and English resume | Uncouple generator tests | Replaces fixed general-resume assertions with structure-focused validation for tailored content. |
