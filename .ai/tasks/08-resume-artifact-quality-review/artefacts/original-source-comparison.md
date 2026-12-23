# Original resume source-fidelity review

## Source inspected

- User-provided two-page DOCX attachment, uploaded 2026-12-22.
- Supporting cover letters and additional-knowledge note were read separately.
- The DOCX page size is A4 (11906 × 16838 twips). Its margins are approximately 0.39 in top/left, 0.375 in right and 0.677 in bottom.

## Restored baseline

- Identity and headline: the source's “Senior AI-Native Engineer” headline and remote-only identity.
- Summary: the user clarified that the general resume must contain three paragraphs: professional identity and career path; an evidence-based employer hiring case; and long-term ambition toward Team Lead/Tech Lead or Software Architect. This explicit clarification supersedes the two-paragraph source structure.
- Skills: all original groups and terms, including GTest, Boost, Protobuf, Qt, CMake, Conan, rapidjson, reflect-cpp, Telethon, PyVista, Django, SQLAlchemy, unittest, databases and AI tools. The AI group is split into tools/workflows rows for readability.
- SoftServe: all nine original bullets, including six PoC implementations, eight suggested/implemented architectures, 15 DRDs, four EVT articles, eight repositories, ETW migration, process-state cache, ETW library, Windows service security/permissions, AI orchestration and CLI verification.
- Beetroot Academy: all three original bullets and the 52-presentation/52-lesson evidence.
- GoITeens: all three original bullets and the 52-lesson overhaul.
- 3DHub: all seven original bullets, including 90% processing-time reduction, up to 60 clients/day, up to four hours saved, 3–5 minutes to about 10 seconds per client, 40% disk reduction, PostgreSQL search, multiprocessing and asynchronous processing.
- Gameloft: all eight original bullets, including feature ownership, character customization, dynamic weather, contracts meta-game, telemetry, inventory, anti-cheat and Nintendo Switch memory optimization.
- Education: the original Applied Mathematics Master's degree entry.

## Excluded or generalized content

- Removed the added 16k code-row and 44k LOC claims; neither appears in the supplied original resume.
- Removed Visual Studio Profiler from the general skills/experience baseline; it does not appear in the supplied original resume.
- Removed the standalone networking row from the general baseline; it appears in supplementary knowledge, not in the supplied resume's skills section.
- Did not add a Linux skills row; Linux is described only as basic personal use in the supplementary note.
- Replaced the client product name with “a commercial Nintendo Switch game” to preserve the repository's confidentiality rule.
- Retained the original resume's claims as user-provided source claims; this review does not assert independent external verification.

## Policy corrections

- The supplied DOCX attachment is A4, but the user confirmed that the established generated-resume format is 10 × 14 inches (14400 × 20160 twips). The baseline uses those confirmed output dimensions; it has no one-page target.
- The summary has three required paragraphs. The employer-facing paragraph must interpret documented evidence rather than use generic self-praise; the third paragraph preserves the user's long-term leadership/architecture direction.
- Paragraph and skill-row fill thresholds no longer apply. Skill cells remain limited to two visual lines.
- Automated CI uses Ubuntu 24.04 only; the duplicate Windows build job is removed.
