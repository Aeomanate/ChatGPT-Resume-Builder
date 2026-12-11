# Project Map

flowchart TD
    A[Resume facts and paragraph content] --> B[definitions/content.json]
    C[Named paragraph and run styles] --> D[definitions/formatting.json]
    B --> E[Semantic content model]
    D --> F[Formatting model]
    E --> G[OOXML generation]
    F --> G
    G --> H[DOCX package builder]
    H --> I[Requirement-focused validation]
    I --> J[output/resume.docx]
    J --> K[Render and inspect]

## Maintained components

| Concern | Location |
|---|---|
| Resume text, semantic paragraphs, links, bookmarks, tabs, lists | AeoCurResumeBuilder/definitions/content.json |
| Page geometry, paragraph styles, run styles, numbering, fonts | AeoCurResumeBuilder/definitions/formatting.json |
| Content validation and editing model | AeoCurResumeBuilder/resume_content.py |
| Named formatting model | AeoCurResumeBuilder/formatting.py |
| OOXML generation | AeoCurResumeBuilder/ooxml.py |
| DOCX ZIP package | AeoCurResumeBuilder/package_builder.py |
| Build and validation | AeoCurResumeBuilder/generate_resume.py, verify.py |
| Tests | AeoCurResumeBuilder/tests/ |
| Embedded fonts | AeoCurResumeBuilder/definitions/assets/fonts/ |

The generator creates the Word document from semantic content and named styles. No full-document XML snapshot, extracted package manifest, or source DOCX is read at runtime.
