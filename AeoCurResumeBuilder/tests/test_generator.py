from pathlib import Path
import tempfile
import unittest
import zipfile
import xml.etree.ElementTree as ET

from generate_resume import build, DEFINITIONS
from resume_content import ResumeDocument
from formatting import FormattingSet
from ooxml import W


class ResumeGeneratorTests(unittest.TestCase):
    def test_semantic_document_has_unique_paragraph_ids(self):
        fmt = FormattingSet.load(DEFINITIONS / "formatting.json")
        doc = ResumeDocument.load(DEFINITIONS / "content.json", fmt.data)
        ids = [paragraph.id for paragraph in doc.paragraphs]

        self.assertTrue(ids)
        self.assertEqual(len(ids), len(set(ids)))

    def test_skill_values_share_an_explicit_tab_column(self):
        fmt = FormattingSet.load(DEFINITIONS / "formatting.json")
        doc = ResumeDocument.load(DEFINITIONS / "content.json", fmt.data)
        skill_tabs = [sum(item.get("type") == "tab" for item in p.data["runs"])
                      for p in doc.paragraphs if p.data["style"] == "skill"]

        self.assertTrue(skill_tabs)
        self.assertTrue(all(count == 1 for count in skill_tabs))
        expected = fmt.data["paragraph_styles"]["skill"]["tabs"][0]["position"]
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "resume.docx"
            build(output)
            with zipfile.ZipFile(output) as archive:
                styles = ET.fromstring(archive.read("word/styles.xml"))
            ns = {"w": W}
            skill_style = styles.find(".//w:style[@w:styleId='PSkill']/w:pPr/w:tabs/w:tab", ns)
            self.assertIsNotNone(skill_style)
            self.assertEqual(skill_style.get(f"{{{W}}}pos"), str(expected))
            self.assertEqual(skill_style.get(f"{{{W}}}val"), "left")

    def test_generated_docx_satisfies_structural_invariants(self):
        with tempfile.TemporaryDirectory() as directory:
            result = build(Path(directory) / "resume.docx")
            checks = result["validation"]

            self.assertTrue(checks["valid_zip"])
            self.assertTrue(checks["content_matches"])
            self.assertTrue(checks["page_geometry"])
            self.assertGreater(checks["package_parts"], 0)
            self.assertGreater(checks["paragraphs"], 0)
            self.assertGreaterEqual(checks["word_list_paragraphs"], 0)
            self.assertGreaterEqual(checks["tab_elements"], 0)
            self.assertGreaterEqual(checks["line_breaks"], 0)
            self.assertGreaterEqual(checks["bookmarks"], 0)
            self.assertGreaterEqual(checks["hyperlinks"], 0)
            self.assertGreater(checks["embedded_font_files"], 0)


if __name__ == "__main__":
    unittest.main()
