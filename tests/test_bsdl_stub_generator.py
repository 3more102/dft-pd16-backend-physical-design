"""Exercise the review-stub generator against the demo TAP contract."""
import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class BsdlStubTests(unittest.TestCase):
    def rows(self):
        with (ROOT / "dft" / "package_pins.csv").open(newline="") as source:
            return list(csv.DictReader(source))

    def generate(self, rows):
        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder)
            pins = work / "map.csv"
            stub = work / "stub.txt"
            with pins.open("w", newline="") as output:
                writer = csv.DictWriter(output, fieldnames=self.rows()[0])
                writer.writeheader()
                writer.writerows(rows)
            command = [sys.executable, ROOT / "tools" / "bsdl_stub_generator.py",
                       "--pins", pins, "--out", stub]
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            return result, stub.read_text() if stub.exists() else None

    def test_documented_map_matches_sixteen_bit_demo(self):
        result, stub = self.generate(self.rows())
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Boundary register length: 16", stub)
        self.assertIn("bit 15: PAD_IN7", stub)
        self.assertIn("NOT package-qualified BSDL", stub)

    def test_bad_bit_map_does_not_write_review_artifact(self):
        normal = self.rows()
        for broken in (normal[:-1],
                       [*normal[:-1], {**normal[-1], "boundary_bit": "0"}],
                       [*normal[:-1], {**normal[-1], "boundary_bit": "-1"}],
                       [*normal[:-1], {**normal[-1], "boundary_bit": "16"}]):
            with self.subTest(last=broken[-1]["boundary_bit"], size=len(broken)):
                result, stub = self.generate(broken)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("boundary bit", result.stderr.lower())
                self.assertIsNone(stub)

    def test_distinct_bit_indices_cannot_repeat_a_pin(self):
        normal = self.rows()
        result, stub = self.generate([*normal[:-1], {**normal[-1], "pin": normal[0]["pin"]}])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate pin", result.stderr.lower())
        self.assertIsNone(stub)


if __name__ == "__main__":
    unittest.main()
