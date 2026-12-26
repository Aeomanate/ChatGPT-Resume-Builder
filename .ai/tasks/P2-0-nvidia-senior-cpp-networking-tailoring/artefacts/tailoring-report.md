# NVIDIA JR2028804 — tailoring and QA report

## Vacancy

[NVIDIA Senior C/C++ Software Engineer — JR2028804](https://nvidia.wd5.myworkdayjobs.com/en-US/NVIDIAExternalCareerSite/job/Ukraine-Kyiv/Senior-C-C---Software-Engineer_JR2028804)

The role is in NVIDIA Networking and focuses on NIC/DPU firmware design and verification, data-center management standards/protocols, hardware launches, and work from pre-silicon through product lifecycle. It asks for 5+ years of C/C++ development including embedded systems and binary network protocols, a technical degree, and advanced English.

## Weighted keyword coverage

Scoring follows `.ai/standards/resume-content.md`: direct evidence = 1.0, partial/adjacent = 0.5, unsupported/unknown = 0. Weights: must-have 2, responsibility 1.5, preferred 1. The result is evidence coverage, not an ATS score or hiring probability.

| Category | Vacancy criterion | Weight | Evidence and score | Earned |
|---|---|---:|---|---:|
| Must-have | 5+ years C/C++, embedded systems and binary network protocols | 2 | Partial (0.5): 3 years 3 months in commercial C++ roles; basic personal WinSock2 TCP/UDP and custom binary messages; no embedded firmware development or verification. Personal Kindle firmware reinstallation does not establish that experience. | 1.00 |
| Must-have | Higher IT/technical education | 2 | Direct (1.0): Master's degree in Applied Mathematics | 2.00 |
| Must-have | Advanced English | 2 | Partial (0.5): documented B2 / Upper-Intermediate | 1.00 |
| Must-have | Learning, research and task analysis | 2 | Direct (1.0): six POCs, eight solution architectures and 15 DRDs | 2.00 |
| Must-have | Cross-team collaboration, communication and Scrum orientation | 2 | Partial (0.5): international/multicultural team and multi-repository collaboration; Scrum-specific evidence is not documented | 1.00 |
| Must-have | Inspect and improve code, processes and architecture | 2 | Direct (1.0): ETW architecture, process-state cache, isolated library and documented solution designs | 2.00 |
| Must-have | Design, implement, debug and test complex software | 2 | Direct (1.0): Windows service/library, concurrency investigation and automated CLI verification | 2.00 |
| **Must-have subtotal** |  | **14** |  | **11.00** |
| Responsibility | NIC/DPU firmware design and verification | 1.5 | Unsupported (0): no NIC/DPU firmware design, embedded development or firmware verification; personal Kindle firmware reinstallation is not equivalent | 0 |
| Responsibility | Implement data-center management standards/protocols | 1.5 | Partial (0.5): personal custom binary message format and TCP/UDP; no data-center management standards | 0.75 |
| Responsibility | Launch hardware; ensure security, reliability and performance | 1.5 | Partial (0.5): adjacent Windows service security/reliability work; no hardware launches | 0.75 |
| Responsibility | Collaborate across NVIDIA teams and share technologies | 1.5 | Partial (0.5): cross-functional and multi-repository work, but no NVIDIA product-team experience | 0.75 |
| Responsibility | Work from pre-silicon through the product lifecycle | 1.5 | Unsupported (0): no pre-silicon/hardware lifecycle experience | 0 |
| **Responsibility subtotal** |  | **7.5** |  | **2.25** |
| Preferred | Deep networking, NVIDIA solutions, management protocols and troubleshooting | 1 | Partial (0.5): basic WinSock2, TCP/UDP, NAT, port forwarding and firewall troubleshooting; no NVIDIA networking or management protocols | 0.50 |
| Preferred | R&D mindset, edge cases and cross-functional architecture work | 1 | Direct (1.0): research, architecture proposals and verification of concurrency/deadlock edge cases | 1.00 |
| Preferred | Test automation, test-case design and automated frameworks | 1 | Partial (0.5): automated CLI verification and unit/manual tests; no firmware/performance test framework | 0.50 |
| Preferred | Build systems, version control, Linux administration, Bash/Python and ADA SPARK | 1 | Partial (0.5): CMake, Conan, Git, GitLab CI/CD, GitHub Actions, Bash/Python and basic Linux use, including personal Kindle firmware reinstallation and SSH file transfer; no ADA SPARK or Linux administration | 0.50 |
| **Preferred subtotal** |  | **4** |  | **2.50** |
| **Total** |  | **25.5** | **15.75 / 25.5 × 100 = 61.76%, rounded** | **62%** |

## Content decisions

- Summary uses three complementary evidence sources rather than focusing only on the latest SoftServe role: commercial C++ feature ownership at Gameloft, ETW-based Windows systems design at SoftServe, and measurable Python automation impact at 3DHub. It retains the user's Team Lead/Tech Lead/Architect direction and the 62% coverage link.
- Final summary text:
  1. C++-focused Software Engineer with a career spanning 4+ years of commercial experience in game development, Python automation and Windows systems engineering, including 3 years 3 months in C++ roles.
  2. I take ownership of complex engineering work from investigation and design through implementation and verification. I led five major features across three updates of a commercial Nintendo Switch game, designed ETW-based Windows components to address event-tracking and concurrency problems, and built Python automation that cut order-processing time by 90%.
  3. I aim to grow toward Team Lead/Tech Lead or Software Architect, developing broad knowledge of production systems and delivering effective customer solutions. Vacancy keyword coverage: 62%.
- Summary policy and generation workflow now require the best available evidence-led synthesis by default; user confirmation is not requested when source evidence is sufficient.
- Preserved the exact B2 English qualifier and the distinction between 4+ years of overall commercial experience and 3 years 3 months in commercial C++ roles.
- Kept networking and Linux as personal/basic experience; neither is presented as professional embedded or firmware work.
- Kept SoftServe systems work, Python automation and the most relevant Gameloft C++ systems evidence.
- The independent AI engineering harness was not included as a resume project: it remains separate from employment and commercial C++ tenure, and its workflow/tooling focus does not materially strengthen this vacancy's firmware/networking match.
- Removed teaching roles and lower-relevance game-specific details; compressed related bullets while retaining the core supported outcomes and metrics.
- Removed the client-specific identifier from the SoftServe heading.
- No firmware-development, embedded-development, data-center protocol, hardware-launch, advanced-English, Linux-administration, ADA SPARK or NVIDIA-networking claims were added. The personal Kindle firmware reinstall is not presented as firmware engineering.
- One-page layout was achieved through compression, not a change to page geometry or typography.

## Validation and artifact QA

- Tailored semantic input: `verify.py` passed.
- Generator layout diagnostics: 5 skill rows checked; maximum 2 visual lines; pass.
- Generator: DOCX built successfully.
- PDF: 1 page, original 10 × 14-inch page geometry, Nunito Sans embedded.
- Coverage hyperlink: present in the DOCX and PDF.
- Final PDF rebuilt from the exact current CI work-context snapshot after summary refinement; one page, original 10 × 14-inch page geometry, Nunito Sans embedded.
- Final PDF text extraction and visual inspection: completed; no clipped text, orphaned headings, placeholders or client-specific identifiers found. The 62% coverage hyperlink is present.
- Generator regression suite: 35/35 tests pass on the synchronized branch snapshot; the general-resume baseline content remains unchanged.
- Removed the invalid `test_baseline_preserves_original_role_bullet_counts` assertion. It hard-coded the general resume's exact employer bullet counts and incorrectly rejected legitimate vacancy-tailored content. Generator tests now validate schema, layout, OOXML/package integrity and other content-independent invariants instead of requiring tailored resumes to duplicate the general baseline.
- The latest post-sync push CI passed: Harness pin freshness, repository utility regressions, workflow-definition validation, Harness baseline checks, fast repetition review, target semantic-input validation, target Markdown links and optional target checks. Full target repetition inventory, PR commit-range validation and target artifact upload were skipped for this push event.

## Delivery

- PDF: `Oleksiy-Zyuz-Senior-C-Cpp-Software-Engineer.pdf`
- DOCX was generated and inspected as the source/intermediate; only the PDF is intended for user delivery.
