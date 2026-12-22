#!/usr/bin/env python3
"""Workflow reports.
  compare.py recheck old.json new.json --out recheck.md
     new.json must list every old finding in meta.recheck: [{"id","status","evidence"}]
  compare.py compare a.json b.json --out comparison.md
The script checks completeness and formats results. Judgments come from the auditor."""
import sys, json, argparse, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from validate import validate, CRITERIA, SEV
from report_generator import score
STATUS=['Fixed','Partly','Not fixed','Cannot verify']
cell=lambda s: str(s).replace('|','/').replace('\n',' ')

def load(p):
    d=json.loads(pathlib.Path(p).read_text(encoding='utf-8')); e=validate(d)
    if e: raise ValueError(f'{p}: '+'; '.join(e))
    return d

def recheck(old,new):
    rows=new['meta'].get('recheck',[]); by={r['id']:r for r in rows}; ids=[f['id'] for f in old['findings']]
    missing=[i for i in ids if i not in by]; unknown=[i for i in by if i not in ids]
    if missing or unknown or len(by)!=len(rows): raise ValueError(f'recheck list wrong: missing {missing}, unknown {unknown}')
    reused=[f['id'] for f in new['findings'] if f['id'] in ids and by[f['id']]['status']=='Fixed']
    if reused: raise ValueError(f'marked Fixed but still reported: {reused}')
    open_ids={f['id'] for f in new['findings']}
    o=['# Recheck','','| ID | Issue | Status | Evidence |','|---|---|---|---|']
    for f in old['findings']:
        r=by[f['id']]
        if r['status'] not in STATUS or not r.get('evidence'): raise ValueError(f'{f["id"]}: needs a valid status and evidence')
        o.append(f'| {f["id"]} | {cell(f["title"])} | {r["status"]} | {cell(r["evidence"])} |')
    fresh=[f for f in new['findings'] if f['id'] not in ids]
    o+=['','## New issues','']+([f'- {f["id"]} ({f["severity"]}): {f["title"]}' for f in fresh] or ['- None found'])
    o+=['',f'Still listed from before: {", ".join(sorted(open_ids&set(ids))) or "none"}']
    return '\n'.join(o)+'\n'

def compare(a,b):
    kind=a['meta']['audit_type']
    if kind!=b['meta']['audit_type']: raise ValueError('compare needs the same audit_type')
    o=['# Comparison','',f'A: {a["meta"]["title"]}. B: {b["meta"]["title"]}.','']
    if a['meta']['purpose']!=b['meta']['purpose']: o+=['Stated purposes differ, so the comparison is limited.','']
    o+=['| Criterion | A | B |','|---|---|---|']
    val=lambda d,k: d.get('scores',{}).get(k,{}).get('rating')
    for k in CRITERIA[kind]:
        o.append(f'| {k} | {"N/A" if val(a,k) is None else val(a,k)} | {"N/A" if val(b,k) is None else val(b,k)} |')
    for s in SEV: o.append(f'| {s} findings | {sum(f["severity"]==s for f in a["findings"])} | {sum(f["severity"]==s for f in b["findings"])} |')
    both=score(a) is not None and score(b) is not None and all((val(a,k) is None)==(val(b,k) is None) for k in CRITERIA[kind])
    o+=['',f'Scores: A {score(a)}, B {score(b)}.' if both else 'Overall scores are not compared: the rated criteria differ or are too few.','']
    for n,d in (('A',a),('B',b)):
        o+=[f'## Open issues in {n}','']+([f'- {f["id"]} ({f["severity"]}): {f["title"]}' for f in d['findings']] or ['- None found'])+['']
    return '\n'.join(o)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('mode',choices=['recheck','compare']); p.add_argument('first'); p.add_argument('second'); p.add_argument('--out',required=True)
    n=p.parse_args()
    try: text=(recheck if n.mode=='recheck' else compare)(load(n.first),load(n.second))
    except ValueError as x: sys.exit(str(x))
    pathlib.Path(n.out).write_text(text,encoding='utf-8'); print('wrote',n.out)
