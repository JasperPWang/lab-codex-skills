"""Regression tests for the bundle validation entry point, using isolated fixtures."""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


class ValidateAllTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "skill bundle"
        self.scripts = self.root / "scripts"
        self.scripts.mkdir(parents=True)
        for name in ("validate-all.sh", "simple-validate-skills.py"):
            shutil.copyfile(Path(__file__).with_name(name), self.scripts / name)
        self.validator = self.root / "validator.py"
        self.validator.write_text(
            "import pathlib, sys\n"
            "text = (pathlib.Path(sys.argv[1]) / 'SKILL.md').read_text()\n"
            "if not text.startswith('---\\n') or 'forbidden' in text:\n"
            "    sys.exit('strict rejection')\n"
        )

    def check_bundle(self, strict=True):
        env = dict(os.environ, HOME=str(self.root),
                   VALIDATOR=str(self.validator) if strict else "")
        return subprocess.run(["bash", str(self.scripts / "validate-all.sh")],
                              env=env, capture_output=True, text=True)

    def add_skill(self, name, description="valid"):
        folder = self.root / name
        folder.mkdir()
        (folder / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: {description}\n---\n"
        )

    def test_valid_and_empty(self):
        for strict in (True, False):
            self.assertNotEqual(self.check_bundle(strict).returncode, 0)
        self.add_skill("sample")
        for strict in (True, False):
            self.assertEqual(self.check_bundle(strict).returncode, 0)

    def test_bad_skill_between_valid_ones(self):
        for name in ("a", "b", "c"):
            self.add_skill(name)
        (self.root / "b" / "SKILL.md").write_text("# No frontmatter\n")
        for strict in (True, False):
            result = self.check_bundle(strict)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("b:", result.stderr)

    def test_rejection_cannot_fall_back_to_basic(self):
        self.add_skill("sample", "forbidden")
        self.assertEqual(self.check_bundle(False).returncode, 0)
        result = self.check_bundle()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("strict rejection", result.stderr)

    def test_portable_description(self):
        self.add_skill("sample")
        path = self.root / "sample" / "SKILL.md"
        for value in ("", "  # comment", '""', "null", "|\n  ", ">-\n  real text"):
            with self.subTest(value=value):
                path.write_text(f"---\nname: sample\ndescription: {value}\nlicense: MIT\n---\n")
                result = self.check_bundle(False)
                self.assertEqual(result.returncode, 0 if "real text" in value else 1)

    def test_collect_both_failure_types(self):
        self.add_skill("a", '""')
        self.add_skill("b", "forbidden")
        result = self.check_bundle()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("a: missing description", result.stderr)
        self.assertIn("b: strict rejection", result.stderr)


if __name__ == "__main__":
    unittest.main()
