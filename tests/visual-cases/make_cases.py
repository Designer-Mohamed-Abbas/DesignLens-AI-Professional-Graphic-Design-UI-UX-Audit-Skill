"""Draws the 8 synthetic test designs."""
from PIL import Image, ImageDraw, ImageFont
import pathlib
HERE=pathlib.Path(__file__).parent
def F(s,b=False): return ImageFont.truetype('DejaVuSans-Bold.ttf' if b else 'DejaVuSans.ttf',s)
def new(bg='white',size=(800,800)):
    i=Image.new('RGB',size,bg); return i,ImageDraw.Draw(i)
def save(i,n): i.save(HERE/f'case{n}.png')
# 1 social ad, typography
i,d=new('#fff4e6'); d.text((40,60),'SUMMER SALE',font=ImageFont.truetype('FreeSerif.ttf',44),fill='#222')
d.text((300,130),'up to 50% off everything',font=ImageFont.truetype('DejaVuSansMono.ttf',40),fill='#222')
for k in range(4): d.text((40,300+k*22),'Visit any branch this week and enjoy our offers on all items in store and online today only',font=F(14),fill='#222')
d.text((520,720),'Shop now',font=F(15),fill='#222'); save(i,1)
# 2 poster, hierarchy
i,d=new('#e8e8e8')
for t,x,y in [('MUSIC NIGHT',30,40),('FRIDAY 8 PM',470,55),('CITY HALL',220,330),('FREE ENTRY',520,390),('LIVE BANDS',60,620),('BOOK TODAY',330,660)]:
    d.text((x,y),t,font=F(36,True),fill='#111')
save(i,2)
# 3 low contrast
i,d=new(); d.text((60,100),'Membership Plans',font=F(52,True),fill='#222'); d.text((60,220),'Cancel anytime. No hidden fees.',font=F(26),fill='#bbbbbb')
d.rounded_rectangle([60,400,420,490],14,fill='#ffd54a'); d.text((240,445),'JOIN NOW',font=F(32,True),fill='white',anchor='mm'); save(i,3)
# 4 mobile UI
i,d=new(size=(420,800)); d.text((24,40),'Delete account',font=F(26,True),fill='#111')
for y,t in [(130,'Enter email'),(210,'Enter password')]: d.rectangle([24,y,396,y+50],outline='#eeeeee',width=2); d.text((36,y+15),t,font=F(16),fill='#999')
d.text((24,290),'Error 0x80 occurred',font=F(15),fill='#d00')
d.rectangle([24,660,205,720],fill='#d32f2f'); d.text((114,690),'DELETE',font=F(18,True),fill='white',anchor='mm')
d.rectangle([215,660,396,720],fill='#d32f2f'); d.text((305,690),'KEEP',font=F(18,True),fill='white',anchor='mm')
d.text((388,20),'x',font=F(12),fill='#777'); save(i,4)
# 5 dashboard
i,d=new('#f5f6f8',(1000,600)); d.text((30,25),'Sales dashboard',font=F(28,True),fill='#111')
for (x,y,w,h,r,t,v) in [(30,90,280,150,4,'Revenue','$12,400'),(330,104,300,120,28,'orders','318'),(700,90,270,170,0,'CUSTOMERS:','1,204')]:
    d.rounded_rectangle([x,y,x+w,y+h],r,fill='white',outline='#d0d4da'); d.text((x+20,y+18),t,font=F(18),fill='#444'); d.text((x+20,y+55),v,font=F(34,True),fill='#111')
for x,c,t,rr in [(30,'#1e63d6','Export',4),(170,'#2e9e50','Add',24),(285,'#7b2fbf','refresh',0)]:
    d.rounded_rectangle([x,300,x+105,345],rr,fill=c); d.text((x+52,322),t,font=F(16),fill='white',anchor='mm')
save(i,5)
# 6 unconventional but valid
i,d=new('#101010'); d.text((-20,150),'LOUD',font=F(290,True),fill='#f4ff3a'); d.text((40,470),'ART FAIR',font=F(100,True),fill='white')
d.text((40,610),'12-14 MARCH  /  OLD DEPOT',font=F(34),fill='white'); save(i,6)
# 7 low resolution
i,d=new('#cfe0ff',(400,400)); d.text((60,120),'GRAND OPENING',font=F(30,True),fill='#123'); d.text((90,220),'details and address here',font=F(12),fill='#123')
i.resize((90,90)).resize((800,800),Image.BILINEAR).save(HERE/'case7.png')
# 8 no context
i,d=new(); d.ellipse([250,250,550,550],fill='#2a9d8f'); d.text((400,620),'NOVA',font=F(48,True),fill='#264653',anchor='mm'); save(i,8)

# revised versions for compare/recheck
i,d=new(); d.text((60,100),'Membership Plans',font=F(52,True),fill='#222'); d.text((60,220),'Cancel anytime. No hidden fees.',font=F(26),fill='#999999')
d.rounded_rectangle([60,400,420,490],14,fill='#ffd54a'); d.text((240,445),'JOIN NOW',font=F(32,True),fill='#222',anchor='mm'); i.save(HERE/'case3-fixed.png')
i,d=new(size=(420,800)); d.text((24,40),'Delete account',font=F(26,True),fill='#111')
for y,t in [(130,'Email'),(230,'Password')]: d.text((24,y-24),t,font=F(16),fill='#111'); d.rectangle([24,y,396,y+50],outline='#767676',width=2)
d.text((24,300),'Wrong password. Please try again.',font=F(15),fill='#b00020')
d.rectangle([24,600,396,660],outline='#333',width=2); d.text((210,630),'Keep my account',font=F(18,True),fill='#111',anchor='mm')
d.rectangle([24,700,396,760],fill='#b00020'); d.text((210,730),'Delete account',font=F(18,True),fill='white',anchor='mm')
d.text((380,14),'x',font=F(22),fill='#444'); i.save(HERE/'case4-fixed.png')
i,d=new('#e8e8e8'); d.text((60,120),'MUSIC NIGHT',font=F(80,True),fill='#111')
for k,t in enumerate(['Friday 8 PM','City Hall','Free entry, live bands']): d.text((60,320+k*56),t,font=F(36),fill='#111')
d.text((60,520),'Book today',font=F(44,True),fill='#111'); i.save(HERE/'case2-fixed.png')
