# Noble Sin gig poster, no photo, editorial left-aligned layout on the Nebo camo texture.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, subprocess
R='/home/user/Noble-Sin/'; N=R+'social/assets/nebo/'; L=R+'social/assets/live/'
W,H=1080,1350; OW=(236,232,224); M=96
src=Image.open(N+'reel_cover_vertical_camo.jpg').convert('RGB')
bg=Image.new('RGB',(W,H)); bg.paste(src.crop((0,0,W,620)),(0,0)); bg.paste(src.crop((0,1100,W,1100+H-620)),(0,620))
g=np.asarray(bg).astype(float); g[:680]=(g[:680]+g[:680,::-1])/2
for y in range(560,680): g[y]=g[y]*0.6+g[y-1]*0.4
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W*0.3)/W)**2+((yy-H*0.35)/H)**2)
g*=(0.92-0.35*np.clip(r-0.25,0,1))[...,None]                       # soft off-centre vignette
im=Image.fromarray(np.clip(g,0,255).astype('uint8'))
txt=Image.new('L',(W,H),0); d=ImageDraw.Draw(txt)
CG=lambda n:ImageFont.truetype(N+'fonts/CG.ttf',n)
IN=lambda n,s='Medium':ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}',f'Inter:style={s}']).decode(),n)
def tw(t,f,tr): return sum(d.textlength(c,font=f) for c in t)+tr*(len(t)-1)
def tx(t,x,y,f,tr=0,fill=255,right=False):
    if right: x-=tw(t,f,tr)
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+tr
# masthead: logo left, LIVE right
lg=Image.open(R+'social/assets/logo/noblesin_nebo_industrial_vertical.png').convert('L')
bb=lg.point(lambda v:255 if v>150 else 0).getbbox(); m=lg.crop(bb).point(lambda v:min(255,max(0,(v-90)*2)))
lw=250; m=m.resize((lw,int(m.height*lw/m.width)),Image.LANCZOS); txt.paste(m,(M,M),m)
tx('LIVE',W-M,M+m.height//2-12,IN(20),8,230,True)
# hero date, stacked
f=CG(400); b=d.textbbox((0,0),'11',font=f); ox=M-b[0]
tx('11',ox,230,f,-6); tx('12',ox,520,f,-6)
c=560; tx('DICEMBRE',c,792,IN(20),8,230); tx('2026',c,828,IN(20),8,170)
# venue block
d.line([(M,1040),(W-M,1040)],fill=110,width=1)
tx('ZOOBAR',M-4,1070,CG(92),16)
tx('VIA GEN. ROBERTO BENCIVENGA 1',M,1200,IN(19,'Regular'),4,190)
tx('ROMA',W-M,1200,IN(19,'Regular'),6,190,True)
im.paste((0,0,0),(0,0),txt.filter(ImageFilter.GaussianBlur(12)).point(lambda v:int(v*0.45)))
im.paste(OW,(0,0),txt)
im.save(L+'zoobar_11-12-2026_ig_camo.jpg',quality=95)
