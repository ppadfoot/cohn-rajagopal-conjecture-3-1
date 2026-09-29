#!/usr/bin/env python3
"""Create local release assets only. Does not create/publish a GitHub release."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import shutil
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import checksums

ROOT=Path(__file__).resolve().parents[1]

def main() -> None:
    checksums.verify(ROOT)
    config=json.loads((ROOT/'repository.json').read_text())
    name=f"{config['repository']}-{config['release_tag']}"
    out=ROOT/'dist'; out.mkdir(exist_ok=True)
    archive=out/(name+'.zip')
    with ZipFile(archive,'w',compression=ZIP_DEFLATED,compresslevel=9) as z:
        for p in checksums.files(ROOT)+[ROOT/'SHA256SUMS']:
            rel=p.relative_to(ROOT).as_posix()
            # Constant ZIP timestamps make content reproducible, not publicly timestamped.
            info=ZipInfo(config['repository']+'/'+rel,date_time=(1980,1,1,0,0,0))
            info.compress_type=ZIP_DEFLATED; info.create_system=3
            info.external_attr=0o100644<<16
            z.writestr(info,p.read_bytes())
    paper=out/f"Conj31-{config['release_tag']}.pdf"
    shutil.copyfile(ROOT/'paper/Conj31.pdf',paper)
    manifest=out/'SHA256SUMS'; shutil.copyfile(ROOT/'SHA256SUMS',manifest)
    assets=[archive,paper,manifest]
    sums=''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n' for p in assets)
    (out/'release-assets.sha256').write_text(sums,encoding='utf-8')
    print('Local assets only; upload all four to a draft release before publication:')
    for p in assets+[out/'release-assets.sha256']: print(p)

if __name__=='__main__':
    try: main()
    except (ValueError,OSError) as exc:
        print(f'FAILED: {exc}',file=sys.stderr); raise SystemExit(1)
