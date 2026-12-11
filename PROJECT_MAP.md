# Project Map

```mermaid
flowchart TD
    A[Complete professional-experience baseline] --> B[definitions/content.json]
    C[Named paragraph and run styles] --> D[definitions/formatting.json]
    B --> E[Validated semantic content]
    D --> F[Validated formatting]
    E --> G[OOXML generation]
    F --> G
    G --> H[DOCX package builder]
    H --> I[output/resume.docx]
    I --> J[User review and vacancy-specific delivery]
```

## Maintained components

| Concern | Location |
|---|---|
| Complete resume content, semantic paragraphs, links, bookmarks, tabs, lists | AeoCurResumeBuilder/definitions/content.json |
| Page geometry, paragraph styles, run styles, numbering, tables, fonts | AeoCurResumeBuilder/definitions/formatting.json |
| Content schema and semantic validation | AeoCurResumeBuilder/resume_content.py |
| Named formatting schema and validation | AeoCurResumeBuilder/formatting.py |
| Embedded font GUIDs and obfuscation | AeoCurResumeBuilder/font_embedding.py |
| OOXML generation | AeoCurResumeBuilder/ooxml.py |
| DOCX ZIP package and embedded fonts | AeoCurResumeBuilder/package_builder.py |
| Input validation command | AeoCurResumeBuilder/verify.py |
| Build and tests | AeoCurResumeBuilder/generate_resume.py, tests/ |
| Embedded font files | AeoCurResumeBuilder/definitions/assets/fonts/ |

The repository stores a complete professional-experience baseline. Vacancy-specific positioning and emphasis are applied to generated resume content, not enforced as a permanent repository identity.

Generated DOCX/PDF files are reviewed by the user. The generator does not render or inspect them automatically.
