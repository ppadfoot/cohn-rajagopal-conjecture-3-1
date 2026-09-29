#!/usr/bin/env python3
"""Check (default) or intentionally rewrite SHA256SUMS. Standard library only."""
from __future__ import annotations
import argparse
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
IGNORED_PARTS = {'.git', '__pycache__', '.venv', '_build', 'dist', '.pytest_cache'}
IGNORED_NAMES = {'SHA256SUMS', '.DS_Store'}

def files(root: Path = ROOT) -> list[Path]:
    out = []
    for path in root.rglob('*'):
        rel = path.relative_to(root)
        if any(p in IGNORED_PARTS for p in rel.parts) or path.name in IGNORED_NAMES:
            continue
        if path.suffix in {'.pyc', '.pyo'}:
            continue
        if path.is_symlink():
            raise ValueError(f'Symlinks are not supported: {rel}')
        if path.is_file():
            out.append(path)
    return sorted(out, key=lambda p: p.relative_to(root).as_posix())

def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def manifest(root: Path = ROOT) -> str:
    return ''.join(f'{digest(p)}  {p.relative_to(root).as_posix()}\n' for p in files(root))

def verify(root: Path = ROOT) -> int:
    path = root / 'SHA256SUMS'
    if not path.is_file():
        raise ValueError('SHA256SUMS is missing.')
    expected = path.read_text(encoding='utf-8')
    actual = manifest(root)
    if actual != expected:
        old = {line.split('  ', 1)[1]: line.split('  ', 1)[0]
               for line in expected.splitlines() if '  ' in line}
        new = {p.relative_to(root).as_posix(): digest(p) for p in files(root)}
        changed = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
        raise ValueError('Checksum/file-list mismatch: ' + ', '.join(changed))
    return len(files(root))

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Only after reviewing intentional edits.')
    args = parser.parse_args()
    if args.write:
        (ROOT / 'SHA256SUMS').write_text(manifest(), encoding='utf-8')
        print(f'Wrote SHA256SUMS for {len(files())} files.')
    else:
        print(f'PASS: {verify()} files match SHA256SUMS.')

if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError) as exc:
        print(f'FAILED: {exc}', file=sys.stderr)
        raise SystemExit(1)
