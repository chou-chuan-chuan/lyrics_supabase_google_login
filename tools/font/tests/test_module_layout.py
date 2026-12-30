"""Check the same module search path used by the font CI commands."""

from pathlib import Path
import subprocess
import sys
from textwrap import dedent
import unittest


FONT_DIR = Path(__file__).resolve().parents[1]


class FontModules(unittest.TestCase):
    def run_python(self, *args):
        result = subprocess.run(
            [sys.executable, "-B", *args], cwd=FONT_DIR, text=True, capture_output=True
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout

    def test_imports_do_not_run_tools(self):
        # Use a fresh interpreter so test discovery cannot mask missing imports.
        script = dedent("""\
            from importlib import import_module
            from pathlib import Path
            from unittest.mock import patch
            from PIL import Image

            with patch.object(Image.Image, "save") as save:
                for folder in ("checks", "glyphs", "layout", "metrics", "renderers"):
                    for path in sorted(Path(folder).rglob("*.py")):
                        if path.name != "__init__.py":
                            module = import_module(".".join(path.with_suffix("").parts))
                            assert Path(module.__file__).resolve() == path.resolve(), path
                save.assert_not_called()
        """)
        self.assertEqual(self.run_python("-c", script, "--invalid-on-import"), "")

    def test_math_checks_run_as_modules(self):
        for module in ("verify_gaussian_comparison", "verify_note_annotation_layout"):
            with self.subTest(module=module):
                self.assertIn("PASS:", self.run_python("-m", "checks.math." + module))
