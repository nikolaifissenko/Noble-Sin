# Noble Sin, Zoobar 11/12/2026: simple IG feed poster (1080x1350) on the Nebo camo.
# Only the camo, the official logo and Cormorant Garamond. Time and price not set yet: add later.
from PIL import Image,ImageDraw,ImageFont
R='/home/user/Noble-Sin/';W,H=1080,1350;OFF=(232,228,220)
F=lambda s:ImageFont.truetype(R+'social/assets/nebo/fonts/CG.ttf',s)
src=Image.open(R+'social/assets/nebo/reel_cover_vertical_camo.jpg').convert('RGB')
# clean camo: top and bottom of the reel cover (no logo), cross-faded so there is no seam
top=src.crop((0,0,W,700)); bot=src.crop((0,1920-(H-560),W,1920))
bg=Image.new('RGB',(W,H)); bg.paste(bot,(0,560))
m=Image.new('L',(W,700),255); md=ImageDraw.Draw(m)
for y in range(560,700): md.line((0,y,W,y),fill=int(255*(700-y)/140))
bg.paste(top,(0,0),m)
d=ImageDraw.Draw(bg)
lg=Image.open(R+'social/assets/logo/noblesin_nebo_industrial_vertical.png').convert('L')
bb=lg.point(lambda v:255 if v>150 else 0).getbbox(); LM=lg.crop(bb).point(lambda v:min(255,max(0,(v-90)*2)))
# darken the camo slightly so the type reads in the feed
bg=Image.blend(bg,Image.new('RGB',(W,H),(0,0,0)),0.25); d=ImageDraw.Draw(bg)
lw=640; L=LM.resize((lw,int(LM.height*lw/LM.width)),Image.LANCZOS)
ly=200; bg.paste(Image.new('RGB',L.size,OFF),((W-lw)//2,ly),L)
def c(y,t,f,tr,sw=1):
    w=sum(d.textlength(ch,font=f) for ch in t)+tr*(len(t)-1); x=(W-w)/2
    for ch in t: d.text((x,y),ch,font=f,fill=OFF,stroke_width=sw,stroke_fill=OFF); x+=d.textlength(ch,font=f)+tr
y=ly+L.height+110
c(y,'LIVE',F(48),20)
c(y+95,'VENERDÌ 11 DICEMBRE',F(72),6,2)
c(y+185,'2026',F(56),10)
d.line((W/2-50,y+290,W/2+50,y+290),fill=OFF,width=3)
c(y+325,'ZOOBAR',F(124),14,2)
c(y+490,'VIA GEN. ROBERTO BENCIVENGA 1',F(40),4)
c(y+550,'MONTESACRO  ·  ROMA',F(40),6)
bg.save(R+'social/assets/live/zoobar_11-12-2026_ig_simple.jpg',quality=95)
