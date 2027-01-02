# GoITeens Roblox/Luau experience in the general resume

## Original request

Add the user's GoITeens game-development teaching details to the existing GoITeens role in the authoritative general resume. Keep this change in a separate task PR targeting `dev`; do not add shared/general content to a vacancy-tailoring branch.

User-provided facts:
- The work was game development education using Roblox Studio and Luau.
- The user has created 18 teaching maps and revised every provided map before using it in lessons.
- Some maps were designed to support multiple lessons with progressively increasing difficulty.
- Lesson examples used practical Luau patterns and language features, including OOP-style emulation, first-class functions passed as arguments, and static typing/type annotations.
- The user does not claim complete mastery of Lua/Luau.

## Severity

Additive

## Priority

P2 — Improves the accuracy and specificity of the existing GoITeens experience in the general resume.

## Context and constraints

- Update the existing “Roblox Teacher — GoITeens” experience entry; do not create a separate role or section.
- Preserve the existing 52 rebuilt lessons, programme/age-group context, and student/parent feedback.
- Describe the work as Roblox game-development education, not generic classroom teaching.
- Describe Luau knowledge through the concrete practices supplied by the user. Do not call the user a Lua/Luau expert or imply complete language mastery.
- Distinguish OOP-style emulation from native language OOP, and static type annotations from a claim of comprehensive type-system mastery.
- Keep this general-resume update isolated from all vacancy-specific branches and outputs.
- Use the resume generator's semantic content source; do not hand-edit generated DOCX/PDF/OOXML.

## Acceptance criteria

- The existing GoITeens role contains the 18-map count and explains that the user revised every provided map before teaching.
- Progressive multi-lesson map sequences with increasing difficulty are represented.
- Practical Luau examples mention OOP-style emulation, first-class functions passed as arguments, and static type annotations/type hints without overstating proficiency.
- Existing 52-lesson and feedback facts remain intact.
- The generated resume passes the repository's semantic, structural, layout and PDF QA checks.
- The PR targets `dev` and changes only this task record and the general resume semantic content.

## Subtasks

- [ ] Add GoITeens facts to the existing general-resume role.
- [ ] Validate semantic content and generated resume artifacts.
- [ ] Review exact-head CI, repetition and PR scope; merge the focused PR.
