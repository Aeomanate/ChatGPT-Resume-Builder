# Project Map

```mermaid
flowchart TD
    A[Vacancy + user instructions] --> B[AGENTS.md evidence rules]
    B --> C[Edit definitions/content.json]
    C --> D[ResumeContent]
    E[Formatting definitions] --> F[FormattingSet]
    G[OOXML structure + package definitions] --> H[OOXML serialization]
    D --> H
    F --> H
    H --> I[DOCX ZIP builder]
    I --> J[Structural validation]
    J --> K[output/resume.docx]
    K --> L[Render and inspect]
    L --> M[Deliver tailored resume]
```

## Maintained components

| Concern | Location |
|---|---|
| Resume facts and wording | `AeoCurResumeBuilder/definitions/content.json` |
| Fonts, colors, styles, layout, numbering | `AeoCurResumeBuilder/definitions/formatting/` |
| Document structure and package relationships | `AeoCurResumeBuilder/definitions/document_structure.json`, `definitions/package/` |
| Content API | `resume_content.py` |
| Formatting models | `formatting.py` |
| OOXML serialization | `ooxml.py`, `xml_parts.py` |
| DOCX package creation | `package_builder.py` |
| Build and validation | `generate_resume.py`, `verify.py` |

Only `AeoCurResumeBuilder/` is maintained. Build products, verification reports, caches, and temporary renderings are excluded from version control.
