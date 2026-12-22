#!/usr/bin/env python3
"""WCAG contrast. Two hex colours give a MEASURED ratio; image regions give an ESTIMATE.

  contrast.py '#777' '#fff'
  contrast.py --image d.png --box x y w h
  contrast.py --image d.png --regions regions.json [--find-text]
regions.json: [{"label":"title","box":[x,y,w,h],"large":true}, {"label":"body","fg":"#666","bg":"#fff"}]
Boxes are fractions of the image.
"""
import sys, json, argparse

def lum(c):
    def ch(v):
        v/=255; return v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
    return 0.2126*ch(c[0])+0.7152*ch(c[1])+0.0722*ch(c[2])
def ratio(a,b):
    x,y=sorted([lum(a),lum(b)],reverse=True); return (x+0.05)/(y+0.05)
def hx(s):
    s=s.lstrip('#'); s=''.join(c*2 for c in s) if len(s)==3 else s
    return tuple(int(s[i:i+2],16) for i in (0,2,4))
def tohex(c): return '#%02x%02x%02x'%tuple(c)

def sample(im,box):
    """Return (fg, bg, reliable). bg is the commonest colour; fg is a strong-but-not-extreme text pixel."""
    W,H=im.size; x,y,w,h=box
    reg=im.crop((int(x*W),int(y*H),max(int(x*W)+1,int((x+w)*W)),max(int(y*H)+1,int((y+h)*H))))
    total=reg.width*reg.height
    cols=sorted(reg.getcolors(total),reverse=True); bg=cols[0][1]
    ink=sorted(((ratio(c,bg),n,c) for n,c in cols if ratio(c,bg)>1.05))
    inked=sum(n for _,n,_ in ink)
    if not inked: return bg,bg,False
    seen=0
    for r,n,c in ink:
        seen+=n
        if seen>=inked*0.9: break
    near=sum(n for n,k in cols if ratio(k,bg)<1.05)
    return c,bg,near/total>=0.4

def evaluate(fg,bg,large=False,method='source',reliable=True):
    r=ratio(fg,bg); need=3.0 if large else 4.5
    if method=='source': verdict='pass' if r>=need else 'fail'
    elif not reliable or r<1.15: verdict='inconclusive'  # r<1.15: probably no text in the box
    elif abs(r-need)<=need*0.15: verdict='borderline'
    else: verdict='pass' if r>=need else 'fail'
    return dict(fg=tohex(fg),bg=tohex(bg),ratio=round(r,2),required=need,method=method,
                kind='measured' if method=='source' else 'estimate',verdict=verdict)

def check_regions(image,regions):
    im=None
    if image:
        from PIL import Image
        im=Image.open(image).convert('RGB')
    out=[]
    for g in regions:
        if g.get('fg') and g.get('bg'):
            res=evaluate(hx(g['fg']),hx(g['bg']),g.get('large',False))
        else:
            fg,bg,ok=sample(im,g['box']); res=evaluate(fg,bg,g.get('large',False),'pixels',ok)
        out.append(dict(label=g.get('label',''),box=g.get('box'),**res))
    return out

def uncovered_text(image,regions):
    """OCR (optional, needs tesseract) to list text lines the region list misses. Not exhaustive."""
    import pytesseract
    from PIL import Image
    im=Image.open(image).convert('RGB'); W,H=im.size
    langs='eng+ara' if 'ara' in pytesseract.get_languages() else 'eng'
    d=pytesseract.image_to_data(im,lang=langs,output_type=pytesseract.Output.DICT)
    lines={}
    for i,t in enumerate(d['text']):
        if t.strip() and float(d['conf'][i])>=40:
            k=(d['block_num'][i],d['par_num'][i],d['line_num'][i]); x,y=d['left'][i],d['top'][i]
            b=lines.get(k,[x,y,x,y,[]])
            lines[k]=[min(b[0],x),min(b[1],y),max(b[2],x+d['width'][i]),max(b[3],y+d['height'][i]),b[4]+[t]]
    boxes=[g['box'] for g in regions if g.get('box')]
    miss=[]
    for x0,y0,x1,y1,words in lines.values():
        cx,cy=(x0+x1)/2/W,(y0+y1)/2/H
        if not any(b[0]<=cx<=b[0]+b[2] and b[1]<=cy<=b[1]+b[3] for b in boxes):
            miss.append(dict(text=' '.join(words),box=[round(x0/W,3),round(y0/H,3),round((x1-x0)/W,3),round((y1-y0)/H,3)]))
    return miss,langs

def main():
    a=argparse.ArgumentParser(); a.add_argument('colors',nargs='*'); a.add_argument('--image'); a.add_argument('--box',nargs=4,type=float)
    a.add_argument('--regions'); a.add_argument('--find-text',action='store_true'); a.add_argument('--large',action='store_true')
    n=a.parse_args()
    if n.regions:
        regions=json.load(open(n.regions,encoding='utf-8'))
        result={'checks':check_regions(n.image,regions)}
        if n.find_text:
            try:
                result['unchecked_text'],result['ocr_languages']=uncovered_text(n.image,regions)
            except Exception as x: result['ocr_unavailable']=str(x)
        print(json.dumps(result,indent=1,ensure_ascii=False)); return
    if n.image and n.box: res=check_regions(n.image,[dict(box=n.box,large=n.large)])[0]
    elif len(n.colors)==2: res=evaluate(*map(hx,n.colors),large=n.large)
    else: sys.exit(__doc__)
    print(f"{res['fg']} on {res['bg']}: {res['ratio']}:1 | need {res['required']} | {res['verdict'].upper()} | {res['kind'].upper()}")
if __name__=='__main__': main()
