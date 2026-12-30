"""Exercise the archived CLIs from outside the repository with real release fonts."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image
from fontTools.ttLib import TTFont

FONT = Path(__file__).resolve().parents[1]
ARCHIVE = FONT / "archive/japanese"

# entry point, before, after, number of sheets
PROOFS = [
    ("build_kana_master_proof", None, "1.008", 1),
    ("render_handwritten_hiragana_proof", None, "1.011", 2),
    ("render_special_japanese_proof", None, "1.013", 2),
    ("render_font_review_gates", "1.013", "1.014", 4),
    ("render_japanese_optical_alignment_proof", "1.014", "1.015", 1),
    ("render_hiragana_ke_u_optical_proof", "1.015", "1.016", 1),
    ("render_yong_alignment_proof", "1.017", "1.018", 1),
    ("render_oku_diagnostic_proof", "1.018", "1.020", 1),
    ("render_oku_optical_alignment_proof", "1.018", "1.020", 1),
    ("render_ki_proof", "1.020", "1.021", 1),
    ("render_ya_proof", "1.021", "1.022", 1),
    ("render_yoon_position_proofs", "1.022", "1.023", 3),
    ("render_cjk_vertical_alignment_proof", "1.023", "1.024", 1),
    ("render_hiragana_maintainer_batch_proof", "1.023", "1.024", 1),
    ("render_o_proof", "1.023", "1.024", 1),
    ("render_su_proof", "1.023", "1.024", 1),
    ("render_u_proof", "1.023", "1.024", 1),
    ("render_handwriting_fidelity_proof", "1.024-pr", "1.024", 1),
]


class HistoricalProofs(unittest.TestCase):
    def test_pinned_inputs_and_outputs(self):
        for script, before, after, count in PROOFS:
            with self.subTest(script=script), tempfile.TemporaryDirectory() as directory:
                work = Path(directory)
                result = subprocess.run(
                    [sys.executable, ARCHIVE / f"{script}.py"], cwd=work,
                    env={**os.environ, "TMPDIR": directory}, capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                if before:
                    self.assertIn(f"Before {before} (", result.stdout)
                self.assertIn(f"Rendering {after} (", result.stdout)

                # No --output-dir supplied. Only the proof directory should remain.
                outputs = list(work.glob("qfw-proofs-*"))
                self.assertEqual(len(outputs), 1)
                self.assertFalse(list(work.glob("qfw-inputs-*")))
                pngs = list(outputs[0].glob("*.png"))
                self.assertEqual(len(pngs), count)
                for proof in pngs:
                    folder = FONT / "proofs"
                    if script != "build_kana_master_proof":
                        folder /= "archive"
                    with Image.open(folder / proof.name) as stored, Image.open(proof) as generated:
                        self.assertEqual(generated.size, stored.size)
                        generated.verify()
                if script == "build_kana_master_proof":
                    with TTFont(outputs[0] / "quanfangwei-kana-master.ttf") as master:
                        self.assertEqual(master["name"].getDebugName(5), "Version 1.008")
                elif script == "render_handwriting_fidelity_proof":
                    path = outputs[0] / "quanfangwei-handwriting-fidelity-metrics.json"
                    self.assertEqual(len(json.loads(path.read_text(encoding="utf-8"))["glyphs"]), 8)

    def test_wrong_input_rejected_before_rendering(self):
        with tempfile.TemporaryDirectory() as directory:
            work = Path(directory)
            wrong = work / "wrong.ttf"
            wrong.write_bytes(b"wrong font")
            result = subprocess.run(
                [sys.executable, ARCHIVE / "render_o_proof.py", "--before-font", wrong,
                 "--output-dir", work / "out"],
                cwd=work, capture_output=True, text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Wrong TTF for 1.023", result.stderr)
            self.assertFalse((work / "out").exists())


if __name__ == "__main__":
    unittest.main()
