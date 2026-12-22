#!/usr/bin/env python3
"""Validate a findings JSON file, or the skill folder with --skill."""
import json, sys, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from contrast import ratio, hx
ROOT = pathlib.Path(__file__).resolve().parent.parent
SEV = ['Critical','Major','Minor','Suggestion']; CONF = ['High','Medium','Low']
TYPES = ['error','usability','accessibility','inconsistency','context-dependent','preference','improvement']
BASIS = ['visible','measured','estimated','judgment']
CONTRAST_SOURCES = ['W3C-CONTRAST','W3C-NONTEXT']
UNSEEN = r'(does not respond|on hover|when hovered|keyboard (users cannot|navigation fails)|screen reader (cannot|does not)|breaks on (mobile|small screens)|not responsive|fails to (load|submit)|عند المرور|لا يستجيب|قارئ الشاشة لا|غير متجاوب)'
FIELDS = ['basis','id','title','category','type','severity','confidence','location','observed','why','principle','impact','solution','steps','verification']
CRITERIA = {'graphic':['composition','typography','color','hierarchy','communication','consistency'],
            'uiux':['usability','visual','accessibility','navigation','consistency','interaction']}

def sources():
    return json.loads((ROOT/'references/sources.json').read_text())

def validate(d):
    e=[]; src=sources(); meta=d.get('meta',{})
    for k in ['title','design_type','purpose','audit_type','scope','assessment']:
        if not str(meta.get(k,'')).strip(): e.append(f'meta.{k} is missing')
    if meta.get('audit_type') not in CRITERIA: e.append('meta.audit_type must be graphic or uiux')
    for k,v in d.get('scores',{}).items():
        if k not in CRITERIA.get(meta.get('audit_type'),[]): e.append(f'unknown criterion {k}')
        r=v.get('rating')
        if r is not None and (type(r) not in (int,float) or not 0<=r<=5): e.append(f'{k}: rating must be 0-5 or null')
        if r is not None and not v.get('note'): e.append(f'{k}: rating needs an evidence note')
    if not isinstance(d.get('findings'),list): return e+['findings must be a list']
    seen=set()
    for f in d['findings']:
        i=f.get('id','?')
        for k in FIELDS:
            if not f.get(k): e.append(f'{i}: missing {k}')
        if i in seen: e.append(f'{i}: duplicate id')
        seen.add(i)
        if f.get('severity') not in SEV: e.append(f'{i}: bad severity')
        if f.get('confidence') not in CONF: e.append(f'{i}: bad confidence')
        if f.get('type') not in TYPES: e.append(f'{i}: bad type')
        if f.get('type') in ('preference','improvement') and f.get('severity')!='Suggestion': e.append(f'{i}: {f["type"]} must be Suggestion')
        if f.get('severity')=='Critical' and f.get('confidence')=='Low': e.append(f'{i}: Low confidence cannot be Critical')
        if f.get('source') is not None and f.get('source') not in src: e.append(f'{i}: source not in registry')
        if re.search(r'https?://',json.dumps(f)): e.append(f'{i}: put a source ID in "source", no free URLs')
        if f.get('basis') not in BASIS: e.append(f'{i}: basis must be one of {BASIS}')
        if re.search(UNSEEN,f"{f.get('observed','')} {f.get('impact','')}",re.I):
            e.append(f'{i}: claims behaviour a static image cannot show; move it to meta.requires_testing')
        m=f.get('measurement')
        if f.get('source') in CONTRAST_SOURCES and not m: e.append(f'{i}: contrast finding needs a measurement')
        if m:
            try:
                r=ratio(hx(m['fg']),hx(m['bg'])); need=3.0 if (m.get('large') or f.get('source')=='W3C-NONTEXT') else 4.5
                if abs(r-m['ratio'])>0.02: e.append(f'{i}: stated ratio {m["ratio"]} but colours give {r:.2f}')
                if r>=need: e.append(f'{i}: {r:.2f}:1 passes the {need}:1 threshold')
                want={'source':'measured','pixels':'estimated'}[m['method']]
                if f.get('basis')!=want: e.append(f'{i}: basis must be {want} for method {m["method"]}')
                if m['method']=='pixels':
                    if f.get('confidence')=='High': e.append(f'{i}: a pixel estimate cannot be High confidence')
                    if abs(r-need)<=need*0.15 and f.get('confidence')!='Low': e.append(f'{i}: borderline estimate must be Low confidence')
            except (KeyError,ValueError): e.append(f'{i}: measurement needs fg, bg, ratio, method (source or pixels)')
        elif f.get('basis') in ('measured','estimated'): e.append(f'{i}: basis {f.get("basis")} needs a measurement')
        if f.get('basis')=='judgment' and f.get('confidence')=='High': e.append(f'{i}: judgment alone cannot be High confidence')
        b=f.get('bbox')
        if b is not None and not (isinstance(b,list) and len(b)==4 and all(isinstance(n,(int,float)) and 0<=n<=1 for n in b)
                                  and b[2]>0 and b[3]>0 and b[0]+b[2]<=1.001 and b[1]+b[3]<=1.001):
            e.append(f'{i}: bbox must be 4 fractions inside the image')
    return e

def validate_skill(root=ROOT):
    e=[]; t=(root/'SKILL.md').read_text()
    m=re.match(r'^---\n(.*?)\n---\n',t,re.S)
    if not m: return ['SKILL.md has no frontmatter']
    fm=dict(l.split(': ',1) for l in m.group(1).splitlines() if ': ' in l)
    name=fm.get('name','')
    if not re.fullmatch(r'[a-z0-9-]{1,64}',name): e.append('bad name')
    if name!=root.name: e.append('folder name differs from name')
    d=fm.get('description','').strip('"')
    if not 0<len(d)<=200: e.append(f'description length {len(d)}, claude.ai limit is 200')
    try:
        import yaml; yaml.safe_load(m.group(1))
    except ImportError: pass
    except Exception as x: e.append(f'invalid YAML: {x}')
    if len(t.splitlines())>500: e.append('SKILL.md over 500 lines')
    for ref in re.findall(r'(?:scripts|templates|references)/[\w-]+\.(?:py|md|json)',t):
        if not (root/ref).exists(): e.append(f'missing {ref}')
    for p in root.rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts and p.stat().st_size==0: e.append(f'empty file {p.name}')
    return e

if __name__=='__main__':
    if len(sys.argv)!=2: sys.exit('usage: validate.py findings.json | --skill')
    errs = validate_skill() if sys.argv[1]=='--skill' else validate(json.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')))
    print('\n'.join(errs) if errs else 'OK'); sys.exit(1 if errs else 0)
