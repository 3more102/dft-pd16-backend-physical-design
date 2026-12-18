from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / 'tools' / 'scan_chain_analyzer.py'


class ScanChainAnalyzerTests(unittest.TestCase):
    def test_verdicts(self):
        cases = (
            (0, 0, (), 2, 'lengths must be positive'),
            (3, 10, ('--max-imbalance-pct', 'inf'), 2, 'finite and nonnegative'),
            (3, 10, (), 2, 'imbalance=107.69%'),
            (10, 10, (), 0, 'imbalance=0.00%'),
        )
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / 'scan.txt'
            for a, b, opts, status, marker in cases:
                with self.subTest(a=a, b=b, opts=opts):
                    report.write_text(f'chain a length: {a}\nchain b length: {b}\n')
                    run = subprocess.run([sys.executable, str(TOOL), str(report), *opts],
                                         capture_output=True, text=True)
                    self.assertEqual(run.returncode, status)
                    self.assertIn(marker, run.stdout + run.stderr)


if __name__ == '__main__':
    unittest.main()
