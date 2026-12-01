# Noble Sin gig poster in the NEBO identity (dark damask bg, Cormorant light caps,
# white logo, thin divider with dot). 1080x1350 IG feed.
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter
import numpy as np
R='/home/user/Noble-Sin/'; N=R+'social/assets/nebo/'; L=R+'social/assets/live/'
W,H=1080,1350; OW=(232,228,220); DIM=(170,165,156)
# background: Nebo texture with top glow, logo area replaced by clean texture
src=Image.open(N+'reel_cover_vertical_camo.jpg').convert('RGB')
bg=Image.new('RGB',(W,H)); bg.paste(src.crop((0,0,W,620)),(0,0))
bg.paste(src.crop((0,1100,W,1100+H-620)),(0,620))
g=np.asarray(bg).astype(float); g[:680]=(g[:680]+g[:680,::-1])/2; seam=np.arange(560,680)  # soften seam
for i,y in enumerate(seam): g[y]=g[y]*0.6+g[y-1]*0.4
bg=Image.fromarray(g.astype('uint8'))
d=ImageDraw.Draw(bg)
CG=lambda n:ImageFont.truetype(N+'fonts/CG.ttf',n)
def ct(t,y,f,fill=OW,tr=0):
    w=sum(d.textlength(c,font=f) for c in t)+tr*(len(t)-1); x=(W-w)/2
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+tr
ct('LIVE',70,CG(96),tr=22)
# framed photo, natural colour like the Nebo out-now cover
ph=ImageOps.fit(Image.open(R+'releases/nebo/artwork/NEBO_cover_HD_3000.jpg').convert('RGB'),(620,620),Image.LANCZOS)
x0=(W-620)//2; y0=215; bg.paste(ph,(x0,y0)); d.rectangle([x0-1,y0-1,x0+620,y0+620],outline=(90,86,80))
# logo (white mark from official file)
lg=Image.open(R+'social/assets/logo/noblesin_nebo_industrial_vertical.png').convert('L')
bb=lg.point(lambda v:255 if v>150 else 0).getbbox(); m=lg.crop(bb).point(lambda v:min(255,max(0,(v-90)*2)))
lw=300; m=m.resize((lw,int(m.height*lw/m.width)),Image.LANCZOS); bg.paste(OW,((W-lw)//2,872),m)
yd=872+m.height+40
ct('ZOOBAR',yd,CG(52),tr=16)
yl=yd+86; d.line([(W/2-200,yl),(W/2+200,yl)],fill=DIM,width=1); d.ellipse([W/2-4,yl-4,W/2+4,yl+4],fill=OW)
ct('11 · 12 · 2026',yl+28,CG(40),tr=8)
ct('VIA GEN. ROBERTO BENCIVENGA 1 · ROMA',yl+92,CG(24),DIM,5)
bg.save(L+'zoobar_11-12-2026_ig.jpg',quality=94)
