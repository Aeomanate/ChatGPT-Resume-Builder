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

- [x] Record approved domain and create vacancy branch from dev.
- [x] Review vacancy and source evidence against each requirement.
- [x] Tailor English resume content and calculate keyword coverage.
- [x] Draft Ukrainian cover letter (delivered in the handoff).
- [ ] Generate DOCX/PDF using the repository workflow.
- [ ] Run automated validation and inspect every PDF page.
- [ ] Update task QA record and open PR to dev.
