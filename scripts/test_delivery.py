"""Offline tests. Deck/PDF tests also need python-pptx, reportlab and Poppler."""
from pathlib import Path
import shutil
import os
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import delivery_rules as rules

try:
    from pptx import Presentation
    from pptx.util import Pt
    from reportlab.pdfgen.canvas import Canvas
except ImportError:
    Presentation = None

CHECK = rules.ROOT / "personal-design-taste/scripts/check_delivery.py"
BLOCK = (rules.ROOT / rules.REF / "global-delivery.md").read_bytes().strip()


class Rules(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.target = self.home / "AGENTS.md"

    def test_install_preserves_unmanaged_content(self):
        self.target.write_bytes(b"existing\r\n")
        self.target.chmod(0o640)
        with self.assertRaises(ValueError):
            rules.install(self.home, BLOCK)
        self.assertEqual(self.target.read_bytes(), b"existing\r\n")
        rules.install(self.home, BLOCK, True)
        expected = b"existing\r\n\n" + BLOCK + b"\n"
        self.assertEqual(self.target.read_bytes(), expected)
        self.assertEqual(self.target.stat().st_mode & 0o777, 0o640)
        before = self.target.stat().st_ino
        rules.install(self.home, BLOCK, True)
        self.assertEqual(self.target.stat().st_ino, before)
        self.target.write_bytes(expected + b"other\n")
        updated = BLOCK.replace(b"delivery.md", b"updated.md")
        rules.install(self.home, updated, True)
        self.assertEqual(self.target.read_bytes(), expected.replace(BLOCK, updated) + b"other\n")

    def test_new_file_and_refusals(self):
        rules.install(self.home, BLOCK, True)
        rules.install(self.home, BLOCK)
        self.assertEqual(self.target.stat().st_nlink, 1)
        self.assertEqual(self.target.stat().st_mode & 0o777, 0o600)
        for bad in (BLOCK + BLOCK, rules.BEGIN, rules.END, rules.END + b"\n" + rules.BEGIN,
                    b"prefix" + BLOCK, BLOCK + b"suffix", b"\xff"):
            self.target.write_bytes(bad)
            with self.assertRaises(ValueError):
                rules.install(self.home, BLOCK, True)
            self.assertEqual(self.target.read_bytes(), bad)
        self.target.unlink()
        self.target.symlink_to(self.home / "missing")
        with self.assertRaises(ValueError):
            rules.install(self.home, BLOCK, True)
        self.target.unlink()
        (self.home / "AGENTS.override.md").write_text("override")
        with self.assertRaises(ValueError):
            rules.install(self.home, BLOCK, True)
        self.assertFalse(self.target.exists())

    def test_bom_and_line_endings(self):
        for old in (b"no newline", b"old\r\n", b"\xef\xbb\xbf" + BLOCK.replace(b"\n", b"\r\n")):
            self.target.write_bytes(old)
            rules.install(self.home, BLOCK, True)
            rules.install(self.home, BLOCK)
            self.assertEqual(self.target.read_bytes().count(rules.BEGIN), 1)
            self.assertTrue(self.target.read_bytes().startswith(old.split(rules.BEGIN)[0]))

    def test_concurrent_edit(self):
        self.target.write_bytes(b"original")
        flush = rules.os.fchmod

        def edit(fd, mode):
            flush(fd, mode)
            self.target.write_bytes(b"changed by user")

        with patch.object(rules.os, "fchmod", side_effect=edit), self.assertRaises(ValueError):
            rules.install(self.home, BLOCK, True)
        self.assertEqual(self.target.read_bytes(), b"changed by user")
        self.assertEqual(list(self.home.iterdir()), [self.target])


@unittest.skipUnless(Presentation and shutil.which("pdfinfo"), "requires python-pptx, reportlab, pdfinfo")
class Delivery(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.template = self.home / "Documents/PPT/Academic Template.potx"
        self.template.parent.mkdir(parents=True)
        self.deck = self.home / "meeting.pptx"
        self.pdf = self.home / "test.pdf"
        self.p = Presentation()
        self.p.slide_layouts[2].name = "Section"
        self.p.slide_layouts[4].name = "Comparison"
        self.p.save(str(self.template))
        for _ in range(5):
            for layout in (2, 1):
                slide = self.p.slides.add_slide(self.p.slide_layouts[layout])
                title = slide.shapes.title
                title.text = "Test"
                title.text_frame.paragraphs[0].runs[0].font.size = Pt(24)
        self.p.save(str(self.deck))

    def run_check(self, *args, error=None):
        result = subprocess.run([sys.executable, "-B", str(CHECK), *map(str, args)],
                                env=dict(os.environ, HOME=str(self.home)),
                                capture_output=True, text=True)
        if error is None:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)

    def make_pdf(self, count, dims=(720, 540)):
        doc = Canvas(str(self.pdf), pagesize=dims)
        for _ in range(count):
            doc.drawString(40, 40, "Test")
            doc.showPage()
        doc.save()

    def test_active_layouts_and_size(self):
        self.run_check(self.deck, "--meeting", "--min-pt", 24)
        self.run_check(self.deck, "--meeting", "--min-pt", 25, error="below minimum")
        self.p.slides.add_slide(self.p.slide_layouts[4])
        self.p.save(str(self.deck))
        self.run_check(self.deck, "--academic", error="Comparison")
        self.p.slide_width = Pt(777)
        self.p.save(str(self.deck))
        self.run_check(self.deck, "--academic", error="dimensions")

    def test_wrong_master_or_section(self):
        self.p.slides.add_slide(self.p.slide_layouts[2])
        self.p.save(str(self.deck))
        self.run_check(self.deck, "--meeting", error="five Section")
        self.p.slide_master.element.find("{*}txStyles/{*}bodyStyle/{*}lvl1pPr").set("indent", "-1")
        self.p.save(str(self.deck))
        self.run_check(self.deck, "--academic", error="master text styles")

    def test_scaled_text_and_hidden_slide(self):
        from pptx.oxml.xmlchemy import OxmlElement
        title = self.p.slides[0].shapes.title
        fit = OxmlElement("a:normAutofit")
        fit.set("fontScale", "50000")
        title.text_frame._txBody.bodyPr.append(fit)
        self.p.save(str(self.deck))
        self.run_check(self.deck, "--min-pt", 13, error="below minimum")
        self.p.slides[0]._element.set("show", "0")
        self.p.save(str(self.deck))
        self.run_check(self.deck, error="hidden")

    def test_pdf(self):
        self.make_pdf(10)
        self.run_check(self.deck, "--meeting", "--pdf", self.pdf)
        self.make_pdf(1)
        self.run_check(self.pdf, "--pages", 1)
        self.run_check(self.deck, "--pdf", self.pdf, error="expected 10")
        self.make_pdf(10, (540, 720))
        self.run_check(self.deck, "--pdf", self.pdf, error="aspect mismatch")
        doc = Canvas(str(self.pdf), pagesize=(720, 540))
        for i in range(10):
            if i == 8:
                doc.setPageSize((540, 720))
                doc.setPageRotation(90)
            doc.drawString(40, 40, "Test")
            doc.showPage()
        doc.save()
        self.run_check(self.deck, "--pdf", self.pdf, error="page 9")


if __name__ == "__main__":
    unittest.main()
