"""Checks for presentation/build.py: macro names, number formatting, and that every macro the documents use exists.

Run from the repository root: ``python3 -m unittest discover -s presentation/tests``.
"""

import re
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import build  # noqa: E402


class MacroNames(unittest.TestCase):
    def test_digits_are_spelled_out(self):
        self.assertEqual(build.macro_name(["tests", "pair4_windows", "p"]), "RTestsPairFourWindowsP")
        self.assertEqual(build.macro_name(["tests", "placebo50_windows"]), "RTestsPlaceboFiveZeroWindows")

    def test_numbers(self):
        self.assertEqual(build.tex_number(52706), "52,706")
        self.assertEqual(build.tex_number(0.610), "0.61")
        self.assertEqual(build.tex_number(0.0001), "0.0001")  # the floor of 9,999 shuffles
        self.assertEqual(build.tex_number("30 % a & b"), r"30 \% a \& b")


class DocumentsUseDefinedMacros(unittest.TestCase):
    def test_every_result_macro_is_generated(self):
        text = build.results_macros()
        defined = set(re.findall(r"\\newcommand\{\\(R\w+)\}", text))
        self.assertIn("RTestsSeed", defined)
        self.assertIn(r"\newcommand{\RTestsSeed}{1549}", text)  # a seed has no thousands separator
        self.assertIn(r"\newcommand{\RTestsPairFourWindowsExcess}{1.52}", text)  # 344 / 227.07, derived
        for doc in ("paper/paper.tex", "paper/approach-2.tex", "pitch/pitch-body.tex"):
            used = set(re.findall(r"\\(R[A-Z]\w*)", (HERE / doc).read_text(encoding="utf-8")))
            self.assertEqual(used - defined, set(), doc)

    def test_level1_numbers_and_rows(self):
        text = build.results_macros()
        self.assertIn(r"\newcommand{\RLevelOneEvaluable}{500}", text)
        self.assertIn(r"\newcommand{\RLevelOneKnownPairsP}{0.032}", text)
        self.assertIn(r"\newcommand{\RLevelOneExportGroups}{5,086}", text)
        self.assertIn(r"1 & QU0150 / KH0154 & UR1138 / AS138 & Ica & 0.650 & 13/18 \\", text)

    def test_level1_bars_add_up_to_the_score(self):
        snap = build.json.loads((HERE / "data" / "results-snapshot.json").read_text(encoding="utf-8"))
        bars = build.level1_macros(snap["level1"])[1]
        self.assertEqual(bars.count(r"\fill["), len(build.LEVEL1_FAMILIES) * len(snap["level1"]["top"]))
        for c in snap["level1"]["top"]:
            self.assertEqual(set(c["contrib"]), set(build.LEVEL1_FAMILIES))
            self.assertAlmostEqual(sum(c["contrib"].values()), c["score"], delta=.002)  # contributions sum to S


class Engine(unittest.TestCase):
    def test_auto_prefers_tectonic_and_falls_back_to_latexmk(self):
        self.assertEqual(build.pick_engine("auto", which=lambda name: f"/bin/{name}"), "tectonic")
        self.assertEqual(build.pick_engine("auto", which=lambda name: None if name == "tectonic" else "/bin/latexmk"),
                         "latexmk")

    def test_missing_engine_stops(self):
        with self.assertRaises(SystemExit):
            build.pick_engine("latexmk", which=lambda name: None)

    def test_commands(self):
        self.assertEqual(build.compile_command("tectonic", "paper.tex")[:3], ["tectonic", "-X", "compile"])
        cmd = build.compile_command("latexmk", "paper.tex")
        self.assertEqual(cmd[:2], ["latexmk", "-xelatex"])
        self.assertIn(f"-outdir={build.DIST}", cmd)
        self.assertEqual(cmd[-1], "paper.tex")


if __name__ == "__main__":
    unittest.main()
