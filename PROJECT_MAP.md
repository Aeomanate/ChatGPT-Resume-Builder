# Project Mind Map

```mermaid
mindmap
  root((ChatGPT Resume Builder))
    User workflow
      Vacancy text
      Evidence-based tailoring
      ATS keyword alignment
      Optional cover letter
      DOCX review and delivery
    AeoCurResumeBuilder
      Editable content
        definitions/content.json
        Paragraph IDs and text fragments
        Skill label/value references
      Formatting model
        Fonts and Nunito Sans assets
        Colors and theme
        Paragraph and run styles
        Page layout
        Numbering definitions
      Document structure
        OOXML hierarchy
        Relationships
        Hyperlinks and bookmarks
        Tabs and line breaks
      Generator pipeline
        ResumeContent loader
        FormattingSet loader
        OOXML part serializer
        DOCX ZIP package builder
        Structural validation
      User entry points
        build.sh
        build.bat
        generate_resume.py
        inspect_formatting.py
      Optional checks
        verify.py with external original
        LibreOffice PDF rendering
    UnifiedDocxReplicator
      First reconstruction implementation
      Extraction inventories
      Original identity verification
      Historical reference only
    Root artifacts
      AGENTS.md
      README.md
      PROJECT_MAP.md
      MyCurrentResume.docx
```

## Data flow

```mermaid
flowchart TD
    A[Vacancy + user instructions] --> B[AGENTS.md evidence rules]
    B --> C[Edit definitions/content.json]
    C --> D[ResumeContent]
    E[Formatting definitions] --> F[FormattingSet]
    G[Document structure + package manifest] --> H[OOXML serialization]
    D --> H
    F --> H
    H --> I[DOCX package builder]
    I --> J[Structural validation]
    J --> K[output/resume.docx]
    K --> L[Render to PDF and inspect]
    L --> M[Deliver tailored resume]
```

## Change ownership

| Concern | Primary location |
|---|---|
| Resume wording and facts | `AeoCurResumeBuilder/definitions/content.json` |
| Fonts, colors, styles, layout, numbering | `AeoCurResumeBuilder/definitions/formatting/` and `formatting.py` |
| Paragraph/run structure and relationships | `AeoCurResumeBuilder/definitions/document_structure.json` and `definitions/package/` |
| DOCX generation | `generate_resume.py`, `ooxml.py`, `xml_parts.py`, `package_builder.py` |
| Content API | `resume_content.py` |
| Structural validation | `generate_resume.py` and `verify.py` |
| User-facing workflow | root `README.md` and builder `README.md` |
| Agent rules | `AGENTS.md` |
