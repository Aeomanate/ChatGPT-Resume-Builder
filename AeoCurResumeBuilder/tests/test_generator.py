from pathlib import Path
import tempfile
import unittest
import zipfile
import xml.etree.ElementTree as ET

from generate_resume import build, DEFINITIONS
from resume_content import ResumeDocument
from formatting import FormattingSet
from ooxml import W, skill_column_widths


class ResumeGeneratorTests(unittest.TestCase):
    def test_semantic_document_has_unique_paragraph_ids(self):
        fmt = FormattingSet.load(DEFINITIONS / "formatting.json")
        doc = ResumeDocument.load(DEFINITIONS / "content.json", fmt.data)
        ids = [paragraph.id for paragraph in doc.paragraphs]

        self.assertTrue(ids)
        self.assertEqual(len(ids), len(set(ids)))

    def test_skills_use_semantic_fields_and_measured_table_columns(self):
        fmt = FormattingSet.load(DEFINITIONS / "formatting.json")
        doc = ResumeDocument.load(DEFINITIONS / "content.json", fmt.data)
        skills = [p for p in doc.paragraphs if p.data.get("kind") == "skill"]

        self.assertTrue(skills)
        self.assertTrue(all(p.data.get("label") and p.data.get("value") for p in skills))
        self.assertTrue(all("runs" not in p.data for p in skills))
        self.assertNotIn("tabs", fmt.data["paragraph_styles"]["skill"])

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "resume.docx"
            build(output)
            with zipfile.ZipFile(output) as archive:
                document = ET.fromstring(archive.read("word/document.xml"))
            ns = {"w": W}
            tables = document.findall(".//w:tbl", ns)
            self.assertEqual(len(tables), 1)
            table = tables[0]
            layout = table.find("./w:tblPr/w:tblLayout", ns)
            width = table.find("./w:tblPr/w:tblW", ns)
            self.assertIsNotNone(layout)
            self.assertEqual(layout.get(f"{{{W}}}type"), "fixed")
            self.assertEqual(width.get(f"{{{W}}}type"), "dxa")
            grid = table.find("./w:tblGrid", ns)
            columns = [int(node.get(f"{{{W}}}w")) for node in grid.findall("./w:gridCol", ns)]
            expected_widths = skill_column_widths(skills, fmt.data,
                {face: DEFINITIONS / "assets" / "fonts" / filename for face, filename in fmt.data["fonts"].items()})
            self.assertEqual(columns, list(expected_widths))
            self.assertLess(columns[0], columns[1])
            rows = table.findall("./w:tr", ns)
            self.assertEqual(len(rows), len(skills))
            self.assertTrue(all(len(row.findall("./w:tc", ns)) == 2 for row in rows))
            self.assertFalse(any(table.iter(W + "tab")))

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
