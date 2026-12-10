from pathlib import Path
import tempfile
import unittest
from generate_resume import build, DEFINITIONS
from resume_content import ResumeDocument
from formatting import FormattingSet
class ResumeGeneratorTests(unittest.TestCase):
    def test_semantic_content_is_valid(self):
        fmt=FormattingSet.load(DEFINITIONS/"formatting.json")
        doc=ResumeDocument.load(DEFINITIONS/"content.json",fmt.data)
        self.assertEqual(len(doc.paragraphs),52)
        self.assertEqual(len({p.id for p in doc.paragraphs}),52)
    def test_generates_editable_docx(self):
        with tempfile.TemporaryDirectory() as directory:
            checks=build(Path(directory)/"resume.docx")["validation"]
            self.assertTrue(checks["valid_zip"])
            self.assertEqual(checks["paragraphs"],52)
            self.assertEqual(checks["word_list_paragraphs"],30)
            self.assertEqual(checks["tab_elements"],9)
            self.assertEqual(checks["line_breaks"],5)
            self.assertEqual(checks["bookmarks"],5)
            self.assertEqual(checks["hyperlinks"],6)
            self.assertEqual(checks["embedded_font_files"],4)
if __name__=="__main__": unittest.main()
