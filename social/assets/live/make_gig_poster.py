# Noble Sin gig poster, NEBO identity: full-bleed gazometro photo, Nebo grade
# (as make_reel_cover.py), dark sky gradient, Cormorant light caps, white logo. 1080x1350.
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter
import numpy as np
R='/home/user/Noble-Sin/'; N=R+'social/assets/nebo/'; L=R+'social/assets/live/'
W,H=1080,1350; OW=(240,236,228)
src=R+'press/photos/gazometro_2026-09-13/img_5870.jpg'  # photo: Leonardo Gentili
im=ImageOps.fit(Image.open(src).convert('RGB'),(W,H),Image.LANCZOS,centering=(0.5,0.0))
a=np.asarray(im).astype(float)/255
lum=(a*[0.299,0.587,0.114]).sum(2,keepdims=True); a=lum+(a-lum)*1.15
a=np.clip((a-0.5)*1.25+0.55,0,1); a+=(1-lum)**2*np.array([-0.01,0,0.02])+lum**2*np.array([0.02,0.008,-0.012])
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2); a*=(1-0.15*np.clip(r-0.7,0,1))[...,None]
a+=np.random.default_rng(7).normal(0,0.012,(H,W,1))
im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'))
ov=Image.new('L',(W,H),0); d=ImageDraw.Draw(ov)
for y in range(H):
    v=150*min(1,max(0,(640-y)/360)) + 170*min(1,max(0,(y-1200)/110))
    d.line([(0,y),(W,y)],fill=int(min(v,215)))
im.paste((8,10,16),(0,0),ov)
sp=Image.new('L',(W,H),0); ImageDraw.Draw(sp).ellipse([140,330,940,700],fill=120); im.paste((8,10,16),(0,0),sp.filter(ImageFilter.GaussianBlur(70)))
txt=Image.new('L',(W,H),0); dt=ImageDraw.Draw(txt)
CG=lambda n:ImageFont.truetype(N+'fonts/CG.ttf',n)
def ct(t,y,f,tr=0,fill=255,sw=0):
    w=sum(dt.textlength(c,font=f) for c in t)+tr*(len(t)-1); x=(W-w)/2
    for c in t: dt.text((x,y),c,font=f,fill=fill,stroke_width=sw,stroke_fill=fill); x+=dt.textlength(c,font=f)+tr
lg=Image.open(R+'social/assets/logo/noblesin_nebo_industrial_vertical.png').convert('L')
bb=lg.point(lambda v:255 if v>150 else 0).getbbox(); m=lg.crop(bb).point(lambda v:min(255,max(0,(v-90)*2)))
lw=420; m=m.resize((lw,int(m.height*lw/m.width)),Image.LANCZOS); txt.paste(m,((W-lw)//2,70),m)
y=70+m.height+50
ct('LIVE',y,CG(44),24); y+=80
ct('ZOOBAR',y,CG(132),10,sw=2); y+=170
dt.line([(W/2-190,y),(W/2+190,y)],fill=180,width=2); dt.ellipse([W/2-5,y-5,W/2+5,y+5],fill=255); y+=30
ct('11 · 12 · 2026',y,CG(64),10,sw=2)
ct('VIA GEN. ROBERTO BENCIVENGA 1 · ROMA',1282,CG(26),5,215)
im.paste((0,0,0),(0,0),txt.filter(ImageFilter.GaussianBlur(9)).point(lambda v:min(255,int(v*1.4))))
im.paste(OW,(0,0),txt)
im.save(L+'zoobar_11-12-2026_ig.jpg',quality=94)
