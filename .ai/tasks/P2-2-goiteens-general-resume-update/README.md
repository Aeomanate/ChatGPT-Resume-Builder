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

- [x] Capture task record and acceptance criteria | Record the request before implementation.
- [x] Add GoITeens facts to the existing general-resume role | Update the existing GoITeens entry without adding a separate section.
- [x] Preserve role bullet structure and page flow | Keep the existing three-bullet count and avoid splitting the GoITeens role across pages.
- [x] Record implementation progress | Maintain the task status and exact commit mappings.
- [x] Validate semantic content and generated resume artifacts | Semantic validation, 36 generator tests, DOCX build and two-page PDF QA passed.
- [x] Review exact-head CI, repetition and PR scope | Exact-head hosted CI passed; the 227-file work context verified and paired preflight completed.
- [ ] Merge focused PR | Merge after all required checks pass.

## Historical commit mappings

| Commit SHA | Original task | Subtask label | Reason |
|---|---|---|---|
| 3685753001a7e2abc034885e0c9d4043e261dc05 | GoITeens Roblox/Luau experience in the general resume | Capture task record and acceptance criteria | This is the required first commit capturing the user's request and acceptance criteria before implementation. |
| 425cd2db074c19f2f3bef9c299b1c8c17d702076 | GoITeens Roblox/Luau experience in the general resume | Add GoITeens facts to the existing general-resume role | This commit introduced the requested GoITeens map and Luau details in the existing general-resume entry. |
| 66564aa1362c743b46824538d3ecd4569ece9e8d | GoITeens Roblox/Luau experience in the general resume | Record implementation progress | This commit recorded implementation progress in the task checklist. |
| 3688b49d8a479b5a6631757e590c376cc24a3267 | GoITeens Roblox/Luau experience in the general resume | Preserve role bullet structure and page flow | This commit adjusted the new content to preserve the generator's existing role-bullet-count contract. |
| 40536d898505fc7f4314ac74ecc5774b798d06ca | GoITeens Roblox/Luau experience in the general resume | Preserve role bullet structure and page flow | This commit condensed the content to prevent the GoITeens role from splitting across pages. |
| ec27bc44a7262601353ba9d72ef1f8be88f7a17a | GoITeens Roblox/Luau experience in the general resume | Preserve role bullet structure and page flow | This commit clarifies that the 18 maps were created in Roblox Studio. |
| 092c9280a946dd9f0735ffc0486dfbc46d81b061 | GoITeens Roblox/Luau experience in the general resume | Record implementation progress | This commit added the exact SHA mappings for the preceding task and content commits and recorded the layout review. |
| ec1f807ca751d848f1658f5f17315847abefbca6 | GoITeens Roblox/Luau experience in the general resume | Record implementation progress | This commit repairs the exact-SHA mapping for the preceding task-record update. |
