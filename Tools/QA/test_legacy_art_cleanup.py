"""Regression checks for the retired gallery. All tool output stays in a sandbox."""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SPINE = ROOT / "Tools/Spine"
EXPORT = ROOT / "Tools/Aseprite/aseprite_export_pipeline.py"
SPINE_SCRIPTS = (
    "extract_master_golem_parts", "extract_master_golem_parts_v2",
    "generate_master_spine_complete", "generate_master_spine_complete_v3",
    "generate_stone_golem_spine", "test_clean_segmentation",
    "test_deep_overlap", "test_precise_polygons",
)


class LegacyArtCleanupTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.sandbox = Path(temp.name)

    def cli(self, script, *args, status=0):
        result = subprocess.run(
            [sys.executable, "-B", script, *args], cwd=self.sandbox,
            env={**os.environ, "PYTHONUTF8": "1"}, capture_output=True,
            text=True, encoding="utf-8", timeout=30,
        )
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        return result

    def test_retired_gallery(self):
        old = ROOT / "Art_Gallery/legacy"
        images = [p for p in old.rglob("*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif")]
        self.assertEqual(images, [])
        html = (old / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("<img", html)
        for url in re.findall(r'href="([^"]+)"', html):
            self.assertTrue((old / url).is_file(), url)

    def test_gallery_indexes_only_existing_review_pages(self):
        # Run a local copy to exercise real path discovery without updating the checkout.
        script = self.sandbox / "Scripts/setup_art_gallery.py"
        script.parent.mkdir()
        shutil.copyfile(ROOT / "Scripts/setup_art_gallery.py", script)
        gallery = self.sandbox / "Art_Gallery"
        gallery.mkdir()
        (gallery / "legacy").mkdir()
        (gallery / "legacy/example.png").touch()
        self.cli(script, status=1)
        self.assertFalse((gallery / "index.html").exists())
        (gallery / "verdant_frontier_env_b01_review.html").touch()
        self.cli(script)
        html = (gallery / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="verdant_frontier_env_b01_review.html"', html)
        self.assertNotIn("legacy", html)
        self.assertNotIn("phase_a1_visual_approval.html", html)
        self.assertNotIn("<img", html)

    def test_aseprite_requires_explicit_input(self):
        for mode in ("--armor", "--weapons"):
            with self.subTest(mode=mode):
                self.assertIn("--input", self.cli(EXPORT, mode, status=2).stderr)
                self.cli(EXPORT, mode, "-i", "missing.png", status=2)
                self.cli(EXPORT, mode, "-i", ".", status=2)
        self.assertEqual(list(self.sandbox.iterdir()), [])

    def test_aseprite_explicit_sources(self):
        for mode, source in (
            ("--weapons", "Weapons/WPN_Acolyte_01_Holy_War_Mace.png"),
            ("--armor", "Armor/ARM_Arcanist_01_Scholar_Tunic.png"),
        ):
            with self.subTest(mode=mode):
                path = ROOT / "Content/Art" / source
                self.cli(EXPORT, mode, "-i", path, "-o", "out")
                out = self.sandbox / "out"
                self.assertTrue((out / path.name).is_file())
                meta = json.loads((out / (path.stem + "_meta.json")).read_text(encoding="utf-8"))
                self.assertEqual((self.sandbox / meta["source_legacy_path"]).resolve(), path)

    def test_aseprite_rework_reports_failure_for_single_and_mixed_batch(self):
        invalid = ROOT / "Art_Gallery/vanguard_design_sheet_16x16.png"
        for mode, source in (
            ("--weapons", "Weapons/WPN_Acolyte_01_Holy_War_Mace.png"),
            ("--armor", "Armor/ARM_Arcanist_01_Scholar_Tunic.png"),
        ):
            with self.subTest(mode=mode):
                src = self.sandbox / mode[2:]
                src.mkdir()
                out = self.sandbox / (mode[2:] + "-out")
                bad = src / "Bad_32x32_native.png"
                shutil.copyfile(invalid, bad)
                result = self.cli(EXPORT, mode, "-i", bad, "-o", out, status=1)
                self.assertIn("REWORK_REQUIRED", result.stdout)
                self.assertFalse(out.exists())
                shutil.copyfile(ROOT / "Content/Art" / source, src / "Good_32x32_native.png")
                result = self.cli(EXPORT, mode, "-i", src.name, "-o", out, status=1)
                self.assertIn("1 PASS, 1 REWORK_REQUIRED", result.stdout)
                self.assertEqual(len(list(out.glob("*Good*.png"))), 1)
                self.assertEqual(len(list(out.glob("*Good*_meta.json"))), 1)
                self.assertEqual(list(out.glob("*Bad*")), [])

    def test_golem_scripts_fail_before_writing_without_master(self):
        for script in SPINE_SCRIPTS:
            with self.subTest(script=script):
                failure = self.cli(SPINE / (script + ".py"), status=2)
                self.assertIn("--master", failure.stderr)
        self.assertEqual(list(self.sandbox.iterdir()), [])

    def test_golem_fixed_masks_reject_missing_or_wrong_canvas(self):
        check = SPINE / "test_precise_polygons.py"
        self.cli(check, "--master", "missing.png", status=2)
        small = ROOT / "Art_Gallery/vanguard_design_sheet_S.png"
        self.assertIn("1024x1024", self.cli(check, "--master", small, status=2).stderr)
        self.assertEqual(list(self.sandbox.iterdir()), [])

    def test_golem_modules_have_no_import_side_effects(self):
        code = "import sys; sys.path.insert(0, sys.argv[1]); " + "; ".join(
            "import Tools.Spine." + script for script in SPINE_SCRIPTS
        )
        self.cli("-c", code, ROOT)
        self.assertEqual(list(self.sandbox.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
