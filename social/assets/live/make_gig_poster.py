# Noble Sin gig poster, 1080x1350 IG feed. Usage: python3 make_gig_poster.py
from PIL import Image, ImageOps, ImageDraw, ImageFont
import numpy as np
R='/home/user/Noble-Sin/'; L=R+'social/assets/live/'
W,H=1080,1350; PH=820; TOP=150                                   # photo height
BK,OW,RED=(10,10,10),(232,228,220),(204,0,0)
src=Image.open(R+'press/noblesin_nebo_press_landscape.jpg').convert('L')
im=ImageOps.fit(src,(W,PH),Image.LANCZOS,centering=(0.5,0.25))
a=np.asarray(im).astype(float)/255
a=np.clip((a-0.5)*1.45+0.55,0,1)**1.15                   # hard contrast mono
yy=np.arange(PH)[:,None]/PH; a=a*(1-np.clip((yy-0.72)/0.28,0,1))  # fade into black
a+=np.random.default_rng(5).normal(0,0.03,a.shape)       # grain
ph=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
im=Image.new('RGB',(W,H),BK)
sky=int(np.asarray(ph)[:30].mean()); im.paste(tuple(int(sky*c/255+(1-sky/255)*10) for c in OW),(0,0,W,TOP+40))
im.paste(Image.merge('RGB',[ph.point(lambda v,c=c:int(v*c/255+ (1-v/255)*10)) for c in OW]),(0,TOP))
# blend sky band into photo: grain + soft ramp
g=np.asarray(im).astype(float); band=g[TOP+40:TOP+41].mean(1,keepdims=True)
for y in range(0,TOP+120):
    t=0 if y<TOP else min(1,(y-TOP)/120); g[y]=g[y]*t+band[0]*(1-t)
g[:TOP+120]+=np.random.default_rng(9).normal(0,7.5,(TOP+120,W,1))
im=Image.fromarray(np.clip(g,0,255).astype('uint8'))
# logo lockup from official file, black on the burnt sky
lg=Image.open(R+'social/assets/logo/noblesin_armygreen_vertical.png').convert('L')
bb=lg.point(lambda v:255 if v>150 else 0).getbbox()
m=lg.crop(bb).point(lambda v:min(255,max(0,(v-110)*2))); lw=360
m=m.resize((lw,int(m.height*lw/m.width)),Image.LANCZOS)
im.paste(BK,((W-lw)//2,30),m)
d=ImageDraw.Draw(im)
def pf(n,w): f=ImageFont.truetype(L+'PlayfairDisplay.ttf',n); f.set_variation_by_axes([w]); return f
def F(name,n):
    import subprocess; p=subprocess.check_output(['fc-match','-f','%{file}',name]).decode(); return ImageFont.truetype(p,n)
def ct(t,y,f,fill,tr=0):
    w=sum(d.textlength(c,font=f) for c in t)+tr*(len(t)-1); x=(W-w)/2
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+tr
ct('11.12.26',860,pf(176,900),OW,-4)
d.rectangle([(W-120)//2,1090,(W+120)//2,1096],fill=RED)
ct('ZOOBAR',1112,pf(86,700),OW,6)
ct('VIA GEN. ROBERTO BENCIVENGA 1  —  ROMA',1236,F('Inter:style=Medium',26),OW,1)
ct('LIVE',1286,F('Inter:style=Bold',24),RED,8)
im.save(L+'zoobar_11-12-2026_ig.jpg',quality=94)
