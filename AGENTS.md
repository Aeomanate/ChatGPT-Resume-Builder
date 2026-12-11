# Project Instructions for AI Agents

## Purpose and evidence

This repository builds and tailors Oleksiy Zyuz's resume. The normal deliverable is a concise, one-page editable DOCX. Prepare a cover letter only when explicitly requested.

Use the current resume content and explicitly supplied experience notes as the evidence base. Do not invent employers, dates, job titles, seniority, technologies, proficiency, project scope, metrics, shipped products, or outcomes. Preserve qualifiers such as basic, introductory, and limited.

Client identity, client product names, internal project names, and client-specific identifiers are confidential. Never include them in resume content, generated documents, examples, documentation, rules, commit messages, branch names, PR metadata, logs, or test fixtures. Describe the engagement generically.

## Source of truth

- Editable content: AeoCurResumeBuilder/definitions/content.json.
- Named styles and page layout: AeoCurResumeBuilder/definitions/formatting.json.
- Generator: AeoCurResumeBuilder/.
- Experience notes and vacancy evidence supplied in a task.

The generator creates a DOCX from semantic content and named formatting definitions. Never embed, copy, patch, or require a source DOCX at build time. Never introduce a serialized full-document OOXML tree or package snapshot as runtime input.

## Resume tailoring

1. Read the vacancy fully; identify responsibilities, project targets, required technologies, and ATS keywords.
2. Match requirements only to evidence in the resume or explicitly supplied additional knowledge.
3. Prefer precise relevant evidence over generic claims. Do not stuff keywords or repeat achievements.
4. Preserve established terminology unless vacancy-aligned wording is clearer and factually equivalent.
5. Preserve the supplied resume's current two-page LibreOffice baseline during generator migration; verify wrapping, bullets, tabs, font rendering, and clipping. A one-page redesign is a separate task and must not silently remove content or shrink typography.
6. Prepare a concise, vacancy-specific cover letter only when requested.

## DOCX requirements

- Preserve paragraph order and boundaries unless a structural redesign is requested.
- Preserve paragraph spacing, indentation, page geometry, margins, colors, and Nunito Sans typography.
- Represent skill categories and values as separate semantic fields, then render consecutive skill rows in a borderless two-column Word table. Measure the label column from the embedded font glyph metrics and give the value column the remaining page content width. Do not use tab characters or fixed tab stops for the skills section.
- Use real Word numbering for lists.
- Preserve meaningful bold/italic fragments, hyperlinks, bookmarks, and line breaks.
- Avoid awkward 1.2-line wraps. Prefer one line, about 1.7 lines, or two full lines.
- The supplied source resume currently renders to two A4 pages in LibreOffice. Do not force it onto one page during generator migration; ask before making a content/layout redesign.

## Engineering

- Python 3.10+, standard library only unless a dependency is approved.
- Separate semantic content, formatting definitions, OOXML serialization, package creation, and verification.
- Content changes must not require formatting edits; formatting changes must not require content edits.
- Verify generated requirements, not binary identity with an original file.
- Add/update tests for serializer, package, and formatting changes.
- Keep generated outputs, temporary renderings, vacancy-specific files, and personal correspondence out of version control.
