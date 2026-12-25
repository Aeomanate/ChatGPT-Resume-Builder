# NIX Middle C++ Developer — tailoring report

Vacancy: https://www.work.ua/jobs/7800543/  
Company: NIX  
Role: Middle C++ Developer  
Resume language: English  
Cover-letter language: Ukrainian

## Evidence mapping and keyword coverage

Weighted estimate: **89%**. This is a documented evidence-coverage estimate, not an ATS score or hiring probability. The same 89% appears in the second summary paragraph as a clickable link to the canonical [keyword-coverage calculation](https://github.com/Aeomanate/ChatGPT-Resume-Builder/blob/main/.ai/standards/resume-content.md#vacancy-keyword-coverage).

| Vacancy criterion | Type | Weight | Evidence | Score |
|---|---|---:|---|---:|
| 1+ year commercial experience | Must-have | 2 | 3 years 3 months of commercial C++ work across SoftServe and Gameloft | 1.0 |
| C/C++ | Must-have | 2 | Commercial C++ development at both employers | 1.0 |
| OOP and design patterns | Must-have | 2 | RAII, SOLID, dependency injection, event sinks, modular systems and interface design | 1.0 |
| STL | Must-have | 2 | Explicitly listed in established C++ skill evidence | 1.0 |
| English B1+ | Must-have | 2 | B2 | 1.0 |
| Development in video, embedded, 3D or related domains | Responsibility | 1.5 | Adjacent 3D model tooling and commercial game systems; no direct video-processing or embedded claim | 0.5 |
| Multithreaded applications | Preferred | 1 | Asynchronous event processing, concurrency investigation, race/deadlock verification | 1.0 |
| Linux programming | Preferred | 1 | Basic personal Linux and Bash use only; not commercial Linux development | 0.5 |
| Cross-platform applications | Preferred | 1 | Commercial Nintendo Switch development/porting; partial match, not a claim of broad cross-platform product ownership | 0.5 |
| CMake | Preferred | 1 | Used in the SoftServe C++ service environment | 1.0 |

Calculation: 13.75 / 15.5 = 88.7%, rounded to 89%.

## Resume content decisions

### Retained and emphasized
- SoftServe C++ Windows service and ETW library: RAII lifecycle, dependency-injected event sinks, IPC, asynchronous processing, session recovery, concurrency diagnostics.
- Gameloft C++ game development: five major features across three updates, Nintendo Switch, gameplay/UI integration and memory optimization.
- CMake, Conan, Protobuf, STL, OOP, design and concurrency skills.
- 3DHub only as adjacent 3D tooling evidence: PyVista/VTK, model-volume calculations and workflow automation.
- Master's degree in Applied Mathematics.

### Omitted
- Teaching roles: not relevant to this software-engineering vacancy.
- AI workflow/orchestration details: not central to the vacancy's C++ requirements.
- Unrelated Python automation detail and database stack.
- No claims of professional Linux, video-processing or embedded development.

## Factual limits preserved
- 4+ years overall commercial experience; 3 years 3 months commercial C++ experience.
- Linux remains basic personal experience.
- WinSock2 networking experience is not used as professional networking experience.
- No embedded or video-processing experience is claimed.


## QA

- Full target build run `51803505299` generated the DOCX and PDF and completed the Linux generator, full target repetition inventory, work-context build, isolated target checks and artifact preservation. Its commit-subject gate failed on `b4c4ed2cc1d40cebb45d92569fbc861ea0949f72`; a later PR run `51804476954` exposed `d05434b54a5847337f099607f3560738564ce5db`. Exact task mappings and checklist ownership now exist for both, but the latest branch head did not receive another full run because the pinned Harness checker still needs its follow-up mapping fix.
- The generated PDF content did not change after artifact generation; later commits only updated task evidence and synchronized the post-delivery correction workflow. The delivered PDF remains the verified artifact from run `51803505299`.
- Target artifact `target-build-6dc1245d76d6d382d44ab6129284d5630a445b73` contains the generated DOCX and PDF.
- PDF: 1 page, 10 × 14 inches; Nunito Sans and DejaVu Sans embedded. The natural 89% summary claim is present, with only the percentage linked to the canonical calculation. DOCX package integrity and hyperlink relationship passed; the rendered PDF was visually inspected with no clipping or overflow.
- The current `dev` workflow is Ubuntu/Linux-only and contains no Windows build job. `linux-only-ci.test.js` explicitly rejects `windows-latest`, `windows-build`, `build.bat` and `setup-python`; no Windows job was skipped.
- PDF SHA-256: `06f9df349b5923619b0020eb10e585959f1e4d84c3427d93ec41e908e7ad73bb`.
