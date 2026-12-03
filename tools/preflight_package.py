"""Optional human-run local package manifest. No network, execution, or secret extraction.
Usage: python preflight_package.py PATH [--output PATH_OUTSIDE_PACKAGE]
A structural preflight, not proof of safety, scope, or content sanitization.
"""
from pathlib import Path
import argparse, hashlib, json, os, stat, sys
p=argparse.ArgumentParser(); p.add_argument('path'); p.add_argument('--output'); a=p.parse_args()
root=Path(a.path).absolute()
def stop(msg):
    print('BLOCKED: '+msg,file=sys.stderr); sys.exit(2)
for anc in [root,*root.parents]:
    if anc.is_symlink() or getattr(anc,'is_junction',lambda:False)(): stop('linked package path')
if not root.is_dir(): stop('package must be a directory')
allowed={'.md','.txt','.json','.har','.png','.jpg','.jpeg','.webp','.pdf'}
files=[]; total=0
for f in sorted(root.rglob('*')):
    rel=f.relative_to(root)
    if f.is_symlink() or getattr(f,'is_junction',lambda:False)(): stop('linked item: '+str(rel))
    st=f.stat()
    if f.is_dir(): continue
    if not stat.S_ISREG(st.st_mode) or st.st_nlink!=1: stop('not a plain single-link file: '+str(rel))
    name=f.name.lower()
    if any(k in name for k in ('secret','credential','password','token','cookie','private-key','.env')): stop('potential secret filename: '+str(rel))
    if f.suffix.lower() not in allowed: stop('unsupported file type: '+str(rel))
    if len(files)>=50 or st.st_size>10*1024*1024: stop('file count/size limit: '+str(rel))
    total+=st.st_size
    if total>30*1024*1024: stop('package exceeds size limit')
    files.append((f,rel,st.st_size))
for required in ('report.md','brief.md'):
    if not any(str(rel)==required and sz>0 for _,rel,sz in files): stop('missing or empty '+required)
# Only run on files the human has already sanitized. Hashes do not establish content safety.
rows=[{'path':rel.as_posix(),'bytes':sz,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f,rel,sz in files]
manifest={'mode':'STRUCTURAL ONLY','content_safety':'NOT VERIFIED','files':rows,'manifest_sha256':hashlib.sha256(json.dumps(rows,sort_keys=True).encode()).hexdigest()}
result=json.dumps(manifest,indent=2)+'\n'
if a.output:
    out=Path(a.output).resolve()
    if out==root.resolve() or root.resolve() in out.parents: stop('output must be outside package')
    with out.open('x',encoding='utf-8') as h: h.write(result)
else: print(result,end='')
