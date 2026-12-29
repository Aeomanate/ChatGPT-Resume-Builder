# MWDN Linux Software Developer tailoring

## Status

In progress. Vacancy-specific work is isolated on `resume-tailoring/systems/mwdn/linux-software-developer`.

## Original request

> [https://jobs.mwdn.com/careers/co/ukraine/7A.579/linux-software-developer/all/](https://jobs.mwdn.com/careers/co/ukraine/7A.579/linux-software-developer/all/)  
> Resume + pdf cover.

The user authorized proceeding with documented gaps and confirmed no Docker or Podman experience.

## Severity

Substantial

## Priority

P2 — A vacancy-specific application deliverable; no shared-branch or release blocker.

## Context and constraints

- Start from the complete general baseline on `dev`; do not use another vacancy branch as the source.
- The approved domain is `systems`; it covers systems software, infrastructure, low-level programming and developer tooling. The vacancy's endpoint-security product is a systems-software role.
- The vacancy is a Senior Linux Software Developer role for endpoint security. Its material criteria include 5+ years of Linux development, Linux user-space knowledge, C++, Python, TCP/IP, security protocols and cryptography, troubleshooting, multi-distribution development, and AI-assisted development. Kernel, Docker/containers, CI/CD, cloud, multi-distribution support and performance work are listed as advantages.
- Candidate has 4+ years of commercial software experience. Do not claim 5+ years of Linux development or professional Linux development.
- Linux evidence is basic personal use: Ubuntu, Linux Mint and Debian; Bash scripting; system-parameter tuning; terminal/Vim work; SSH-enabled Kindle firmware reinstallation and file synchronization. This is not Linux software development or multi-distribution product support.
- Networking evidence is basic personal WinSock2 use: TCP/UDP connections, RAII wrappers, a custom binary message format (headers, parsing and serialization), and troubleshooting NAT, port forwarding and firewall exclusions.
- C++/Python, multithreading, IPC, Protobuf, Windows services, ETW, GitLab CI/CD, AI-assisted engineering and troubleshooting are supported by the general baseline.
- Security-adjacent evidence includes Windows service access control (restricted virtual account and DACL/ACE configuration) and memory-level anti-cheat work in a commercial game. Do not present this as Linux endpoint-security product development.
- No Docker or Podman experience. Do not list container technologies as candidate skills.
- No cloud-native or Linux-kernel development experience is established. Do not claim either.
- Preserve the distinction between commercial experience and personal/independent work. Preserve proficiency qualifiers.
- Select work-history roles by vacancy relevance under `.ai/standards/resume-content.md`. Omit teaching roles because this vacancy has no teaching, mentoring, coaching or directly relevant people-development responsibilities. Preserve all relevant evidence and factual claims in retained roles.
- Keep client identity, client product names and client-specific identifiers confidential.
- Do not change the general resume baseline or formatting definitions. Use this branch for this vacancy only.
- The user requested PDF deliverables. Generate DOCX internally for builder source and QA; deliver only the resume PDF and cover-letter PDF.
- Resume summary retains the three required paragraphs and includes the weighted keyword-coverage percentage linked to the canonical calculation policy.
- Cover letter uses only ordinary Word paragraphs with default Word settings and contains only the letter body.

## Acceptance criteria

- The complete vacancy is mapped to direct, partial, unsupported or unknown candidate evidence using the canonical weights.
- The Linux experience gap is represented accurately in the tailoring report and is not inflated in candidate-facing content.
- The tailored resume emphasizes supported C++ systems, event-driven architecture, networking fundamentals, Python, CI/CD, debugging and security-adjacent evidence.
- Work-history selection follows vacancy relevance: retain SoftServe, Python Bot and Gameloft evidence that strengthens this application; omit Beetroot Academy and GoITeens teaching roles. Retain relevant facts and claims without enforcing baseline bullet counts.
- The cover letter is tailored, factual and avoids claims of professional Linux development, container experience or endpoint-security product ownership.
- The builder produces valid DOCX/PDF outputs without changes to formatting definitions.
- Both resume formats pass factual/editorial, package, link and rendered-page QA. The cover letter PDF is checked for default formatting and letter-body-only structure.
- Only the resume PDF and cover-letter PDF are delivered.
- The tailoring report records weighted coverage, gaps, content decisions, build evidence and QA outcome.

## Subtasks

- [x] Capture MWDN tailoring request | Record vacancy scope, evidence boundaries and the complete plan before implementation.
- [x] Map vacancy criteria to candidate evidence | Score every distinct requirement with the canonical weights and evidence levels.
- [x] Tailor resume semantic content | Update vacancy-specific headline, summary, skills and experience on this branch.
- [x] Document content decisions | Record retained, compressed and omitted material with vacancy-based reasons.
- [x] Refine vacancy coverage | Deduplicate repeated criteria and correct the linked percentage.
- [x] Restore skill values | Ensure all tailored skill labels and values remain populated.
- [x] Preserve experience heading semantics | Retain bold dates, stack labels and explicit line breaks.
- [x] Record resume tailoring progress | Append exact implementation labels and completed semantic-edit status.
- [x] Record cover letter draft | Save the complete letter source for default-format PDF generation.
- [x] Refresh latest Harness pin | Set the gitlink to the exact current Harness dev SHA after the required freshness failure.
- [x] Align reusable workflow with stable pin | Verify the consumer CI caller uses the same exact Harness dev SHA.
- [x] Record stale Harness pin finding | Record the freshness failure and same-PR correction in the tailoring report.
- [x] Repair commit task mappings | Map assistant-authored commits to their exact task items without rewriting history.
- [x] Restore baseline summary direction | Retain the required career-path summary wording.
- [x] Correct vacancy role selection | Omit unrelated teaching roles under the canonical relevance policy.
- [x] Draft cover letter | Produce a factual letter using the requested default Word formatting.
- [x] Generate resume and cover PDFs | Run the mandatory repository builder and Linux CI conversion.
- [x] Inspect generated artifacts | Verify content, links, default letter formatting and every rendered PDF page.
- [x] Record final tailoring and QA report | Capture weighted score, gaps, role decisions, validation and both PDF deliverables.

## Pull-request allocation

- This task: MWDN vacancy-specific resume and cover-letter content on the persistent vacancy branch.


## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| c1e6ae18b6a0b9b01874caeea441a18835f61063 | MWDN Linux Software Developer tailoring | Capture MWDN tailoring request | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| 428a71a8c49b74f8d67be52d601a7b126177fe71 | MWDN Linux Software Developer tailoring | Tailor resume semantic content | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| 35c634bf3825533bed89b73f2d6e3e29360ccf22 | MWDN Linux Software Developer tailoring | Refine vacancy coverage | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| 246988b5e96a76a25af7731ad80857c69cfc56e5 | MWDN Linux Software Developer tailoring | Restore skill values | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| 01552385b21fd1cdc9f27df3bfbf077772219fd6 | MWDN Linux Software Developer tailoring | Preserve experience heading semantics | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| dc06dffb097ed276e909da694f65a7a27bf27a66 | MWDN Linux Software Developer tailoring | Record resume tailoring progress | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| c680fa39aac674f1cfaede6e146909a68ac7857b | MWDN Linux Software Developer tailoring | Document content decisions | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| f0280c19b784f241f0e27a95a995e43eeaab05d0 | MWDN Linux Software Developer tailoring | Draft cover letter | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| 0de27f01b5e9c80caf9ca78489793fabfc759ffd | MWDN Linux Software Developer tailoring | Record cover letter draft | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| 42a5caf3edd626f3e81fe0b219abf721e6f5d897 | MWDN Linux Software Developer tailoring | Record stale Harness pin finding | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| d4bc9fe70b881fec6fdcde820ae91810f5d0303a | MWDN Linux Software Developer tailoring | Align reusable workflow with stable pin | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| 4c4c95d7265af216eb9fb6bf7e9fa6cc343ddc5d | MWDN Linux Software Developer tailoring | Refresh latest Harness pin | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| 9a3cd4a52ae780a95a0a41987ab31f157a6b1810 | MWDN Linux Software Developer tailoring | Refresh latest Harness pin | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| 249fcaab72df9c4b730786a4d5e0c51e98f4cc8d | MWDN Linux Software Developer tailoring | Refresh latest Harness pin | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |
| 04b24b51d18f93e61c729c1312ff7c25e51faa43 | MWDN Linux Software Developer tailoring | Refine vacancy coverage | Assistant-authored commit subject predates the required bracketed task format; preserve its original change. |


## User-approved follow-up — NDA-safe cover-letter references and MWDN role selection

### Original request

> Prepare corrections for this repo and if needed for the harness. Then we'll try again. You must do great one-shot result based only on repo instructions. Prev session summary shouldn't be used as a source of truth - make to the harness repo such change to rules, using existing pr.

> Continue. Include the cover-letter examples in the repository and remove confidential client, product and platform identifiers and associated tags so the published material complies with the confidentiality requirement.

### Scope and constraints

- Add the user's original cover-letter examples to the resume repository as versioned source material, preserving their wording and voice.
- Required examples: Epic Games; C++/Windows service or low-level ETW role; Mobilunity; Farom Studio.
- Remove confidential client, product and platform identifiers, associated tags, links, project names and client-specific details from the published reference examples. Replace necessary context with generic descriptions that preserve the candidate's truthful contribution.
- Keep confidential client/product identity and client-specific identifiers out of all authored repository content, generated artifacts, examples, metadata, tests, commit messages and PR text.
- The exact original letter texts were recovered from the user's project attachment `My-cover-letters.txt` (four distinct examples; one low-level example appears twice verbatim). Use that source as the authority. Preserve the original voice and factual meaning while removing confidential client/product identities, platform-brand references and associated tags from the repository copy.
- Keep the archive in a canonical source location and make it a required input in the resume-generation workflow. Report which examples were consulted for each new letter.
- Correct MWDN role selection according to the existing vacancy-relevance standard: omit Beetroot Academy and GoITeens because this vacancy has no teaching, mentoring, coaching or directly relevant people-development responsibilities. Preserve the complete general baseline unchanged.
- Reuse this MWDN PR and the existing Harness instruction-loading PR where their owning scope applies; do not create duplicate PRs.

### Acceptance criteria

- All four original examples are present in the repository after user-supplied source recovery.
- Every example passes a confidentiality scan for the prohibited brand/product identifiers, tags, links and client-specific references.
- The sanitized examples preserve the original voice and truthful technical content.
- The resume-generation workflow requires the canonical reference set before drafting and defines behavior when it is unavailable.
- The MWDN task, tailored semantic content and report agree with the vacancy-relevance standard; teaching roles are omitted with explicit reasons.
- Harness summary continuation rules direct the agent to complete target-workflow source-material reads and report missing required inputs before proceeding.
- Existing owning PRs contain the changes; no duplicate PR is created.
- Exact-head checks pass and all deliverables pass rendered-document QA before delivery.

### Ordered subtasks

- [x] Capture NDA-safe cover-letter reference request | Record the user's request, constraints and source dependency before implementation.
- [x] Recover cover-letter source | Read the project attachment and identify the four distinct originals.
- [x] Add sanitized cover-letter reference examples | Preserve voice and remove confidential identifiers, tags and links.
- [x] Require canonical cover-letter references | Update the canonical resume-generation workflow and source inventory.
- [x] Reconcile vacancy-specific role selection | Omit unrelated MWDN teaching roles and update the tailoring report.
- [ ] Complete Harness continuation source gate | Extend the existing instruction-loading task/PR only where a concrete gap exists.
- [x] Rebuild and inspect MWDN deliverables | Verify resume and cover PDFs, factual accuracy and every rendered page.
- [ ] Validate exact PR heads | Run all available checks, fix defects and prepare PRs for review.


## Source recovery record — cover-letter examples

The project attachment `My-cover-letters.txt` was reopened and read in full. It contains four distinct examples: a low-level C++/Windows service application (duplicated verbatim in the source), Epic Games, Mobilunity and Farom Studio. The duplicate is represented once in the repository reference set. The separate `My-additional-knowledge-out-of-resume.txt` source was also reopened and read in full.

- [x] Read original source attachment | Confirm all four distinct examples and the duplicate.
- [x] Confirm NDA transformation scope | Remove client identity, client product names and confidential identifiers; remove platform-brand references requested by the user from the published examples and tags.
- [x] Publish sanitized reference examples | Add the four examples under the canonical resume source-material directory.
- [x] Make the sanitized examples mandatory for letter drafting | Update the canonical resume-generation workflow and source inventory.
- [ ] Run confidentiality scan | Search all authored files, task metadata, PR text and example tags for prohibited identifiers and related client-specific details.


## Confidentiality review of reference set

- [x] Scan published examples for excluded client and product identities | No prohibited client or product identity is present in the sanitized reference file.
- [x] Scan published examples for excluded platform-brand references | No excluded platform-brand reference is present in the sanitized reference file.
- [x] Review tags and metadata | The reference file contains no external tags, client-specific links or product identifiers.
- [ ] Review complete PR content and metadata | Confirm the PR body, changed paths and all new commit messages contain no confidential client or product identifiers.


### Validation correction

- [x] Correct role-selection regression test | Align the test fixture with the vacancy-tailored three-role document while preserving the complete general baseline on the integration branch.
- [x] Repair role-selection commit ownership mapping | Give the CI-rejected role-selection commit one unique exact-SHA task mapping.
- [x] Restore baseline work history and summary | Preserve all five baseline roles and the career-summary wording before vacancy-specific role selection.
- [x] Complete reference archive task record | Record the recovered source, confidentiality scope and canonical archive requirements.
- [x] Compress resume content for page balance | Preserve all relevant facts while reducing line wraps and avoiding a sparse second page.
- [x] Rebuild and inspect resume artifacts | Generate DOCX/PDF from the corrected semantic source and inspect all rendered pages.
- [ ] Complete exact-head CI and QA | Resolve commit metadata and all applicable checks before handoff.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 5f0ea932b9f6ce051512d71bc6eb6b0f79a2a8f2 | MWDN Linux Software Developer tailoring | Correct vacancy role selection | The historical commit subject uses this exact subtask label; the duplicate later checklist label is renamed to preserve one canonical owner. |
| 626afa2c541387896b847515e2aeaed2f1d5d998 | MWDN Linux Software Developer tailoring | Correct vacancy role selection | The historical commit shares this exact subject label and task tree; retain its ownership with an exact SHA mapping. |
| 5038586d924e600db0e928b642f48e8f3ee6dc53 | MWDN Linux Software Developer tailoring | Correct vacancy role selection | The historical task-status correction shares the same duplicated task item; retain its ownership with an exact SHA mapping. |
| 7d3a123b609b0e0175e7a0ac0f7819d1e5780c0b | MWDN Linux Software Developer tailoring | Restore baseline work history and summary | The historical commit records the five-role baseline and summary requirement before vacancy-specific role selection. |
| 6d315b3d2a59e0f4fdf44b8dcbc1e45505918b54 | MWDN Linux Software Developer tailoring | Recover cover-letter source | The historical commit records recovery of the original project attachment and confidentiality handling. |
| f38e5bc736ced048fa42aa5935ba6008576034da | MWDN Linux Software Developer tailoring | Require canonical cover-letter references | The historical commit makes the sanitized canonical examples a required drafting input. |
| 4a66d7310035dfa4168c335ee473b8b9a6172dc6 | MWDN Linux Software Developer tailoring | Complete reference archive task record | The historical commit records the sanitized examples and confidentiality scope in the task record. |
| 1977fc4ddf1bfb28dc8a395f5855ba9e96e8221d | MWDN Linux Software Developer tailoring | Add sanitized cover-letter reference examples | The historical commit adds the canonical reference archive; explicit SHA ownership resolves the late task history. |
