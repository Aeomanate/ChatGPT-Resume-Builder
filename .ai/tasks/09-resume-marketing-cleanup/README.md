# Resume marketing cleanup

## Original task

“Remove the vacancy-gap sentence, make the security skill concrete, and check for weak or awkward resume content before delivery.”

## Severity

Substantial

## Context and constraints

- Keep the general resume broadly positioned for software engineering; keep vacancy-specific wording on the persistent `resume-fit` branch.
- Preserve factual accuracy and all proficiency qualifiers. Do not claim medical-device, clinical, regulatory or quality-system experience.
- Keep gap analysis in the tailoring report, never in candidate-facing resume copy.
- Security wording must name evidenced Windows service controls and access-management capabilities rather than broad unsupported claims.
- Remove low-value details without deleting relevant technical evidence.

## Acceptance criteria

- General headline presents one coherent software-engineering identity.
- General summary uses evidence-led wording rather than generic self-praise.
- Security skills describe least-privilege service design, restricted virtual accounts, Session 0 isolation and DACL/ACE permissions.
- Omit the standalone Linux (basic) row from the general resume; Bash remains in Languages, and the Kindle anecdote is excluded.
- Remove weak claims such as ongoing design-pattern study and mere familiarity with profiling tools.
- MedTech summary contains no self-disqualifying gap language and retains the accurately calculated 79% vacancy keyword-coverage link.
- MedTech C++ skill wording does not imply an unverified range of C++ standards.
- Both outputs pass the mandatory final DOCX/PDF artifact QA before delivery.

## Subtasks

- [x] Add a continuation cue for the split Gameloft entry | Trialed a separate cue; replaced it with a page reflow that keeps the role together.
- [x] Remove duplicated game and AI skill detail | Removed redundant AI detail, then restored a concise game row to retain relevant evidence.
- [x] Preserve commit audit trail | Keep completed intermediate checklist labels discoverable for history validation.
- [x] Keep concise game and AI skills | Retain relevant technology keywords without duplicating experience bullets.
- [x] Keep education with the main resume body | Tighten the career-direction paragraph to avoid a sparse second page.
- [x] Rebalance page flow before the Gameloft role | Keep the role heading with its bullets on the same page.
- [x] Improve general resume page flow | Remove low-value rows and duplicate bullets so the final role heading stays with its content.
- [x] Polish general resume positioning, skills and experience | Remove negative or weak copy, clarify evidence and improve page flow.
- [x] Remove vacancy-gap language and strengthen evidenced security/C++ skills in `resume-fit` | Keep all gaps in the tailoring report and preserve evidence limits.
- [x] Build both resumes and inspect DOCX/PDF content and layout | Confirm DOCX/PDF text parity, rendered pages, links, page count and page flow.
- [x] Review final output against the marketing-quality gate and deliver both formats | Reject weak wording, placeholders and self-disqualifying claims.

## Pull-request allocation

- This task: general resume cleanup and shared task record, targeting `dev`.
- PR #5: vacancy-specific MedTech resume content on the persistent `resume-fit` branch.
