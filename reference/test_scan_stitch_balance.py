"""End-to-end checks for balanced scan chains across uneven clock domains."""
import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
PLANNER = ROOT / "tools/scan_stitch_planner.py"
CHECKER = ROOT / "tools/scan_lockup_checker.py"


class ScanStitchBalanceTests(unittest.TestCase):
    def run_plan(self, counts, chains):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source, output = root / "cells.csv", root / "plan.csv"
            expected_cells = set()
            with source.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                writer.writerow(["instance", "clock_domain", "x_um", "y_um"])
                for domain, count in enumerate(counts):
                    for i in range(count):
                        cell = f"u{domain}/q{i}"
                        expected_cells.add(cell)
                        writer.writerow([cell, f"clk{domain:02d}", i * 10, domain * 8 + i % 3])
            subprocess.run([sys.executable, str(PLANNER), str(source), "--chains",
                            str(chains), "--out", str(output)], check=True, capture_output=True)
            subprocess.run([sys.executable, str(CHECKER), str(output)],
                           check=True, capture_output=True)
            first = output.read_bytes()
            subprocess.run([sys.executable, str(PLANNER), str(source), "--chains",
                            str(chains), "--out", str(output)], check=True, capture_output=True)
            self.assertEqual(first, output.read_bytes())
            with output.open(newline="", encoding="utf-8") as stream:
                rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), len(expected_cells))
        self.assertEqual({r["instance"] for r in rows}, expected_cells)
        by_chain = [[r for r in rows if int(r["chain"]) == c] for c in range(chains)]
        for chain in by_chain:
            self.assertEqual([int(r["position"]) for r in chain], list(range(len(chain))))
            domains = [r["clock_domain"] for r in chain]
            self.assertEqual(domains, sorted(domains))
            for i, row in enumerate(chain):
                crossing = i > 0 and domains[i] != domains[i - 1]
                self.assertEqual(int(row["lockup_before"]), int(crossing))
        return [len(chain) for chain in by_chain]

    def test_singleton_domains_do_not_all_land_on_chain_zero(self):
        self.assertEqual(self.run_plan([1] * 8, 4), [2, 2, 2, 2])

    def test_uneven_domain_remainders_do_not_accumulate(self):
        self.assertEqual(self.run_plan([3, 3, 1, 5], 4), [3, 3, 3, 3])

    def test_nondivisible_total_differs_by_at_most_one_cell(self):
        sizes = self.run_plan([2, 1, 1, 3, 5], 5)
        self.assertEqual(sorted(sizes), [2, 2, 2, 3, 3])

    def test_even_domain_groups_keep_their_balance(self):
        self.assertEqual(self.run_plan([4, 8, 4], 4), [4, 4, 4, 4])


if __name__ == "__main__":
    unittest.main()
