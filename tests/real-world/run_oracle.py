"""Render third-party CSS pages, use axe-core as an independent contrast oracle,
and compare the pixel estimator with it.  usage: run_oracle.py /path/to/axe.min.js"""
import sys, json, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
HERE=pathlib.Path(__file__).parent; sys.path.insert(0,str(HERE.parent.parent/'scripts'))
from contrast import sample, evaluate
rows=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':700,'height':640})
    for name in ['todomvc','bootstrap-en','bootstrap-ar']:
        pg.goto((HERE/f'{name}.html').resolve().as_uri()); shot=HERE/f'{name}.png'; pg.screenshot(path=str(shot))
        pg.add_script_tag(path=sys.argv[1])
        res=pg.evaluate("async()=>await axe.run(document,{runOnly:{type:'rule',values:['color-contrast']}})")
        W,H=Image.open(shot).size; im=Image.open(shot).convert('RGB')
        for status in ['violations','passes','incomplete']:
            for rule in res[status]:
                for node in rule['nodes']:
                    d=(node['any'] or [{}])[0].get('data') or {}
                    box=pg.evaluate("""s=>{const e=document.querySelector(s);if(!e)return null;const g=document.createRange();g.selectNodeContents(e);let r=g.getBoundingClientRect();if(!r.width)r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}""",node['target'][-1])
                    if not box or box[2]<2 or box[1]+box[3]>H: continue
                    fg,bg,ok=sample(im,[box[0]/W,box[1]/H,box[2]/W,box[3]/H])
                    large=d.get('expectedContrastRatio','4.5:1').startswith('3')
                    est=evaluate(fg,bg,large,'pixels',ok)
                    rows.append(dict(page=name,target=node['target'][-1],axe=status,axe_ratio=d.get('contrastRatio'),estimate=est['ratio'],verdict=est['verdict']))
    # axe returned no result for most Arabic nodes. The RTL page uses the same classes,
    # so the ratios axe gave for the English page serve as ground truth.
    pg.goto((HERE/'bootstrap-ar.html').resolve().as_uri()); im=Image.open(HERE/'bootstrap-ar.png').convert('RGB'); W,H=im.size
    en={r['target']:r['axe_ratio'] for r in rows if r['page']=='bootstrap-en'}
    for sel,key in [('.text-black-50','.text-black-50'),('.text-warning','.text-warning'),('.text-info','.text-info'),('.btn-info','.btn-info'),('.btn-light','.btn-light'),('.btn-primary','.btn-primary'),('.btn-success','.btn-success')]:
        x,y,w,h=pg.evaluate("s=>{const g=document.createRange();g.selectNodeContents(document.querySelector(s));const r=g.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}",sel)
        fg,bg,ok=sample(im,[x/W,y/H,w/W,h/H]); est=evaluate(fg,bg,False,'pixels',ok)
        rows.append(dict(page='bootstrap-ar',target=sel,axe='same-css-as-en',axe_ratio=en.get(key),estimate=est['ratio'],verdict=est['verdict'],box=[round(x/W,3),round(y/H,3),round(w/W,3),round(h/H,3)]))
    b.close()
(HERE/'oracle-results.json').write_text(json.dumps(rows,indent=1))
