"""Rebuild six source-only ZIPs and their PDFs in clean temporary directories."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import json
import os
import re
import subprocess

root = Path(__file__).resolve().parent
papers = ['divisible-three', 'hamming', 'kernels', 'exclusion', 'dihedral', 'quadratic']


def build(name):
    folder = root / name
    tex = (folder / 'main.tex').read_bytes()
    text = tex.decode()
    keys = re.findall(r'\\bibitem\{([^}]+)\}', text)
    used = {key.strip() for group in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}', text)
            for key in group.split(',')}
    if set(keys) != used or len(set(keys)) != len(keys):
        raise ValueError((name, 'bibliography', used.symmetric_difference(keys)))
    if re.search(r'\\(?:input|include|write18|includegraphics|bibliography)\b', text):
        raise ValueError((name, 'check source dependencies'))
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        entry = ZipInfo('main.tex', date_time=(2026, 12, 6, 0, 0, 0))
        entry.external_attr = 0o100644 << 16
        with ZipFile(work / 'source.zip', 'w') as z:
            z.writestr(entry, tex, compress_type=ZIP_DEFLATED, compresslevel=9)
        with ZipFile(work / 'source.zip') as z:
            if z.namelist() != ['main.tex'] or z.read('main.tex') != tex or z.testzip():
                raise ValueError((name, 'archive'))
            z.extractall(work)
        env = dict(os.environ, SOURCE_DATE_EPOCH='1796515200', FORCE_SOURCE_DATE='1', TZ='UTC')
        for _ in range(3):
            run = subprocess.run(['pdflatex', '-no-shell-escape', '-halt-on-error',
                                  '-interaction=nonstopmode', 'main.tex'],
                                 cwd=work, env=env, stdout=subprocess.PIPE)
            if run.returncode:
                raise RuntimeError((name, run.stdout[-1800:]))
        log = (work / 'main.log').read_text(errors='replace')
        flags = re.findall(r'^.*(?:Warning:|Overfull |Underfull |Missing character:|undefined references).*$',
                           log, re.M)
        if flags:
            raise ValueError((name, flags))
        pages = subprocess.check_output(['pdftotext', '-layout', 'main.pdf', '-'],
                                        cwd=work).decode().split('\f')
        if not pages[-1].strip():
            pages.pop()
        if not all(len(p.strip()) > 180 and '??' not in p and '\ufffd' not in p for p in pages):
            raise ValueError((name, 'PDF text check'))
        if 'Christopher D. Long' not in pages[0] or 'References' not in ''.join(pages):
            raise ValueError((name, 'front or back matter'))
        pdf = (work / 'main.pdf').read_bytes()
        archive = (work / 'source.zip').read_bytes()
        (folder / 'main.pdf').write_bytes(pdf)
        (folder / 'hexagon-source.zip').write_bytes(archive)
    return name, {'pages': len(pages), 'references': len(keys),
                  'sha256': {f: sha256(data).hexdigest() for f, data in
                             [('main.tex', tex), ('hexagon-source.zip', archive), ('main.pdf', pdf)]}}


if __name__ == '__main__':
    with ThreadPoolExecutor(4) as pool:
        results = dict(pool.map(build, papers))
    (root/'manifest.json').write_text(json.dumps(results, indent=2) + '\n')
    for paper, info in results.items():
        print(paper, info['pages'], 'pages,', info['references'], 'cited entries')
