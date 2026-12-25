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

- Exact PR-head push CI run `51795379375` passed after adding the summary coverage link.
- Semantic verification passed; full generator suite: 35/35 passed. DOCX package integrity and hyperlink relationship checks passed.
- Final PDF: one page, 10 × 14 inches, embedded Nunito Sans; the 89% coverage text links to the canonical calculation section. Rendered page inspected with no clipping or overflow.
- Full target repetition inventory was skipped while the PR remains draft.
- PDF SHA-256: `a340a33c013a09a69fd4688d82a7d041f5cffa2672df3787f2d1a8c9f8a50139`.
