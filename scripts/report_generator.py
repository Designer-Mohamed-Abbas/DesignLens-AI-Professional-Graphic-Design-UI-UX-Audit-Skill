#!/usr/bin/env python3
"""findings.json -> Markdown, HTML, PDF report (English or Arabic labels)."""
import argparse, os, json, html, base64, pathlib, sys, mimetypes
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from validate import validate, sources, SEV, CRITERIA

AR = {'Executive summary':'الملخص التنفيذي','Design type':'نوع التصميم','Purpose':'الهدف','Scope':'نطاق التحليل','Assumptions':'الافتراضات',
'Overall assessment':'التقييم العام','Priority issues':'أهم المشاكل','Recommendations':'توصيات عامة','Evaluation':'التقييم','Score':'الدرجة',
'No numeric score: fewer than 4 criteria could be rated.':'لا توجد درجة رقمية: أقل من 4 معايير أمكن تقييمها.',
'Method: equal-weight average of rated criteria (0-5), scaled to 100. A judgment aid, not a scientific measurement.':'الطريقة: متوسط متساوي الأوزان للمعايير المقيمة (0-5) محولا إلى 100. أداة مساعدة للحكم وليست قياسا علميا.',
'Issue statistics':'إحصاء المشاكل','Detailed findings':'تفاصيل المشاكل','Category':'الفئة','Type':'النوع','Severity':'الخطورة','Confidence':'الثقة','Location':'المكان',
'Observed problem':'المشكلة الملاحظة','Why it matters':'لماذا تهم','Principle':'المبدأ','Impact':'التأثير','Solution':'الحل','Steps':'خطوات التنفيذ','Reference':'المرجع','Verification':'طريقة التحقق',
'Professional judgment, no external source':'تقدير مهني بدون مرجع خارجي','Roadmap':'خطة التحسين','Requires testing':'يحتاج اختبارا','Annotated design':'التصميم بعد التعليم',
'Priority 1: Critical fixes':'أولوية 1: إصلاحات حرجة','Priority 2: Major improvements':'أولوية 2: تحسينات رئيسية','Priority 3: Minor refinements':'أولوية 3: لمسات صغيرة','Priority 4: Optional enhancements':'أولوية 4: اقتراحات اختيارية',
'Basis':'أساس الحكم','visible':'ملاحظة بصرية','measured':'قياس من ألوان المصدر','estimated':'تقدير من البكسل','judgment':'تقدير مهني','usability':'قابلية الاستخدام','visual':'التصميم البصري','accessibility':'إمكانية الوصول','navigation':'التنقل','consistency':'الاتساق','interaction':'التفاعل','composition':'التكوين','typography':'الخطوط','color':'اللون','hierarchy':'التسلسل البصري','communication':'وضوح الرسالة','not rated':'غير مقيم',
'error':'خطأ','inconsistency':'عدم اتساق','context-dependent':'يعتمد على السياق','preference':'تفضيل','improvement':'تحسين','Critical':'حرج','Major':'رئيسي','Minor':'بسيط','Suggestion':'اقتراح','High':'عالية','Medium':'متوسطة','Low':'منخفضة','None':'لا يوجد'}
ROAD = [('Priority 1: Critical fixes','Blocks the main purpose, so it goes first.'),('Priority 2: Major improvements','Clear harm to quality or use.'),
        ('Priority 3: Minor refinements','Polish once the above is done.'),('Priority 4: Optional enhancements','Creative options, not errors.')]

def score(d):
    r=[v['rating'] for v in d.get('scores',{}).values() if v.get('rating') is not None]
    return round(sum(r)/len(r)*20) if len(r)>=4 else None

def markdown(d):
    meta=d['meta']; src=sources(); ar=meta.get('language')=='ar'
    t=lambda s: AR.get(s,s) if ar else s
    clean=lambda s: str(s).replace('\n',' ').replace('|','/')
    fs=sorted(d['findings'],key=lambda f:(SEV.index(f['severity']),f['id']))
    o=[f'# DesignLens AI: {meta["title"]}','',f'## {t("Executive summary")}','']
    for k,l in [('design_type','Design type'),('purpose','Purpose'),('scope','Scope'),('assessment','Overall assessment')]:
        o.append(f'- **{t(l)}:** {clean(meta[k])}')
    if meta.get('assumptions'): o.append(f'- **{t("Assumptions")}:** '+'; '.join(meta['assumptions']))
    o+=['',f'### {t("Priority issues")}','']+([f'- {f["id"]}: {f["title"]} ({t(f["severity"])})' for f in fs[:3]] or [f'- {t("None")}'])
    if meta.get('recommendations'): o+=['',f'### {t("Recommendations")}','']+[f'- {x}' for x in meta['recommendations']]
    s=score(d)
    o+=['',f'## {t("Evaluation")}','',f'**{t("Score")}: {s}/100**' if s is not None else t('No numeric score: fewer than 4 criteria could be rated.'),'']
    for k in CRITERIA[meta['audit_type']]:
        v=d.get('scores',{}).get(k,{}); r=v.get('rating')
        o.append(f'- {t(k)}: {t("not rated") if r is None else str(r)+"/5"}. {v.get("note","")}')
    o+=['',t('Method: equal-weight average of rated criteria (0-5), scaled to 100. A judgment aid, not a scientific measurement.'),'',f'## {t("Issue statistics")}','']
    o+=[f'- {t(x)}: {sum(f["severity"]==x for f in fs)}' for x in SEV]
    o+=['',f'## {t("Detailed findings")}','']
    for f in fs:
        o+=[f'### {f["id"]}: {f["title"]}','']
        for k,l in [('category','Category'),('type','Type'),('severity','Severity'),('confidence','Confidence'),('location','Location'),('observed','Observed problem'),('why','Why it matters'),('principle','Principle'),('impact','Impact'),('solution','Solution')]:
            v=t(f[k]) if k in ('severity','confidence','type') else f[k]
            o.append(f'- **{t(l)}:** {clean(v)}')
        o.append(f'- **{t("Steps")}:** '+' '.join(f'({n}) {clean(x)}' for n,x in enumerate(f['steps'],1)))
        m=f.get('measurement')
        basis=t(f['basis'])
        if m: basis+=f": {m['fg']} / {m['bg']} = {m['ratio']}:1"
        o.append(f'- **{t("Basis")}:** {basis}')
        sid=f.get('source')
        ref=f'[{src[sid]["title"]}]({src[sid]["url"]})' if sid else t('Professional judgment, no external source')
        o+=[f'- **{t("Reference")}:** {ref}',f'- **{t("Verification")}:** {clean(f["verification"])}','']
    o+=[f'## {t("Roadmap")}','']
    for sev,(head,why) in zip(SEV,ROAD):
        items=[f for f in fs if f['severity']==sev]
        if items:
            o+=[f'### {t(head)}','']+([] if ar else [why,''])+[f'- {f["id"]}: {clean(f["solution"])}' for f in items]+['']
    if meta.get('requires_testing'): o+=[f'## {t("Requires testing")}','']+[f'- {x}' for x in meta['requires_testing']]+['']
    return '\n'.join(o)

def to_html(d,md,image=None):
    import re
    def isolate(s):
        """Wrap Latin runs (ids, hex codes, ratios) so punctuation stays on the Arabic side.
        Only text between tags is touched, and a run never ends in punctuation."""
        run=r'(?<![&\w#])#?[A-Za-z0-9](?:[A-Za-z0-9#./:_-]*[A-Za-z0-9])?(?: #?[A-Za-z0-9](?:[A-Za-z0-9#./:_-]*[A-Za-z0-9])?)*'
        parts=re.split(r'(<a [^>]*>.*?</a>|<[^>]+>|&[#\w]+;)',s)
        return ''.join((f'<bdi dir="ltr">{x}</bdi>' if x.startswith('<a ') else x) if i%2 else re.sub(run,lambda m:f'<bdi dir="ltr">{m.group(0)}</bdi>',x) for i,x in enumerate(parts))
    def inline(s):
        s=html.escape(s)
        s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
        s=re.sub(r'\[([^\]]+)\]\((https://[^)\s]+)\)',r'<a href="\2">\1</a>',s)
        return isolate(s) if d['meta'].get('language')=='ar' else s
    out=[]; lst=False
    for line in md.split('\n'):
        if line.startswith('- '):
            if not lst: out.append('<ul>'); lst=True
            out.append(f'<li>{inline(line[2:])}</li>'); continue
        if lst: out.append('</ul>'); lst=False
        n=len(line)-len(line.lstrip('#'))
        if n: out.append(f'<h{n}>{inline(line[n:].strip())}</h{n}>')
        elif line: out.append(f'<p>{inline(line)}</p>')
    if lst: out.append('</ul>')
    ar=d['meta'].get('language')=='ar'
    if image:
        p=pathlib.Path(image)
        uri=f'data:{mimetypes.guess_type(p.name)[0]};base64,'+base64.b64encode(p.read_bytes()).decode()
        out.insert(1,f'<img alt="{AR["Annotated design"] if ar else "Annotated design"}" src="{uri}">')
    css='body{font-family:system-ui,"DejaVu Sans",sans-serif;max-width:820px;margin:auto;padding:24px;line-height:1.6;color:#17202a;background:#fff}img{max-width:100%;max-height:700px}h1{border-bottom:4px solid #2457d6}h3{margin-top:28px;break-after:avoid}a{color:#2457d6;overflow-wrap:anywhere}'
    return f'<!doctype html><html lang="{"ar" if ar else "en"}" dir="{"rtl" if ar else "ltr"}"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>DesignLens AI report</title><style>{css}</style><body>{"".join(out)}</body></html>'

HINT = """PDF export needs Playwright and Chromium:
  pip install -r requirements.txt
  python -m playwright install chromium        (Linux, missing libraries: add --with-deps)
Or point DESIGNLENS_CHROMIUM at an installed Chrome or Chromium executable.
HTML and Markdown reports do not need either. See docs/INSTALL.md."""

class PdfUnavailable(RuntimeError): pass

def _launch(p):
    exe=os.environ.get('DESIGNLENS_CHROMIUM')
    return p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()

def check_pdf():
    """Return None if PDF export can start a browser, else a readable reason."""
    try: from playwright.sync_api import sync_playwright
    except ImportError: return 'The playwright package is not installed.\n'+HINT
    try:
        with sync_playwright() as p: _launch(p).close()
    except Exception as x:
        return f'Chromium could not start: {str(x).strip().splitlines()[0]}\n'+HINT

def to_pdf(page,path):
    """Chromium via Playwright: shapes Arabic correctly."""
    reason=check_pdf()
    if reason: raise PdfUnavailable(reason)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=_launch(p); pg=b.new_page(); pg.set_content(page,wait_until='load')
        pg.pdf(path=str(path),format='A4',print_background=True,margin=dict(top='14mm',bottom='14mm',left='12mm',right='12mm')); b.close()

def main():
    if '--check' in sys.argv:
        reason=check_pdf(); print(reason or 'PDF export ready'); sys.exit(1 if reason else 0)
    a=argparse.ArgumentParser(); a.add_argument('findings'); a.add_argument('--out',default='report'); a.add_argument('--formats',nargs='+',default=['md','html'],choices=['md','html','pdf']); a.add_argument('--image')
    n=a.parse_args(); d=json.loads(pathlib.Path(n.findings).read_text(encoding='utf-8'))
    errs=validate(d)
    if errs: sys.exit('Invalid findings:\n'+'\n'.join(errs))
    md=markdown(d); page=to_html(d,md,n.image); failed=False
    for f in n.formats:
        p=pathlib.Path(f'{n.out}.{f}')
        try:
            if f=='pdf': to_pdf(page,p)
            else: p.write_text(md if f=='md' else page,encoding='utf-8')
            print('wrote',p)
        except Exception as x:
            failed=True; print(f'{f} not produced: {x}',file=sys.stderr)
            if f=='pdf':
                alt=pathlib.Path(f'{n.out}.html'); alt.write_text(page,encoding='utf-8'); print('kept HTML fallback:',alt,file=sys.stderr)
    sys.exit(1 if failed else 0)
if __name__=='__main__': main()
