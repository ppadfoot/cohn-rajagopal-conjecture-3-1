#!/usr/bin/env python3
"""Offline integrity and deterministic supplementary checks. Python >= 3.10."""
from __future__ import annotations
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit
import checksums

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.targets: list[str] = []
        self.duplicates: list[str] = []
    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        ident = a.get('id')
        if ident:
            if ident in self.ids:
                self.duplicates.append(ident)
            self.ids.add(ident)
        for key in ('href', 'src'):
            target = a.get(key)
            if target:
                self.targets.append(target)

def check_html() -> dict:
    pages: dict[Path, Page] = {}
    for path in ROOT.rglob('*.html'):
        if any(x in checksums.IGNORED_PARTS for x in path.relative_to(ROOT).parts):
            continue
        parser = Page(); parser.feed(path.read_text(encoding='utf-8'))
        if parser.duplicates:
            raise ValueError(f'Duplicate HTML IDs in {path.name}: {parser.duplicates}')
        pages[path.resolve()] = parser
    checked = 0
    for path, page in pages.items():
        for link in page.targets:
            u = urlsplit(link)
            if u.scheme or u.netloc:
                continue
            target = (path.parent / unquote(u.path)).resolve() if u.path else path
            if not target.is_relative_to(ROOT.resolve()):
                raise ValueError(f'Local HTML link escapes repository: {link}')
            if target.is_dir():
                target = target / 'index.html'
            if not target.is_file():
                raise ValueError(f'Missing HTML target in {path.name}: {link}')
            if u.fragment and target.suffix == '.html':
                if target not in pages or unquote(u.fragment) not in pages[target].ids:
                    raise ValueError(f'Broken HTML anchor in {path.name}: {link}')
            checked += 1
    return {'pages': len(pages), 'local_targets_checked': checked}

def execute(script: str, output: Path) -> bytes:
    cmd = [sys.executable, str(ROOT / script), '--output', str(output)]
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=120, check=False)
    if proc.returncode:
        raise ValueError(f'{script} failed:\n{proc.stderr}')
    return output.read_bytes()

def main() -> dict:
    if sys.version_info < (3, 10):
        raise ValueError('Python 3.10 or later is required.')
    count = checksums.verify(ROOT)
    manifest = json.loads((ROOT / 'release-manifest.json').read_text())
    pdf = ROOT / manifest['manuscript']['path']
    if checksums.digest(pdf) != manifest['manuscript']['sha256']:
        raise ValueError('Reference PDF hash differs from release-manifest.json.')
    if not pdf.read_bytes().startswith(b'%PDF-'):
        raise ValueError('Reference manuscript is not a PDF.')
    with tempfile.TemporaryDirectory(prefix='conj31-checks-') as tmp:
        temp = Path(tmp)
        first = execute('anc/verify.py', temp / 'first.json')
        second = execute('anc/verify.py', temp / 'second.json')
        expected = (ROOT / 'verification/checks.json').read_bytes()
        if first != second or first != expected:
            raise ValueError('Verifier outputs differ from each other or the reference output.')
        negative = execute('anc/test_verifier.py', temp / 'negative.json')
        if negative != (ROOT / 'verification/negative_tests.json').read_bytes():
            raise ValueError('Negative tests differ from reference output.')
    return {'status': 'PASS', 'manifest_files': count,
            'pdf_sha256': checksums.digest(pdf),
            'two_verifier_runs_identical_to_reference': True,
            'negative_tests_identical_to_reference': True,
            'html': check_html(),
            'scope': 'File integrity and exact finite checks; not a formal proof or public timestamp.'}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='Optional report destination, preferably outside repository.')
    args = parser.parse_args()
    try:
        text = json.dumps(main(), indent=2, sort_keys=True) + '\n'
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(text, encoding='utf-8')
        print(text, end='')
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        parser.exit(1, f'CHECK FAILED: {exc}\n')
