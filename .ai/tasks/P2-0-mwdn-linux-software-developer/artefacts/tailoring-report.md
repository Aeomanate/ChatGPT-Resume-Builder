# MWDN Linux Software Developer — tailoring report

## Source and role

- Vacancy: [MWDN — Linux Software Developer](https://jobs.mwdn.com/careers/co/engineering/7A.579-1C.60A/linux-software-developer/)
- Candidate source: complete general resume on `dev`, plus the supplied additional-knowledge and cover-letter notes.
- Role: Senior, full-time; Linux endpoint-security development using C++ and Python.
- Source discrepancy: the user-supplied legacy URL was not directly accessible. The current MWDN indexed vacancy page describes the same role and criteria; this report uses that current first-party listing.

## Evidence scale and result

Direct = 1.0; partial/adjacent = 0.5; unsupported or unknown = 0.0. Weights: must-have 2.0, core responsibility 1.5, preferred 1.0.

| Category | Earned | Possible | Coverage |
|---|---:|---:|---:|
| Must-have qualifications | 9.00 | 14.00 | 64% |
| Core responsibilities | 5.25 | 9.00 | 58% |
| Preferred qualifications | 1.50 | 5.00 | 30% |
| **Total** | **15.75** | **28.00** | **56%** |

The percentage is weighted vacancy-keyword coverage, not an ATS score, suitability rating or hiring probability. Duplicate criteria are grouped: security-product experience with endpoint-security feature development; multi-distribution development/support in one criterion; AI-assisted tools in one criterion. Security protocols and cryptography are scored as a separate must-have: SSH is limited to personal use, with no established TLS/mTLS implementation, authentication engineering, PKI, certificate management or cryptography work.

## Criterion-to-evidence mapping

| Criterion | Type | Weight | Evidence score | Candidate evidence |
|---|---|---:|---:|---|
| 5+ years of software development on Linux | Must-have | 2.0 | 0.0 | No professional Linux development is established; commercial experience is 4+ years overall. |
| Strong Linux user-space knowledge | Must-have | 2.0 | 0.5 | Basic personal use of Ubuntu, Mint and Debian; Bash, terminal/Vim, system-parameter tuning and SSH. |
| Strong C++ development | Must-have | 2.0 | 1.0 | Commercial C++ development at Gameloft and SoftServe; systems architecture, services and product features. |
| Python experience | Must-have | 2.0 | 1.0 | Commercial Python automation and bot development, plus Python engineering work. |
| Networking fundamentals and TCP/IP | Must-have | 2.0 | 0.5 | Basic WinSock2 TCP/UDP connections, RAII wrappers, custom binary message format, NAT/port-forwarding/firewall troubleshooting. |
| Security protocols and cryptography (TLS/mTLS, SSH, authentication, certificate management/PKI) | Must-have | 2.0 | 0.5 | Personal SSH use only; no TLS/mTLS implementation, authentication engineering, PKI/certificate management or cryptography work. |
| Troubleshooting and problem solving | Must-have | 2.0 | 1.0 | Diagnosed race conditions, deadlocks, concurrency defects and event-delivery failures; built automated CLI verification. |
| Linux endpoint-security feature / security-product development | Core | 1.5 | 0.5 | Adjacent evidence: Windows service access control (restricted virtual account, DACL/ACE) and memory-level anti-cheat in a commercial game. No Linux endpoint-security product development. |
| Design, test and maintain software across multiple Linux distributions | Core | 1.5 | 0.0 | Personal use of three distributions does not establish software development or product support across them. |
| Linux system programming, networking, security technologies and containerized environments | Core | 1.5 | 0.5 | Basic Linux use, TCP/UDP networking and Windows security mechanisms provide adjacent evidence; no Linux system-programming or container-development experience. |
| Customer issue investigation, log analysis, reproduction and remote troubleshooting | Core | 1.5 | 0.5 | Strong internal debugging and failure investigation; customer-facing remote troubleshooting is not established. |
| Development, debugging, automation and release processes | Core | 1.5 | 1.0 | Commercial development, automated verification, GitLab CI/CD, GitHub Actions and release/deployment automation. |
| AI-assisted software development | Core | 1.5 | 1.0 | Designed and used agentic AI workflows and engineering automation; used Claude Code, Codex and local models. |
| Linux kernel development | Preferred | 1.0 | 0.0 | No evidence. |
| Docker or other container technologies | Preferred | 1.0 | 0.0 | User explicitly confirmed no Docker or Podman experience. |
| GitLab CI/CD, Jenkins or similar automation | Preferred | 1.0 | 1.0 | GitLab CI/CD and GitHub Actions in commercial engineering work. |
| AWS, Azure, GCP or cloud-native environments | Preferred | 1.0 | 0.0 | No evidence. |
| Performance analysis and optimization | Preferred | 1.0 | 0.5 | Commercial Nintendo Switch memory optimization; dedicated performance-analysis depth is not established. |

## Resume content decisions

| Source area | Decision | Reason |
|---|---|---|
| General headline | Retained and targeted as C++ Systems Software Engineer | Signals C++ systems focus without implying professional Linux specialization. |
| Three-paragraph summary | Retained and rewritten | Connects career path, concrete systems contributions and long-term Tech Lead/Architect direction. |
| SoftServe experience | Expanded emphasis | Most relevant evidence: Windows services, ETW, IPC, concurrency, security configuration, automated verification, GitLab CI/CD and AI-assisted workflows. Client-specific identifiers removed. |
| Python automation role | Retained all seven baseline bullets | Preserves model calculations, bot previews, client throughput, file search, automation, deployment and measurable process improvement. |
| Gameloft role | Retained all eight baseline bullets | Preserves C++ feature ownership, customization, weather, metagame, telemetry, inventory, anti-cheat and memory optimization. |
| Beetroot Academy and GoITeens teaching roles | Omitted | The vacancy has no teaching, mentoring, coaching or directly relevant people-development responsibilities, as required by the canonical relevance policy. |
| Game-development skills and unrelated tools | Omitted | Low relevance to Linux endpoint-security development. |
| Linux and networking skills | Included with explicit basic qualifier | Preserves personal experience without implying professional Linux development or advanced network engineering. |
| Security skills | Included as adjacent Windows/game evidence | Shows relevant exposure while preserving the platform and scope boundaries. |
| Docker, kernel and cloud skills | Omitted | Unsupported or explicitly absent. |

The tailored work history retains SoftServe, Python Bot and Gameloft evidence relevant to this systems vacancy. Beetroot Academy and GoITeens are omitted under the canonical vacancy-relevance policy. The complete general baseline remains unchanged.\n\n## Cover-letter positioning

The letter focuses on commercial C++/Python systems work, event-driven architecture, concurrency debugging, CI/CD, networking fundamentals and security-adjacent work. It describes Linux as basic personal experience and does not imply five years of Linux development, endpoint-security product ownership, Docker, kernel or cloud experience.

## Employment-context question

The candidate requires remote-only work. The vacancy identifies Ukraine/Lviv and an Israel-based project; the employer must confirm whether the role supports a fully remote arrangement.

## Final build and artifact QA

- Resume semantic content was compressed while preserving all three selected roles and their original bullet counts: SoftServe 9, Python automation 7, Gameloft 8. The redundant AI Workflows skill row was consolidated into AI-assisted Development. No formatting definitions or page geometry were changed.
- `AeoCurResumeBuilder/build.sh` passed all 36 generator tests and produced a valid DOCX. LibreOffice 24.2 converted it to a one-page PDF using the established 10 × 14-inch page geometry. The rendered page was inspected at normal reading size; all sections, role headings, bullets and education fit without clipping or split role content.
- The cover letter was generated from the canonical Markdown draft using the default Pandoc Word template and LibreOffice 24.2. The resulting PDF is one page, US Letter, with ordinary body paragraphs only; no title, contact block, date, subject, header, footer, table or decorative elements were added. Its rendered page and extracted text were inspected.
- Cover-letter voice references consulted: **Low-level C++ and Windows service role** and **Mobilunity**. The draft uses those examples for voice and technical positioning; all factual claims were checked against the resume baseline and supplementary notes.
- Confidentiality review of the sanitized reference examples and MWDN cover letter found no prohibited client/platform identifiers, associated tags or client-specific links.
- The top 30 full-repository repetition clusters were reviewed. The actionable in-scope cluster was repeated legacy task-mapping boilerplate; each mapping now has a concise commit-specific reason. Remaining clusters belong to unrelated historical task records and are retained as provenance.
- Local generator, DOCX package and rendered-PDF checks passed. Exact-head hosted CI is the final automated validation gate.
