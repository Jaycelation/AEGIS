"""Offline structural check of release files; no network or model calls."""
from pathlib import Path
import json, re, sys
root=Path(__file__).resolve().parents[1]
errors=[]
def check(ok,msg):
    if not ok: errors.append(msg)
def parse(p):
    txt=p.read_text(encoding='utf-8')
    if not txt.startswith('---\n') or txt.count('\n---\n')<1:
        errors.append(f'bad frontmatter {p}'); return {}
    return dict(line.split(': ',1) for line in txt.split('---',2)[1].strip().splitlines() if ': ' in line)
roles={}
for edition in ('defense','standard'):
    base=root/'editions'/edition
    files=sorted((base/'.claude/agents').glob('*.md'))
    agents={p.stem:parse(p) for p in files}; roles[edition]=agents
    check(len(agents)==16,f'{edition}: expected 16 agents')
    check(len(list((base/'workflows').glob('W*.md')))==7,f'{edition}: expected 7 workflow files')
    allowed={'claude-opus-5-5','claude-sonnet-5-5','claude-mythos-5-1'} if edition=='defense' else {'claude-opus-5','claude-sonnet-5'}
    check({a.get('model') for a in agents.values()}==allowed,f'{edition}: model set mismatch')
    for name,a in agents.items():
        check(a.get('name')==name,f'{edition}/{name}: name mismatch')
        check(a.get('effort') in {'medium','high','xhigh','max'},f'{edition}/{name}: invalid effort')
        t=a.get('tools','')
        if name=='security-manager':
            m=re.search(r'Agent\(([^)]*)\)',t)
            check(bool(m) and set(m.group(1).split(', '))==set(agents)-{name},f'{edition}: incomplete Agent allowlist')
            check(t.endswith('Read, Glob, Grep, Write, Edit'),f'{edition}: unexpected Manager tools')
        else: check(t=='Read, Glob, Grep',f'{edition}/{name}: worker not read-only')
        check(not any(k in t for k in ('Bash','WebFetch','WebSearch')),f'{edition}/{name}: unsafe tool list')
    s=json.loads((base/'.claude/settings.json').read_text(encoding='utf-8'))
    check(s.get('agent')=='security-manager',f'{edition}: Manager not default')
    check({'Bash','WebFetch','WebSearch'}<=set(s['permissions']['deny']),f'{edition}: deny list incomplete')
    for x in ['contracts/submission.md','contracts/phases.md','EFFORT.md','templates/submission-audit.md','templates/claim-matrix.md','templates/phase-ledger.md']:
        check((base/x).is_file(),f'{edition}: missing {x}')
    print(f'{edition}: {len(agents)} agents, {len(list((base/"workflows").glob("W*.md")))} workflows')
check(set(roles['defense'])==set(roles['standard']),'edition role parity failed')
for n in roles['defense']:
    for k in ('tools','effort'):
        check(roles['defense'][n].get(k)==roles['standard'].get(n,{}).get(k),f'{n}: edition {k} differs')
for folder in ('contracts','workflows','templates'):
    d=root/'editions'/'defense'/folder; s=root/'editions'/'standard'/folder
    check({p.name for p in d.glob('*.md')}=={p.name for p in s.glob('*.md')},f'{folder}: file parity failed')
    for p in d.glob('*.md'):
        check((s/p.name).exists() and p.read_bytes()==(s/p.name).read_bytes(),f'{folder}/{p.name}: policy parity failed')
if errors:
    print('\n'.join(errors)); sys.exit(1)
print('PASS: static structural checks only; no runtime or model validation.')
