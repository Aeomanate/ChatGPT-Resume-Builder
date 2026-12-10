# Project Instructions for AI Agents

## Purpose and priority

This repository builds and tailors Oleksiy Zyuz's resume while preserving its Word document design. For vacancy work, the deliverable is normally a concise, one-page DOCX resume; prepare a cover letter only when explicitly requested.

Follow these instructions before editing. Treat the current resume content and the user's supplied experience notes as the evidence base. Do not invent, silently infer, or embellish facts.

## Source of truth

- Finished implementation: `AeoCurResumeBuilder/`.
- Editable resume content: `AeoCurResumeBuilder/definitions/content.json`.
- Formatting and document structure: the remaining definitions and source modules under `AeoCurResumeBuilder/`.
- Public sample output: `MyCurrentResume.docx`.
- Historical first implementation: `UnifiedDocxReplicator/`; do not use it for routine tailoring.

Do not copy the original DOCX into the generator or embed it as Base64, a ZIP payload, or a hidden backup. The current root-level sample is an explicitly published example, not a runtime dependency.

## Resume tailoring rules

1. Read the vacancy fully and identify responsibilities, project targets, required technologies, and ATS keywords.
2. Match requirements only to evidence present in the current resume or explicitly supplied additional knowledge.
3. Never invent employers, dates, job titles, seniority, technologies, proficiency, project scope, metrics, shipped products, or outcomes.
4. Do not convert basic exposure into professional experience. Preserve qualifiers such as basic, introductory, or limited.
5. Prefer relevant evidence and precise keywords over generic claims. Do not stuff keywords or repeat the same achievement.
6. Keep the resume concise and recruiter-focused. Target one page; check the rendered PDF page count before delivery.
7. Preserve the user's established terminology unless a vacancy-aligned wording is clearer and remains factually equivalent.
8. A cover letter should be concise, specific to the vacancy's responsibilities/project goals, and written only when requested.

## DOCX layout invariants

- Preserve the original paragraph sequence and paragraph boundaries unless the user explicitly asks for a structural redesign.
- Preserve paragraph indentation and spacing before/after, page geometry, margins, colors, and Nunito Sans typography.
- Keep skills horizontally aligned using actual Word tab elements and tab stops; never align with runs of spaces.
- Keep lists as real Word numbering paragraphs with numbering definitions and indentation; never replace them with typed bullet characters.
- Preserve rich text fragments, hyperlinks, bookmarks, run styles, and paragraph styles. Edit individual fragments rather than flattening rich paragraphs.
- Do not produce awkward 1.2-line wraps. Rewrite or shorten text to fit cleanly; 1.7 lines or two full lines are acceptable where necessary.
- The final resume should render to one PDF page unless the user explicitly requests otherwise.

## Editing workflow

1. Read `AeoCurResumeBuilder/README.md` and inspect the relevant paragraph IDs in `definitions/content.json`.
2. Edit only the necessary text fragments in `definitions/content.json` for ordinary vacancy tailoring. Do not change formatting definitions to make content fit unless the user explicitly requests a design change.
3. Generate with `python3 AeoCurResumeBuilder/generate_resume.py` (or the platform build script). There is no `--allow-content-changes` flag; content changes are the normal workflow.
4. Check the generator's structural validation output.
5. Render the DOCX to PDF with LibreOffice when available; verify page count, wrapping, bullets, tabs, font rendering, and no clipping/overflow.
6. Re-read the final extracted text against the source evidence and vacancy. Check completeness and factual accuracy twice.
7. Update `MyCurrentResume.docx` only when the user explicitly wants the public sample/current version refreshed.

## Engineering constraints

- Keep the finished generator standard-library-only and compatible with Python 3.10+ unless the user approves a dependency.
- Preserve separation of concerns: content model, formatting model, OOXML serialization, package building, and verification remain separate.
- Keep content data separate from formatting data. Do not hardcode resume text into generator code.
- Preserve deterministic generation where possible; validation should verify actual output structure, not block legitimate content edits by comparing against the original hash.
- Exact-original byte comparison is an optional development test requiring an externally supplied canonical DOCX. It is never a prerequisite for normal generation.
- Add or update tests when changing serialization, package metadata, or formatting behavior.
- Do not add temporary build outputs, vacancy-specific documents, personal correspondence, or unrelated experiments to the repository.

## Repository organization

Keep the root limited to project-level documentation, the two named implementation folders, and the current example DOCX. Put developer-only inventories and test artifacts inside the relevant implementation folder. Update `PROJECT_MAP.md` when architecture or ownership changes.
