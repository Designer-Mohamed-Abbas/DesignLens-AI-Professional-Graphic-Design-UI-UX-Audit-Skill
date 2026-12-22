#!/usr/bin/env python3
"""Draw numbered severity markers on a copy of the design. The original is never changed."""
import sys, json, math, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps
# colour plus letter, so severity does not depend on colour alone
STYLE={'Critical':('#B00020','C'),'Major':('#A34700','M'),'Minor':('#1F4FBF','m'),'Suggestion':('#2E6B30','S')}

def layout(boxes,W,H,r):
    """boxes: pixel rects. Returns one marker centre per box: in bounds, not overlapping, preferably off all boxes."""
    placed=[]
    def free(c): return r<=c[0]<=W-r and r<=c[1]<=H-r and all(math.dist(c,p)>2*r+1 for p in placed)
    def covered(c): return sum(x0-r<c[0]<x1+r and y0-r<c[1]<y1+r for x0,y0,x1,y1 in boxes)
    for x0,y0,x1,y1 in boxes:
        cands=[(x0-r,y0),(x1+r,y0),(x0-r,y1),(x1+r,y1),(x0,y0-r),(x1,y0-r),(x0,y1+r),(x1,y1+r),(x0,y0)]
        for k in range(1,40):  # rings around the corner if everything near is taken
            cands+=[(x0+k*r*math.cos(a/8*math.tau),y0+k*r*math.sin(a/8*math.tau)) for a in range(8)]
        good=[c for c in cands[:9] if free(c)]
        if good: c=min(good,key=covered)
        else: c=next((c for c in cands if free(c)),None)
        if c is None:  # image too crowded: scan a grid
            c=next(((gx,gy) for gy in range(r,H-r+1,max(1,r)) for gx in range(r,W-r+1,max(1,r)) if free((gx,gy))),None)
        if c is None: raise ValueError('image too small for this many markers')
        placed.append(c)
    return placed

def annotate(src,data,out):
    out=pathlib.Path(out)
    if pathlib.Path(src).resolve()==out.resolve(): raise ValueError('output must differ from the original')
    if out.suffix.lower()!='.png': raise ValueError('output must be .png (lossless)')
    raw=Image.open(src); icc=raw.info.get('icc_profile')
    im=ImageOps.exif_transpose(raw)
    alpha='A' in im.getbands() or 'transparency' in im.info
    im=im.convert('RGBA' if alpha else 'RGB'); W,H=im.size; d=ImageDraw.Draw(im)
    r=max(8,round(min(W,H)*0.022)); lw=max(2,r//6)
    try: font=ImageFont.truetype('DejaVuSans-Bold.ttf',int(r*.95))
    except OSError: font=ImageFont.load_default()
    items=[f for f in data['findings'] if f.get('bbox')]
    boxes=[(b[0]*W,b[1]*H,min((b[0]+b[2])*W,W-1),min((b[1]+b[3])*H,H-1)) for b in (f['bbox'] for f in items)]
    centres=layout(boxes,W,H,r)
    for f,box in zip(items,boxes): d.rectangle(box,outline=STYLE[f['severity']][0],width=lw)
    for f,box,(cx,cy) in zip(items,boxes,centres):
        col,letter=STYLE[f['severity']]
        nx,ny=min(max(cx,box[0]),box[2]),min(max(cy,box[1]),box[3])
        if math.dist((cx,cy),(nx,ny))>1.6*r: d.line([(cx,cy),(nx,ny)],fill=col,width=lw)  # leader line
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=col,outline='white',width=lw)
        d.text((cx,cy),(f['id'].split('-')[-1].lstrip('0') or '0')+letter,fill='white',font=font,anchor='mm')
    im.save(out,'PNG',**({'icc_profile':icc} if icc else {}))
    return [f['id'] for f in items]

if __name__=='__main__':
    if len(sys.argv)!=4: sys.exit('usage: annotate_design.py design.png findings.json annotated.png')
    ids=annotate(sys.argv[1],json.loads(pathlib.Path(sys.argv[2]).read_text(encoding='utf-8')),sys.argv[3])
    print('marked',', '.join(ids) or 'nothing (no locations)')
