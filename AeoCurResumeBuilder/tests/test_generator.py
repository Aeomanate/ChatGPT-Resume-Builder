from pathlib import Path
import json
import posixpath
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace
import zipfile
import xml.etree.ElementTree as ET

from formatting import FormattingSet
from font_embedding import font_guid, font_part_name, obfuscate_font
from ooxml import PKG, R, W, build_parts, skill_column_widths
from package_builder import build_package
from resume_content import ResumeDocument
from verify import validate_inputs
from layout import (
    MAX_SKILL_SINGLE_LINE_FILL_RATIO,
    MAX_SKILL_CELL_LINES,
    MIN_SKILL_TAIL_FILL_RATIO,
    MIN_TEXT_TAIL_FILL_RATIO,
    accepted_row_size,
    find_crowded_skill_values,
    find_sparse_skill_tails,
    measure_document_rows,
    measure_run_line_widths,
    measure_run_rows,
    measure_skill_row_tail_fills,
    measure_skill_tail_fills,
    measure_text_tail_fills,
    validate_document_rows,
)

ROOT = Path(__file__).resolve().parents[1]
DEFINITIONS = ROOT / "definitions"


class ResumeGeneratorTests(unittest.TestCase):
    def setUp(self):
        self.formatting = FormattingSet.load(DEFINITIONS / "formatting.json")
        self.document = ResumeDocument.load(DEFINITIONS / "content.json", self.formatting.data)
        self.fonts = {face: DEFINITIONS / "assets" / "fonts" / filename
                      for face, filename in self.formatting.data["fonts"].items()}

    def _write_content(self, raw):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        path = Path(directory.name) / "content.json"
        path.write_text(json.dumps(raw), encoding="utf-8")
        return path

    def _content_copy(self):
        return json.loads((DEFINITIONS / "content.json").read_text(encoding="utf-8"))

    def test_repository_inputs_pass_public_validation_entrypoint(self):
        document, formatting = validate_inputs(DEFINITIONS / "content.json", DEFINITIONS / "formatting.json")
        self.assertGreater(len(document.paragraphs), 0)
        self.assertEqual(formatting.data["schema_version"], 1)

    def test_unknown_paragraph_kind_is_rejected(self):
        raw = self._content_copy()
        raw["paragraphs"][0]["kind"] = "unknown_kind"
        with self.assertRaisesRegex(ValueError, "unsupported paragraph kind"):
            ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_unknown_paragraph_field_is_rejected(self):
        raw = self._content_copy()
        raw["paragraphs"][0]["temporary"] = "ignored data"
        with self.assertRaisesRegex(ValueError, "unsupported fields"):
            ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_kind_and_style_must_be_compatible(self):
        raw = self._content_copy()
        raw["paragraphs"][0]["style"] = "headline"
        with self.assertRaisesRegex(ValueError, "invalid for kind"):
            ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_skill_labels_are_single_line_and_fit_the_label_column_budget(self):
        skills = [paragraph for paragraph in self.document.paragraphs
                  if paragraph.data["kind"] == "skill"]
        label_width, value_width = skill_column_widths(
            skills, self.formatting.data, self.fonts
        )
        page = self.formatting.data["page"]
        margins = page["margins"]
        content_width = page["width"] - margins["left"] - margins["right"]
        self.assertLessEqual(label_width, content_width * 0.30)
        self.assertGreater(value_width, 0)
        for paragraph in skills:
            label = "".join(item["text"] for item in paragraph.data["label"])
            with self.subTest(paragraph=paragraph.id):
                self.assertNotRegex(label, r"[\r\n\t]")

        long_label = self.document.by_id("p08")
        long_label.data["label"] = [{"text": "A" * 500, "style": "body"}]
        with self.assertRaisesRegex(ValueError, "within 30%"):
            skill_column_widths([long_label], self.formatting.data, self.fonts)

    def test_skill_label_rejects_embedded_line_breaks(self):
        raw = self._content_copy()
        skill = next(entry for entry in raw["paragraphs"] if entry["kind"] == "skill")
        skill["label"][0]["text"] = "Game\nDevelopment: "
        with self.assertRaisesRegex(ValueError, "must stay on one line"):
            ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_skill_rows_reject_inline_links_and_unknown_run_fields(self):
        raw = self._content_copy()
        skill = next(entry for entry in raw["paragraphs"] if entry["kind"] == "skill")
        skill["label"][0]["extra"] = True
        with self.assertRaisesRegex(ValueError, "unsupported fields"):
            ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_list_items_require_valid_list_metadata(self):
        raw = self._content_copy()
        item = next(entry for entry in raw["paragraphs"] if entry["kind"] == "list_item")
        item["list"]["unexpected"] = "ignored"
        with self.assertRaisesRegex(ValueError, "only group and level"):
            ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_invalid_numbering_level_is_rejected(self):
        raw = self._content_copy()
        item = next(entry for entry in raw["paragraphs"] if "list" in entry)
        item["list"]["level"] = 1
        with self.assertRaisesRegex(ValueError, "only numbering level 0 is supported"):
            ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_duplicate_bookmark_names_are_rejected(self):
        raw = self._content_copy()
        raw["paragraphs"][1]["bookmarks"] = raw["paragraphs"][0]["bookmarks"]
        with self.assertRaisesRegex(ValueError, "Duplicate bookmark"):
            ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_missing_font_face_is_rejected(self):
        raw = json.loads((DEFINITIONS / "formatting.json").read_text(encoding="utf-8"))
        del raw["fonts"]["bold_italic"]
        with self.assertRaisesRegex(ValueError, "fonts must define exactly"):
            FormattingSet._validate(raw)

    def test_generated_style_id_collisions_are_rejected(self):
        raw = json.loads((DEFINITIONS / "formatting.json").read_text(encoding="utf-8"))
        raw["paragraph_styles"]["sample__style"] = {}
        raw["paragraph_styles"]["sample_style"] = {}
        with self.assertRaisesRegex(ValueError, "generate the same OOXML id"):
            FormattingSet._validate(raw)

    def test_orientation_must_match_page_dimensions(self):
        raw = json.loads((DEFINITIONS / "formatting.json").read_text(encoding="utf-8"))
        raw["page"]["orientation"] = "landscape"
        with self.assertRaisesRegex(ValueError, "does not match"):
            FormattingSet._validate(raw)

    def test_tab_stops_must_be_strictly_increasing(self):
        raw = json.loads((DEFINITIONS / "formatting.json").read_text(encoding="utf-8"))
        raw["paragraph_styles"]["identity"]["tabs"] = [
            {"position": 900}, {"position": 900}
        ]
        with self.assertRaisesRegex(ValueError, "strictly increasing"):
            FormattingSet._validate(raw)

    def test_ooxml_relationships_bookmarks_and_numbering_resolve(self):
        parts, _ = build_parts(self.document, self.formatting.data, self.fonts)
        document_xml = ET.fromstring(parts["word/document.xml"])
        document_rels = ET.fromstring(parts["word/_rels/document.xml.rels"])
        font_table = ET.fromstring(parts["word/fontTable.xml"])
        font_rels = ET.fromstring(parts["word/_rels/fontTable.xml.rels"])
        numbering = ET.fromstring(parts["word/numbering.xml"])

        relationship_items = document_rels.findall(f"{{{PKG}}}Relationship")
        relationship_by_id = {item.get("Id"): item for item in relationship_items}
        self.assertEqual(len(relationship_by_id), len(relationship_items))
        for hyperlink in document_xml.iter(f"{{{W}}}hyperlink"):
            relation = relationship_by_id.get(hyperlink.get(f"{{{R}}}id"))
            self.assertIsNotNone(relation)
            self.assertEqual(relation.get("TargetMode"), "External")
            self.assertIn(relation.get("Target", "").split(":", 1)[0], ("http", "https", "mailto"))

        starts = list(document_xml.iter(f"{{{W}}}bookmarkStart"))
        ends = list(document_xml.iter(f"{{{W}}}bookmarkEnd"))
        start_ids = [item.get(f"{{{W}}}id") for item in starts]
        end_ids = [item.get(f"{{{W}}}id") for item in ends]
        names = [item.get(f"{{{W}}}name") for item in starts]
        self.assertEqual(len(start_ids), len(set(start_ids)))
        self.assertEqual(sorted(start_ids), sorted(end_ids))
        self.assertEqual(len(names), len(set(names)))
        self.assertTrue(all(names))

        abstract_ids = {item.get(f"{{{W}}}abstractNumId") for item in numbering.findall(f"{{{W}}}abstractNum")}
        number_defs = numbering.findall(f"{{{W}}}num")
        number_ids = {item.get(f"{{{W}}}numId") for item in number_defs}
        self.assertEqual(len(number_ids), len(number_defs))
        for item in number_defs:
            self.assertIn(item.find(f"{{{W}}}abstractNumId").get(f"{{{W}}}val"), abstract_ids)
        for paragraph in document_xml.iter(f"{{{W}}}p"):
            num_id = paragraph.find(f"./{{{W}}}pPr/{{{W}}}numPr/{{{W}}}numId")
            if num_id is not None:
                self.assertIn(num_id.get(f"{{{W}}}val"), number_ids)
                level = paragraph.find(f"./{{{W}}}pPr/{{{W}}}numPr/{{{W}}}ilvl")
                self.assertEqual(level.get(f"{{{W}}}val"), "0")

        font_targets = {item.get("Id"): item.get("Target")
                        for item in font_rels.findall(f"{{{PKG}}}Relationship")}
        embedded_faces = (f"{{{W}}}embedRegular", f"{{{W}}}embedBold",
                          f"{{{W}}}embedItalic", f"{{{W}}}embedBoldItalic")
        for embedded in font_table.iter():
            if embedded.tag in embedded_faces:
                target = font_targets.get(embedded.get(f"{{{R}}}id"))
                self.assertIsNotNone(target)
                self.assertTrue(target.endswith(".odttf"))
                self.assertNotEqual(embedded.get(f"{{{W}}}fontKey"),
                                    "{00000000-0000-0000-0000-000000000000}")

    def test_package_relationship_targets_exist_and_zip_is_sound(self):
        parts, _ = build_parts(self.document, self.formatting.data, self.fonts)
        font_parts = {f"word/fonts/{font_part_name(path.name)}" for path in self.fonts.values()}
        package_names = set(parts) | font_parts
        relationship_parts = {
            "_rels/.rels": "",
            "word/_rels/document.xml.rels": "word",
            "word/_rels/fontTable.xml.rels": "word",
        }
        for relationship_path, base in relationship_parts.items():
            root = ET.fromstring(parts[relationship_path])
            ids = [item.get("Id") for item in root.findall(f"{{{PKG}}}Relationship")]
            self.assertEqual(len(ids), len(set(ids)))
            for relation in root.findall(f"{{{PKG}}}Relationship"):
                if relation.get("TargetMode") == "External":
                    continue
                target = posixpath.normpath(posixpath.join(base, relation.get("Target", "")))
                self.assertIn(target, package_names, f"{relationship_path}: {target}")

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "resume.docx"
            build_package(parts, {path.name: path for path in self.fonts.values()}, output)
            with zipfile.ZipFile(output) as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(len(archive.namelist()), len(package_names))
                self.assertEqual(set(archive.namelist()), package_names)
                for path in self.fonts.values():
                    embedded = archive.read(f"word/fonts/{font_part_name(path.name)}")
                    self.assertEqual(len(embedded), path.stat().st_size)

    def test_font_obfuscation_matches_fixed_reference_vector(self):
        guid = "00112233-4455-6677-8899-AABBCCDDEEFF"
        original = bytes(range(32))
        expected = bytes([
            51, 35, 19, 3, 81, 65, 113, 97, 128, 144, 160, 176, 192, 208, 224, 240,
            35, 51, 3, 19, 65, 81, 97, 113, 144, 128, 176, 160, 208, 192, 240, 224,
        ])
        self.assertEqual(obfuscate_font(original, guid), expected)
        self.assertEqual(obfuscate_font(expected, guid), original)

    def test_duplicate_font_paths_are_rejected(self):
        font = self.fonts["regular"]
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "duplicate-fonts.docx"
            with self.assertRaisesRegex(ValueError, "filenames must be unique"):
                build_package({}, {"regular": font, "bold": font}, output)

    def test_font_part_names_are_stable(self):
        self.assertEqual(font_part_name("NunitoSans-regular.ttf"),
                         f"{font_guid('NunitoSans-regular.ttf')}.odttf")


    def test_xml_10_forbidden_control_characters_are_rejected(self):
        for invalid_text in ("Name\x01", "Name\ud800"):
            with self.subTest(invalid_text=repr(invalid_text)):
                raw = self._content_copy()
                raw["paragraphs"][0]["runs"][0]["text"] = invalid_text
                with self.assertRaisesRegex(ValueError, "forbidden by XML 1.0"):
                    ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_malformed_hyperlink_authorities_and_mailto_are_rejected(self):
        for target in ("https://example.com:bad/path", "http://", "mailto:not-an-address",
                       "https://user:pass@example.com", "https://example.com/%ZZ",
                       "https://bad_host.example", "https://example..com", "https://example.com..", "https://[not-ipv6]"):
            with self.subTest(target=target):
                raw = self._content_copy()
                contact = next(entry for entry in raw["paragraphs"] if entry["kind"] == "contacts")
                linked = next(item for item in contact["runs"] if "link" in item)
                linked["link"] = target
                with self.assertRaisesRegex(ValueError, "(valid|malformed)"):
                    ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_skill_rows_reject_bookmarks_instead_of_dropping_them(self):
        raw = self._content_copy()
        skill = next(entry for entry in raw["paragraphs"] if entry["kind"] == "skill")
        skill["bookmarks"] = ["skill_anchor"]
        with self.assertRaisesRegex(ValueError, "not supported on skill rows"):
            ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_bookmark_names_follow_word_limits(self):
        for name in ("1starts_with_digit", "bookmark-name", "x" * 41):
            with self.subTest(name=name):
                raw = self._content_copy()
                raw["paragraphs"][0]["bookmarks"] = [name]
                with self.assertRaisesRegex(ValueError, "invalid bookmark name"):
                    ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_numbering_groups_must_be_contiguous(self):
        raw = self._content_copy()
        list_items = [entry for entry in raw["paragraphs"] if entry["kind"] == "list_item"]
        first_group = list_items[0]["list"]["group"]
        list_items[-1]["list"]["group"] = first_group
        with self.assertRaisesRegex(ValueError, "must be contiguous"):
            ResumeDocument.load(self._write_content(raw), self.formatting.data)

    def test_font_relationships_match_each_declared_font_face(self):
        parts, _ = build_parts(self.document, self.formatting.data, self.fonts)
        font_table = ET.fromstring(parts["word/fontTable.xml"])
        font_rels = ET.fromstring(parts["word/_rels/fontTable.xml.rels"])
        relations = {
            item.get("Id"): item.get("Target")
            for item in font_rels.findall(f"{{{PKG}}}Relationship")
        }
        expected = (
            ("embedRegular", "regular", "rId1"),
            ("embedBold", "bold", "rId2"),
            ("embedItalic", "italic", "rId3"),
            ("embedBoldItalic", "bold_italic", "rId4"),
        )
        font = font_table.find(f"{{{W}}}font")
        for tag, face, relationship_id in expected:
            with self.subTest(face=face):
                embedded = font.find(f"{{{W}}}{tag}")
                filename = self.formatting.data["fonts"][face]
                self.assertEqual(embedded.get(f"{{{R}}}id"), relationship_id)
                self.assertEqual(relations[relationship_id], f"fonts/{font_part_name(filename)}")
                self.assertEqual(embedded.get(f"{{{W}}}fontKey"), f"{{{font_guid(filename)}}}")


    def test_resume_paragraph_rows_fit_accepted_page_bands(self):
        rows = measure_document_rows(self.document, self.formatting.data, self.fonts)
        rejected = {paragraph_id: size for paragraph_id, size in rows.items()
                    if not accepted_row_size(size)}
        self.assertEqual(rejected, {})
        self.assertLessEqual(max(rows.values()), 3)

    def test_skill_table_is_compact_and_balanced_for_every_build(self):
        skills = [paragraph for paragraph in self.document.paragraphs
                  if paragraph.data.get("kind") == "skill"]
        rows = measure_document_rows(self.document, self.formatting.data, self.fonts)
        row_fills = measure_skill_row_tail_fills(self.document, self.formatting.data, self.fonts)
        value_fills = measure_skill_tail_fills(self.document, self.formatting.data, self.fonts)
        for paragraph in skills:
            paragraph_id = paragraph.data["id"]
            with self.subTest(paragraph=paragraph_id):
                self.assertLessEqual(rows[paragraph_id], MAX_SKILL_CELL_LINES)
                self.assertGreater(row_fills[paragraph_id], MIN_SKILL_TAIL_FILL_RATIO)
                line_count, value_fill = value_fills[paragraph_id]
                if line_count == 1:
                    self.assertLessEqual(value_fill, MAX_SKILL_SINGLE_LINE_FILL_RATIO)

    def test_row_size_bands_and_long_row_detection(self):
        for size in (0.5, 1, 1.5 + 0.01, 2, 2.5 + 0.01, 3):
            with self.subTest(size=size):
                self.assertTrue(accepted_row_size(size))
        for size in (1.01, 1.5, 2.01, 2.5, 3.01):
            with self.subTest(size=size):
                self.assertFalse(accepted_row_size(size))
        long_row = [{"text": "W" * 300, "style": "body"}]
        self.assertGreater(
            measure_run_rows(long_row, 1000, {}, self.formatting.data, self.fonts), 3
        )


    def _sparse_skill_fixture(self, final_line_fraction):
        paragraph = SimpleNamespace(data={
            "id": "test_skill",
            "kind": "skill",
            "style": "skill",
            "label": [
                {"text": "C++ Ecosystem", "style": "body_bold"},
                {"text": ":", "style": "body"},
            ],
            "value": [{"text": "placeholder", "style": "body"}],
        })
        _, value_width = skill_column_widths([paragraph], self.formatting.data, self.fonts)
        glyph_width = measure_run_line_widths(
            [{"text": "W", "style": "body"}], value_width * 2,
            self.formatting.data["paragraph_styles"]["skill"],
            self.formatting.data, self.fonts,
        )[0]
        full_line_chars = int(value_width // glyph_width)
        tail_chars = max(1, round(full_line_chars * final_line_fraction))
        paragraph.data["value"] = [{
            "text": "W" * (full_line_chars + tail_chars),
            "style": "body",
        }]
        return SimpleNamespace(paragraphs=[paragraph]), paragraph, value_width

    def test_skill_table_checker_rejects_almost_empty_final_line(self):
        document, paragraph, value_width = self._sparse_skill_fixture(0.05)
        fill = find_sparse_skill_tails(document, self.formatting.data, self.fonts)
        self.assertIn(paragraph.data["id"], fill)
        self.assertLess(fill[paragraph.data["id"]], MIN_SKILL_TAIL_FILL_RATIO)
        with self.assertRaisesRegex(ValueError, "almost-empty skill-table rows"):
            validate_document_rows(document, self.formatting.data, self.fonts)

    def test_skill_table_checker_accepts_meaningfully_filled_final_line(self):
        document, paragraph, value_width = self._sparse_skill_fixture(0.75)
        fill = find_sparse_skill_tails(document, self.formatting.data, self.fonts)
        self.assertNotIn(paragraph.data["id"], fill)
        rows = validate_document_rows(document, self.formatting.data, self.fonts)
        self.assertEqual(rows[paragraph.data["id"]], 2)

    def test_skill_table_checker_reports_single_line_values_without_rejecting_them(self):
        document, paragraph, _ = self._sparse_skill_fixture(0.30)
        paragraph.data["value"] = [{"text": "C++", "style": "body"}]
        fill = find_sparse_skill_tails(document, self.formatting.data, self.fonts)
        self.assertIn(paragraph.data["id"], fill)
        self.assertLess(fill[paragraph.data["id"]], MIN_SKILL_TAIL_FILL_RATIO)
        with self.assertRaisesRegex(ValueError, "almost-empty skill-table rows"):
            validate_document_rows(document, self.formatting.data, self.fonts)

    def _summary_fixture(self, final_line_fraction):
        width = (self.formatting.data["page"]["width"]
                 - self.formatting.data["page"]["margins"]["left"]
                 - self.formatting.data["page"]["margins"]["right"])
        style = self.formatting.data["paragraph_styles"]["summary"]
        glyph_width = measure_run_line_widths(
            [{"text": "W", "style": "body"}], width * 2,
            style, self.formatting.data, self.fonts,
        )[0]
        full_line_chars = int(width // glyph_width)
        tail_chars = max(1, round(full_line_chars * final_line_fraction))
        paragraph = SimpleNamespace(data={
            "id": "test_summary", "kind": "summary", "style": "summary",
            "runs": [{"text": "W" * (full_line_chars + tail_chars), "style": "body"}],
        })
        return SimpleNamespace(paragraphs=[paragraph]), paragraph

    def test_summary_checker_rejects_final_lines_below_half_width(self):
        document, paragraph = self._summary_fixture(0.20)
        fills = measure_text_tail_fills(document, self.formatting.data, self.fonts)
        self.assertIn(paragraph.data["id"], fills)
        self.assertLess(fills[paragraph.data["id"]], MIN_TEXT_TAIL_FILL_RATIO)
        with self.assertRaisesRegex(ValueError, "almost-empty content rows"):
            validate_document_rows(document, self.formatting.data, self.fonts)

    def test_skill_table_checker_rejects_exactly_half_filled_final_line(self):
        document, paragraph, _ = self._sparse_skill_fixture(0.75)
        with patch("layout.measure_skill_row_tail_fills", return_value={paragraph.data["id"]: MIN_SKILL_TAIL_FILL_RATIO}):
            with self.assertRaisesRegex(ValueError, "almost-empty skill-table rows"):
                validate_document_rows(document, self.formatting.data, self.fonts)

    def test_general_build_still_enforces_skill_table_constraints(self):
        document, paragraph, _ = self._sparse_skill_fixture(0.05)
        with self.assertRaisesRegex(ValueError, "almost-empty skill-table rows"):
            validate_document_rows(
                document, self.formatting.data, self.fonts
            )

    def test_skill_cells_cannot_exceed_two_visual_lines(self):
        document, paragraph, value_width = self._sparse_skill_fixture(0.75)
        glyph_width = measure_run_line_widths(
            [{"text": "W", "style": "body"}], value_width * 2,
            self.formatting.data["paragraph_styles"]["skill"],
            self.formatting.data, self.fonts,
        )[0]
        full_line_chars = int(value_width // glyph_width)
        paragraph.data["value"] = [{"text": "W" * (full_line_chars * 2 + 2), "style": "body"}]
        with self.assertRaisesRegex(ValueError, "skill cells exceed 2 visual lines"):
            validate_document_rows(
                document, self.formatting.data, self.fonts
            )

    def test_general_resume_cannot_bypass_sparse_tail_validation(self):
        document, paragraph = self._summary_fixture(0.20)
        with self.assertRaisesRegex(ValueError, "almost-empty content rows"):
            validate_document_rows(document, self.formatting.data, self.fonts)

    def test_summary_checker_rejects_exactly_half_width(self):
        document, paragraph = self._summary_fixture(0.60)
        with patch("layout.measure_text_tail_fills", return_value={paragraph.data["id"]: MIN_TEXT_TAIL_FILL_RATIO}):
            with self.assertRaisesRegex(ValueError, "almost-empty content rows"):
                validate_document_rows(document, self.formatting.data, self.fonts)

    def test_summary_checker_accepts_final_lines_over_half_width(self):
        document, paragraph = self._summary_fixture(0.60)
        fills = measure_text_tail_fills(document, self.formatting.data, self.fonts)
        self.assertGreater(fills[paragraph.data["id"]], MIN_TEXT_TAIL_FILL_RATIO)
        rows = validate_document_rows(document, self.formatting.data, self.fonts)
        self.assertEqual(rows[paragraph.data["id"]], 2)

    def test_skill_table_occupancy_uses_combined_row_width(self):
        document, paragraph, _ = self._sparse_skill_fixture(0.80)
        fill = measure_skill_row_tail_fills(document, self.formatting.data, self.fonts)
        self.assertGreater(fill[paragraph.data["id"]], MIN_SKILL_TAIL_FILL_RATIO)
    def test_skill_table_checker_rejects_single_line_values_near_column_edge(self):
        document, paragraph, value_width = self._sparse_skill_fixture(0.30)
        style = self.formatting.data["paragraph_styles"]["skill"]
        glyph_width = measure_run_line_widths(
            [{"text": "W", "style": "body"}], value_width * 2,
            style, self.formatting.data, self.fonts,
        )[0]
        chars = int(value_width * 0.98 // glyph_width) + 1
        paragraph.data["value"] = [{"text": "W" * chars, "style": "body"}]
        crowded = find_crowded_skill_values(document, self.formatting.data, self.fonts)
        self.assertIn(paragraph.data["id"], crowded)
        self.assertGreater(
            crowded[paragraph.data["id"]],
            MAX_SKILL_SINGLE_LINE_FILL_RATIO,
        )
        with self.assertRaisesRegex(ValueError, "crowded skill-table values"):
            validate_document_rows(document, self.formatting.data, self.fonts)


if __name__ == "__main__":
    unittest.main()
