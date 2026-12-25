#!/usr/bin/env python3
"""Run the pinned defensive toolkit on this repository's synthetic inputs only."""
from __future__ import annotations
import argparse, dataclasses, hashlib, json, pathlib, re, subprocess, sys
from importlib.metadata import version

ROOT=pathlib.Path(__file__).resolve().parent
FIX=ROOT/'fixtures'
BIN=ROOT/'.venv'/'bin'
TOOLS=ROOT/'.tools'
EXPECTED={'relicgate':'0.2.0','sharelog-scrub':'0.2.0','runbookquill':'0.2.0'}

def digest(path):
    if path.is_symlink() or not path.is_file(): raise ValueError('fixture not a regular file')
    return hashlib.sha256(path.read_bytes()).hexdigest()

def inventory():
    return {str(p.relative_to(FIX)):digest(p) for p in sorted(FIX.rglob('*')) if p.is_file()}

def run(args, expected=0):
    # Explicit argument vectors, fixed repository-local fixtures, no shell or network.
    proc=subprocess.run([str(v) for v in args],cwd=ROOT,capture_output=True,text=True,timeout=40)
    if proc.returncode!=expected: raise RuntimeError(f'{pathlib.Path(args[0]).name}: expected exit {expected} got {proc.returncode}: {proc.stderr[:300]}')
    return proc.stdout,proc.stderr

def require(condition, message):
    if not condition: raise RuntimeError(message)

def write(path,text):
    with path.open('x',encoding='utf8') as f: f.write(text)

def jsonable(x):
    if dataclasses.is_dataclass(x):return dataclasses.asdict(x)
    if isinstance(x,tuple):return list(x)
    if hasattr(x,'model_dump'):return x.model_dump()
    raise TypeError(f'cannot serialize {type(x).__name__}')

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--output',default='results',help='new output directory name, not a path'); a=p.parse_args()
    if not re.fullmatch(r'results(?:-[A-Za-z0-9_-]{1,40})?',a.output):raise SystemExit('output must be results or results-NAME')
    for dist,v in EXPECTED.items():
        if version(dist)!=v: raise RuntimeError(f'expected {dist} {v}')
    # The bundled fixture and all original copies are never written by this script.
    original=inventory(); dest=ROOT/a.output; dest.mkdir(exist_ok=False)
    summary={'schema':'defensiveops-lab/1','fixtures':'synthetic only','versions':EXPECTED|{'ConfigTally':'0.2.0','ChronoTriage':'0.2.0','NoteGhost':'1.0.0-rc.1'},'checks':[]}
    def check(name,report,detail):
        summary['checks'].append({'name':name,'result':'pass','report':report,'observation':detail}); print(f'PASS {name}: {detail}')
    # 1. Release artifact verification with basic SBOM consistency checks.
    s,_=run([BIN/'relicgate',FIX/'release','--sbom','bom.json','--strict','--format','json']); rel=json.loads(s); write(dest/'release-report.json',s)
    require(rel['status']=='pass' and len(rel['artifacts'])==2 and rel['sbom']['validation']=='basic_metadata_only','unexpected release report')
    check('RelicGate','release-report.json','synthetic manifest and required SBOM metadata verification passed')
    # 2. Review a sanitized copy, never replace original logs.
    s,e=run([BIN/'sharelog-scrub',FIX/'support.log.txt','--preview']);write(dest/'redaction-preview.txt',s+e)
    s,e=run([BIN/'sharelog-scrub',FIX/'support.log.txt',dest/'support-sanitized.txt']);write(dest/'redaction-summary.txt',s+e)
    sanitized=(dest/'support-sanitized.txt').read_text(); require('analyst@example.test' not in sanitized and '192.0.2.10' not in sanitized,'sample redaction did not match')
    check('ShareLog Scrub','support-sanitized.txt','sample email and IPv4 address redacted in a new copy')
    # 3. Expected worker change plus unexpected debug change. Exit 1 is expected, not a crash.
    s,_=run([TOOLS/'configtally','-format','json','-allow','/application/workers','-ignore','/metadata',FIX/'before.json',FIX/'after.json'],expected=1);drift=json.loads(s);write(dest/'config-drift.json',s)
    s,_=run([TOOLS/'configtally','-format','summary','-allow','/application/workers','-ignore','/metadata',FIX/'before.json',FIX/'after.json'],expected=1);write(dest/'config-summary.txt',s)
    require('Modified: 2' in s and 'Unallowed: 1' in s and drift['allowed']==1 and drift['unallowed']==1,'unexpected configuration summary')
    check('ConfigTally','config-summary.txt','two modifications: one allowed, one unallowed; count-only report')
    # 4. Combine supplied timeline exports; one duplicate is intentionally present.
    s,_=run([TOOLS/'chronotriage','--summary',FIX/'events.csv',FIX/'monitor.json']); timeline=json.loads(s);write(dest/'timeline-summary.json',s)
    s2,_=run([TOOLS/'chronotriage',FIX/'events.csv',FIX/'monitor.json']);write(dest/'timeline.json',s2)
    require(timeline['input_occurrences']==4 and timeline['unique_events']==3 and timeline['duplicate_occurrences']==1,'unexpected timeline counts')
    check('ChronoTriage','timeline-summary.json','normalized and summarized synthetic timestamps; duplicate aggregation is not corroboration')
    # 5. Retrieve preselected, non-sensitive reference material using the local library only.
    from runbookquill import Catalog
    cat=Catalog.from_documents({'review.md':(FIX/'review.md').read_bytes()})
    listing=cat.list_runbooks(); search=cat.search('review'); outline=cat.outline('review'); excerpt=cat.read('review',start_line=1,max_lines=8)
    write(dest/'runbook-review.json',json.dumps({'listing':listing,'search':search,'outline':outline,'excerpt':excerpt},default=jsonable,indent=2)+'\n')
    require(len(listing)==1 and listing[0]['id']=='review' and len(search)>0 and outline['heading_count']==4 and excerpt['sha256']==digest(FIX/'review.md'),'unexpected catalog report')
    check('RunbookQuill','runbook-review.json','local read-only catalog returned approved synthetic checklist; no instructions executed')
    # 6. Companion offline evidence review, unrelated to the synthetic config incident.
    source=FIX/'noteghost-demo.bin'; s,_=run([TOOLS/'noteghost-cli','tab',source,dest/'noteghost-case']);write(dest/'noteghost-run.txt',s)
    s,_=run([TOOLS/'noteghost-cli','verify',dest/'noteghost-case']);write(dest/'noteghost-verify.txt',s)
    require('Verified 3 files' in s,'unexpected NoteGhost verification')
    check('NoteGhost','noteghost-verify.txt','bundled synthetic sample exported and unsigned checksum manifest verified')
    if original!=inventory():raise RuntimeError('fixture hash inventory changed')
    summary['fixture_sha256']=original;summary['limitations']=['Only synthetic samples; no live controls or security detection claims.','Hash matching checks integrity relative to a manifest, not authenticity.','Redaction/summaries do not guarantee removal of all sensitive information.','Runbook library exercise is not MCP protocol validation.','Do not act on a synthetic observation as a real incident.']
    write(dest/'lab-report.json',json.dumps(summary,indent=2)+'\n')
    print('PASS original fixture hashes unchanged')
    print('Six local checks passed; report:',dest.relative_to(ROOT)/'lab-report.json')

if __name__=='__main__': main()
