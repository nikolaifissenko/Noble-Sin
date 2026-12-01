# Noble Sin gig poster, no photo, editorial layout: Nebo camo texture, logo,
# Cormorant hero date, Inter tracked info, hairlines. 1080x1350.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, subprocess
R='/home/user/Noble-Sin/'; N=R+'social/assets/nebo/'; L=R+'social/assets/live/'
W,H=1080,1350; OW=(236,232,224); M=90
# clean Nebo texture: glow band (mirrored to centre it) + logo-free texture below
src=Image.open(N+'reel_cover_vertical_camo.jpg').convert('RGB')
bg=Image.new('RGB',(W,H)); bg.paste(src.crop((0,0,W,620)),(0,0)); bg.paste(src.crop((0,1100,W,1100+H-620)),(0,620))
g=np.asarray(bg).astype(float); g[:680]=(g[:680]+g[:680,::-1])/2
for y in range(560,680): g[y]=g[y]*0.6+g[y-1]*0.4
im=Image.fromarray(g.astype('uint8'))
txt=Image.new('L',(W,H),0); d=ImageDraw.Draw(txt)
CG=lambda n:ImageFont.truetype(N+'fonts/CG.ttf',n)
IN=lambda n,s='Medium':ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}',f'Inter:style={s}']).decode(),n)
def tw(t,f,tr): return sum(d.textlength(c,font=f) for c in t)+tr*(len(t)-1)
def tx(t,x,y,f,tr=0,fill=255,align='c'):
    w=tw(t,f,tr); x={'c':(W-w)/2,'l':x,'r':x-w}[align]
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+tr
hl=lambda y,x0=M,x1=W-M,v=120: d.line([(x0,y),(x1,y)],fill=v,width=1)
# top row
f=IN(20); tx('LIVE',M,M,f,7,230,'l'); tx('ROMA',W-M,M,f,7,230,'r'); hl(M+44)
# logo
lg=Image.open(R+'social/assets/logo/noblesin_nebo_industrial_vertical.png').convert('L')
bb=lg.point(lambda v:255 if v>150 else 0).getbbox(); m=lg.crop(bb).point(lambda v:min(255,max(0,(v-90)*2)))
lw=360; m=m.resize((lw,int(m.height*lw/m.width)),Image.LANCZOS); txt.paste(m,((W-lw)//2,250),m)
# hero date
tx('11.12',0,430,CG(250),4)
tx('2026',0,725,IN(20),14,200)
y=820; d.line([(W/2-70,y),(W/2+70,y)],fill=150,width=1); d.ellipse([W/2-3,y-3,W/2+3,y+3],fill=230)
tx('ZOOBAR',0,880,CG(84),22)
tx('VIA GEN. ROBERTO BENCIVENGA 1 — ROMA',0,1010,IN(19,'Regular'),5,190)
# bottom row
hl(H-M-44); f=IN(20); tx('ALTERNATIVE ROCK',M,H-M-22,f,7,230,'l'); tx('NEBO',W-M,H-M-22,f,7,230,'r')
im.paste((0,0,0),(0,0),txt.filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.5)))
im.paste(OW,(0,0),txt)
im.save(L+'zoobar_11-12-2026_ig_camo.jpg',quality=95)
