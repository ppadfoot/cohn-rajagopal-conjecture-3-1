#!/usr/bin/env python3
"""Change planned GitHub owner/repository in local metadata. No network/writes to GitHub."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import sys
import checksums

ROOT=Path(__file__).resolve().parents[1]

def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--owner',required=True)
    parser.add_argument('--repository')
    args=parser.parse_args()
    if not re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?',args.owner):
        raise ValueError('Invalid GitHub owner.')
    old=json.loads((ROOT/'repository.json').read_text())
    repo=args.repository or old['repository']
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,99}',repo):
        raise ValueError('Invalid repository name.')
    oldurl=old['repository_url']; oldsite=old['site_url']
    newurl=f'https://github.com/{args.owner}/{repo}'
    newsite=f'https://{args.owner.lower()}.github.io/{repo}/'
    for p in checksums.files(ROOT):
        if p.suffix.lower() not in {'.md','.html','.json','.xml','.cff','.bib','.txt','.yml','.yaml'}:
            continue
        text=p.read_text(encoding='utf-8')
        changed=text.replace(oldurl,newurl).replace(oldsite,newsite)
        if changed!=text: p.write_text(changed,encoding='utf-8')
    config=json.loads((ROOT/'repository.json').read_text())
    config.update(owner=args.owner,repository=repo,repository_url=newurl,site_url=newsite)
    (ROOT/'repository.json').write_text(json.dumps(config,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (ROOT/'SHA256SUMS').write_text(checksums.manifest(),encoding='utf-8')
    print(f'Local configuration updated: {args.owner}/{repo}')
    print('Regenerate local release assets with python3 tools/prepare_release.py.')

if __name__=='__main__':
    try: main()
    except (ValueError,OSError) as exc:
        print(f'FAILED: {exc}',file=sys.stderr); raise SystemExit(1)
