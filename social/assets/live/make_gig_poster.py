from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter
import numpy as np
A='/home/user/Noble-Sin/social/assets/'
W,H=1080,1350
im=ImageOps.fit(Image.open(A+'nebo/reel_cover_bridge_alina_notext.jpg').convert('RGB'),(W,H),Image.LANCZOS,centering=(0.5,0.0))
a=np.asarray(im).astype(float)/255
lum=(a*[0.299,0.587,0.114]).sum(2,keepdims=True); a=lum+(a-lum)*0.55   # desaturate
yy=np.arange(H)[:,None,None]/H
dark=np.clip((yy-0.52)/0.3,0,1)*0.88 + np.clip((0.17-yy)/0.17,0,1)*0.75
a=a*(1-dark)+np.array([8,10,16])/255*dark
a+=np.random.default_rng(3).normal(0,0.015,(H,W,1))
im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
# logo: white mark from official file
lg=Image.open(A+'logo/noblesin_armygreen_vertical.png').convert('L')
m=lg.point(lambda v:255 if v>150 else 0); bb=m.getbbox(); m=lg.crop(bb).point(lambda v:min(255,max(0,(v-110)*2)))
s=520/m.width; m=m.resize((520,int(m.height*s)),Image.LANCZOS)
im.paste((240,236,228),((W-520)//2,36),m)
d=ImageDraw.Draw(im); F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def ct(t,y,n,fill=(240,236,228),tr=0):
    f=F(n); w=sum(d.textlength(c,font=f) for c in t)+tr*(len(t)-1); x=(W-w)/2
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+tr
ct('LIVE',880,40,(204,0,0),18)
ct('11.12.2026',935,118,tr=4)
ct('ZOOBAR',1075,86,tr=14)
ct('VIA GEN. ROBERTO BENCIVENGA 1 · ROMA',1195,30,(200,196,188),3)
im.save(A+'live/zoobar_11-12-2026_ig.jpg',quality=94)
