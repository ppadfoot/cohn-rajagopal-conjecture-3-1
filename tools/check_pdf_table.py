#!/usr/bin/env python3
"""Optional exact binding of the PDF's Table 1. Requires PyMuPDF."""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys

try:
    import fitz
except ImportError:
    raise SystemExit('Install the optional dependency: python3 -m pip install -r tools/requirements-pdf-audit.txt')

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('conj31_verify', ROOT/'anc/verify.py')
if spec is None or spec.loader is None:
    raise SystemExit('Could not load the verification module.')
verifier = importlib.util.module_from_spec(spec); spec.loader.exec_module(verifier)

def main() -> dict:
    pdf = ROOT/'paper/Conj31.pdf'
    with fitz.open(pdf) as doc:
        pages = [p.get_text(sort=True) for p in doc]
        page_count = len(doc)
        author_field = doc.metadata.get('author', '')
    if 'Timofei Iuzhakov' not in author_field or 'Dmitry Vetrov' not in author_field:
        raise ValueError('Expected author names missing from PDF metadata.')
    matches = [t for t in pages if 'Table 1. The coefficients' in t]
    if len(matches) != 1:
        raise ValueError('Unique printed table not found.')
    body = matches[0].split('Table 1. The coefficients', 1)[1]
    entries: dict[tuple[int, ...], int] = {}; started = False
    for raw in body.splitlines():
        line = raw.strip()
        if re.match(r'^\d{2,3}\s+\d+\b', line) and re.fullmatch(r'[\d\s–—-]+', line):
            started = True
            digits = re.findall(r'\d+', line)
            if len(digits) % 2:
                raise ValueError('Odd table field count.')
            for i in range(0,len(digits),2):
                index = tuple(map(int,digits[i]))
                if index in entries:
                    raise ValueError('Duplicate table index.')
                entries[index] = int(digits[i+1])
        elif started and line:
            break
    data = json.loads((ROOT/'anc/certificate.json').read_text())
    expected = {tuple(t['indices']): t['coefficient'] for t in data['terms']}
    if len(entries) != 34 or entries != expected:
        raise ValueError('Printed PDF table differs from the certificate data.')
    forms = [verifier.affine(row) for row in data['forms_constant_then_y1_to_y5']]
    terms = [{'indices':list(ix),'coefficient':c} for ix,c in sorted(entries.items())]
    got = verifier.expand_certificate(forms,terms)
    target = {(0,0,0,0,0):F(140)}
    for i in range(5):
        mon = [0]*5; mon[i]=2; target[tuple(mon)]=F(-112)
    if got != target:
        raise ValueError('Exact PDF-coefficient expansion failed.')
    return {'status':'PASS','pdf':'paper/Conj31.pdf',
            'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),
            'pages':page_count,'authors_metadata':author_field,
            'printed_coefficients':34,'all_positive':all(c>0 for c in entries.values()),
            'polynomial':'140 - 112*(y1^2+y2^2+y3^2+y4^2+y5^2)',
            'arithmetic':'fractions.Fraction',
            'scope':'Coefficients from the PDF text layer; affine forms from certificate.json. Not a formal proof.'}

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    try:
        text=json.dumps(main(),indent=2,sort_keys=True)+'\n'
        if args.output: args.output.write_text(text,encoding='utf-8')
        print(text,end='')
    except (ValueError,OSError) as exc:
        parser.exit(1,f'CHECK FAILED: {exc}\n')
