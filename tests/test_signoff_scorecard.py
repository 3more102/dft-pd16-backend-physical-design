import math
from pathlib import Path
import runpy
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/signoff/signoff_scorecard.py"
evaluate = runpy.run_path(str(SCRIPT))["evaluate"]


class SignoffScorecardTypes(unittest.TestCase):
    def test_rejects_values_that_could_look_like_a_pass(self):
        for value, target, mode in [
                ("false", True, "bool"), (1, True, "bool"), ([True], True, "bool"),
                (False, 0, "max"), ("0", 0, "max"),
                (math.inf, 95., "min"), (-math.inf, 0., "max")]:
            with self.subTest(value=value, mode=mode):
                self.assertEqual(evaluate(value, target, mode), "FAIL")

    def test_valid_and_missing_controls(self):
        for value, target, mode, status in [
                (None, 95., "min", "TBD"), (True, True, "bool", "PASS"),
                (False, True, "bool", "FAIL"), (95.0, 95., "min", "PASS"),
                (94.9, 95., "min", "FAIL"), (0, 0, "max", "PASS"), (1, 0, "max", "FAIL")]:
            with self.subTest(value=value, mode=mode):
                self.assertEqual(evaluate(value, target, mode), status)
