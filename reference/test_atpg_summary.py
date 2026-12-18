import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / 'tools' / 'atpg_summary.py'


class AtpgSummaryTests(unittest.TestCase):
    def test_report_metric_labels(self):
        cases = [
            ('Undetected faults: 17\nDetected faults: 93\n',
             {'detected_faults': 93, 'undetected_faults': 17}),
            ('Undetected faults: 17\n', {'undetected_faults': 17}),
            ('Rejected patterns: 41\n\tNumber of patterns = 4\n'
             'Tentative test coverage: 5%\n  FAULT COVERAGE = 76.25%\n',
             {'patterns': 4, 'test_coverage_pct': 76.25}),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / 'report.txt'
            for source, expected in cases:
                with self.subTest(source=source):
                    report.write_text(source, encoding='utf-8')
                    run = subprocess.run([sys.executable, str(TOOL), str(report)],
                                         text=True, capture_output=True, check=True)
                    self.assertEqual(json.loads(run.stdout), expected)


if __name__ == '__main__':
    unittest.main()
