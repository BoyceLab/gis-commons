"""Local tests for the synthetic clinic travel exercise. Run with Python 3."""
import csv
import io
import runpy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

DIR = Path(__file__).resolve().parents[1] / 'docs/training'
SCRIPT = DIR / 'clinic-routes.py'
app = runpy.run_path(str(SCRIPT))
HEADER = ','.join(app['INPUT']) + '\n'


def analyze(text):
    matrix = app['read_matrix'](io.StringIO(HEADER + text))
    return {k: app['summarize'](k, v) for k, v in matrix.items()}


class ClinicRoutes(unittest.TestCase):
    def test_cli_synthetic_and_existing_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'out.csv'
            args = [sys.executable, SCRIPT, DIR / 'synthetic-routes.csv', path]
            subprocess.run(args, check=True)
            with path.open(newline='', encoding='utf-8') as out:
                rows = list(csv.DictReader(out))
            self.assertEqual(len(rows), 8)
            self.assertEqual(list(rows[0].values()),
                             ['S01', 'ok', 'C02', '1800', '16093.44', '30.00', '10.00', '0_to_30'])
            self.assertEqual([r['clinic_id'] for r in rows[1:4]], ['C02', 'C01', 'C01'])
            self.assertEqual([r['result'] for r in rows[4:7]],
                             ['incomplete', 'unreachable', 'no_eligible'])
            for row in rows[4:7]:
                self.assertFalse(any(list(row.values())[2:]))
            self.assertEqual(rows[7]['drive_minutes'], '0.00')
            path.write_text('keep', encoding='utf-8')
            self.assertNotEqual(subprocess.run(args, capture_output=True).returncode, 0)
            self.assertEqual(path.read_text(encoding='utf-8'), 'keep')

    def test_upper_bounds_before_rounding(self):
        for seconds, band in [('0', '0_to_30'), ('1800', '0_to_30'),
                              ('1800.01', 'over_30_to_60'), ('3600', 'over_30_to_60'),
                              ('3600.01', 'over_60_to_90'), ('5400', 'over_60_to_90'),
                              ('5400.01', 'over_90')]:
            self.assertEqual(analyze(f'A,B,1,ok,{seconds},0')['A']['minute_band'], band)

    def test_tie_breaker_and_unknown(self):
        data = 'A,Z,1,ok,120,90\nA,Y,1,ok,120,90\nA,X,1,ok,120,100\n'
        self.assertEqual(analyze(data)['A']['clinic_id'], 'Y')
        self.assertEqual(analyze(data + 'A,B,1,unknown,,')['A'], {'origin_id': 'A', 'result': 'incomplete'})

    def test_invalid_input(self):
        for data in ['', 'A,B,1,ok,1,2\nA,B,1,ok,1,2', 'A,B,1,ok,1,2\nC,D,1,ok,1,2',
                     'A,B,1,ok,,0', 'A,B,1,ok,NaN,20', 'A,B,1,ok,1,-2', 'A,B,1,ok,0,Inf',
                     'A,B,1,unreachable,0,0', 'A,B,1,error,,', 'A,B,2,ok,0,0',
                     'A,B,1,ok,1,2,extra', 'A,B,1,ok,1', ',B,1,ok,30,0', '=1,B,1,ok,0,0']:
            with self.subTest(data=data), self.assertRaises(ValueError):
                analyze(data)


if __name__ == '__main__':
    unittest.main()
