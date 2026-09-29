#!/usr/bin/env python3
"""Negative end-to-end tests of verify.py. Standard library, Python >= 3.10."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

def main() -> dict:
    here = Path(__file__).resolve().parent
    table = here.parent / 'paper' / 'certificate_table.tex'
    if not table.is_file():
        table = here.parent / 'certificate_table.tex'
    if not table.is_file():
        raise ValueError('The printed certificate_table.tex is required for these tests.')
    original = json.loads((here / 'certificate.json').read_text())
    results = []
    for kind in ('coefficient_plus_one', 'nonpositive_coefficient', 'printed_table_plus_one'):
        with tempfile.TemporaryDirectory(prefix='conj31_negative_') as temp:
            root = Path(temp)
            sub = root / 'anc'; sub.mkdir()
            shutil.copy2(here / 'verify.py', sub / 'verify.py')
            shutil.copy2(table, root / 'certificate_table.tex')
            data = json.loads(json.dumps(original))
            if kind == 'coefficient_plus_one':
                data['terms'][0]['coefficient'] += 1
                expected = 'certificate polynomial identity failed'
            elif kind == 'nonpositive_coefficient':
                data['terms'][0]['coefficient'] = 0
                expected = 'certificate data invalid'
            else:
                txt = (root / 'certificate_table.tex').read_text()
                if '12 & 77' not in txt:
                    raise ValueError('Expected printed test fixture not found.')
                (root / 'certificate_table.tex').write_text(txt.replace('12 & 77', '12 & 78', 1))
                expected = 'printed certificate table differs from data'
            (sub / 'certificate.json').write_text(json.dumps(data))
            proc = subprocess.run([sys.executable, str(sub / 'verify.py')], text=True,
                                  capture_output=True, check=False, timeout=60)
            if proc.returncode != 1 or expected not in proc.stderr:
                raise ValueError(f'Negative test was not correctly rejected: {kind}')
            results.append({'mutation': kind, 'exit_code': proc.returncode,
                            'expected_error': expected, 'status': 'REJECTED_AS_EXPECTED'})
    return {'status': 'PASS', 'scope': 'Three corrupted fixtures; not adversarial completeness.',
            'tests': results}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    try:
        text = json.dumps(main(), indent=2, sort_keys=True) + '\n'
        if args.output:
            args.output.write_text(text)
        else:
            print(text, end='')
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        parser.exit(1, f'TEST FAILED: {exc}\n')
