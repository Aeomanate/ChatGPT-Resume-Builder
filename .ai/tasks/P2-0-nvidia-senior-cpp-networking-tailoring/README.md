# NVIDIA Senior C/C++ Software Engineer tailoring

## Status

Completed and delivered. PR #68 is closed without merging; the vacancy branch is retained as an archived deliverable. No further work is pending.

## Original request

Reconstructed from the current conversation: the user supplied NVIDIA vacancy JR2028804 (Senior C/C++ Software Engineer) and asked for a tailored resume. The user agreed to try the networking-systems direction.

## Severity

Substantial

## Priority

P2 — A vacancy-specific application deliverable; no shared-branch or release blocker.

## Context and constraints

- Base the tailoring on the complete general resume at `AeoCurResumeBuilder/definitions/content.json`, never on another vacancy branch.
- The approved domain is `networking-systems`: systems and network-protocol engineering for NIC/DPU and data-center infrastructure. This describes the vacancy domain, not the candidate's current expertise.
- Preserve the distinction between commercial experience and independent AI harness development. Do not inflate C/C++ tenure to the vacancy's 5+ years or present personal networking/Linux exposure as professional work.
- Networking evidence is basic personal experience: WinSock2 TCP/UDP connections, RAII wrappers, a custom binary message format with headers/parsing/serialization, and troubleshooting NAT, port forwarding and firewall exclusions.
- Linux experience is basic personal use (Ubuntu, Mint, Debian, Bash/terminal). The user also reinstalled Kindle firmware for SSH-enabled file transfer; this is personal device setup, not firmware development or verification.
- English is B2 / Upper-Intermediate. Education is a Master's degree in Applied Mathematics (2020).
- Keep AI harness development as independent engineering evidence, separate from paid employment and commercial tenure.
- Preserve confidentiality: omit client identity, client product names and client-specific identifiers.
- Do not change the general resume baseline or formatting definitions. Use this branch for this vacancy only.
- The user requested only a PDF as the delivered artifact. Generate the DOCX as the builder's source/intermediate and for QA, but provide only the PDF to the user.
- Preserve the resume's three-paragraph summary direction and use the documented evidence-based keyword coverage calculation/link.

## Acceptance criteria

- Vacancy requirements are mapped to direct, partial, unsupported or unknown candidate evidence with the prescribed weights.
- The tailored resume uses only supported claims and clearly separates independent project work from employment.
- The summary retains all three required purposes and contains a linked, accurately labelled keyword-coverage percentage.
- Irrelevant content is removed or compressed only with a documented vacancy-based reason; no unsupported claim is added.
- The generator builds a valid DOCX and PDF without changing formatting definitions.
- Both generated formats pass factual/editorial and rendered-artifact QA; only the PDF is delivered.
- A concise tailoring report records the weighted criterion breakdown, gaps, content decisions and QA result.

## Subtasks

- [x] Capture NVIDIA tailoring request | Record scope, constraints, evidence boundaries and the complete plan before implementation.
- [x] Record approved tailoring domain | Add the user-approved networking-systems tag and its selection rationale.
- [x] Map vacancy criteria to evidence | Score each distinct requirement using the resume standard and source evidence.
- [x] Tailor resume semantic content | Update only vacancy-specific content on this branch; preserve evidence and qualifiers.
- [x] Document content decisions | Record retained, compressed and omitted material with vacancy-based reasons.
- [x] Generate DOCX and PDF | Run the repository build without changing formatting definitions.
- [x] Inspect generated artifacts | Verify content, links, layout and every rendered PDF page.
- [x] Record final tailoring and QA report | Capture weighted score, material gaps, validation and PDF delivery.
- [x] Refine summary from user feedback | Remove the claim about expanding into networking/low-level systems; retain only the user's stated long-term leadership/architecture direction.
- [x] Improve summary selection rules | Build the strongest evidence-led summary from all available sources and make that the default without requiring user feedback.
- [x] Remove baseline-specific test coupling | Delete the test that hard-coded the general resume's role/bullet counts; retain content-independent generator and structural validation.
- [x] Synchronize branch with latest dev | Preserve the vacancy-specific changes while integrating the latest development baseline and rules.
- [x] Correct report and QA after dev sync | Align project inclusion, test totals, CI status and artifact QA with verified current results.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| `be169e6f0290ac189f2e98ee1d17cff46f021e60` | NVIDIA Senior C/C++ Software Engineer tailoring | Remove baseline-specific test coupling | Append-only repair: the commit subject predates the task-linked format; the exact subtask is uniquely recorded in the current task history. |

## Pull-request allocation

- [PR #68](https://github.com/Aeomanate/ChatGPT-Resume-Builder/pull/68) — closed without merging; vacancy branch retained and synchronized with the latest `dev`.
