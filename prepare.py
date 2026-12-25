#!/usr/bin/env python3
"""Prepare exactly the pinned public release packages; no network unless --download."""
from __future__ import annotations
import argparse, hashlib, json, pathlib, platform, shutil, subprocess, sys, tarfile, tempfile, urllib.request, urllib.parse, venv, zipfile

ROOT = pathlib.Path(__file__).resolve().parent
LIMIT = 24 * 1024 * 1024
LOCK = ROOT / 'tool-lock.json'
DOWNLOADS = ROOT / '.downloads'
TOOLS = ROOT / '.tools'
ENV = ROOT / '.venv'

class HTTPSOnly(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urllib.parse.urlsplit(newurl).scheme != 'https':
            raise ValueError('non-HTTPS redirect rejected')
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def sha(path: pathlib.Path) -> str:
    if path.is_symlink() or not path.is_file() or path.stat().st_size > LIMIT:
        raise ValueError(f'expected bounded regular file: {path.name}')
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(65536), b''): h.update(block)
    return h.hexdigest()

def download(item, dest):
    url=f"https://github.com/harsh-h4x/{item['repo']}/releases/download/{item['tag']}/{item['name']}"
    opener=urllib.request.build_opener(HTTPSOnly())
    temp=None
    try:
        with opener.open(url, timeout=40) as response, tempfile.NamedTemporaryFile(dir=DOWNLOADS, delete=False) as out:
            temp=pathlib.Path(out.name); total=0
            while block:=response.read(65536):
                total+=len(block)
                if total>LIMIT: raise ValueError('download exceeds bound')
                out.write(block)
        if sha(temp)!=item['sha256']: raise ValueError('download digest mismatch')
        temp.replace(dest)
    finally:
        if temp and temp.exists(): temp.unlink()

def read_binary(path, name):
    if path.suffix=='.zip':
        with zipfile.ZipFile(path) as z:
            entries=[e for e in z.infolist() if pathlib.PurePosixPath(e.filename).name==name and not e.is_dir()]
            if len(entries)!=1 or entries[0].file_size > LIMIT or ((entries[0].external_attr >> 16) & 0o170000)==0o120000: raise ValueError('unexpected ZIP member')
            with z.open(entries[0]) as f: data=f.read(LIMIT+1)
    else:
        with tarfile.open(path,'r:gz') as t:
            entries=[e for e in t.getmembers() if pathlib.PurePosixPath(e.name).name==name and e.isfile()]
            if len(entries)!=1 or entries[0].size>LIMIT: raise ValueError('unexpected TAR member')
            with t.extractfile(entries[0]) as f: data=f.read(LIMIT+1)
    if not data.startswith(b'\x7fELF') or len(data)>LIMIT: raise ValueError('expected bounded ELF binary')
    return data

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--download',action='store_true',help='allow HTTPS downloads from the pinned public GitHub releases'); args=p.parse_args()
    if platform.system()!='Linux' or platform.machine() not in ('x86_64','AMD64'): raise SystemExit('This pinned lab preparation supports Linux x86_64/WSL only.')
    entries=json.loads(LOCK.read_text()); DOWNLOADS.mkdir(exist_ok=True); TOOLS.mkdir(exist_ok=True)
    # Deliberately accept only the checked-in static lock, with no custom path or URL arguments.
    wheels=[]
    for item in entries:
        name=item['name']; path=DOWNLOADS/name
        if pathlib.Path(name).name!=name: raise ValueError('unsafe lock filename')
        if not path.exists():
            if not args.download: raise FileNotFoundError(f'missing pinned asset {name}; use --download or provide it manually')
            download(item,path)
        if sha(path)!=item['sha256']: raise ValueError(f'bad SHA-256: {name}')
        print(f'Verified {name}')
        if name.endswith('.whl'): wheels.append(str(path))
        else:
            dest=TOOLS/item['binary']; data=read_binary(path,item['binary'])
            if dest.exists():
                if dest.is_symlink() or not dest.is_file() or dest.read_bytes()!=data: raise ValueError(f'refusing to replace {dest.name}')
            else:
                with dest.open('xb') as f: f.write(data)
            dest.chmod(0o755)
    if not ENV.exists(): venv.EnvBuilder(with_pip=True).create(ENV)
    py=ENV/'bin'/'python'
    # The lab intentionally uses RunbookQuill's dependency-free Catalog API, not its MCP server.
    subprocess.run([str(py),'-m','pip','install','--no-index','--no-deps',*wheels],check=True,timeout=120)
    print('Preparation complete. No registry names were installed, only pinned local wheels.')

if __name__=='__main__': main()
