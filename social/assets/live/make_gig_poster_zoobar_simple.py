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
lw=620; L=LM.resize((lw,int(LM.height*lw/LM.width)),Image.LANCZOS)
ly=330; bg.paste(Image.new('RGB',L.size,OFF),((W-lw)//2,ly),L)
def c(y,t,f,tr):
    w=sum(d.textlength(ch,font=f) for ch in t)+tr*(len(t)-1); x=(W-w)/2
    for ch in t: d.text((x,y),ch,font=f,fill=OFF); x+=d.textlength(ch,font=f)+tr
y=ly+L.height+150
c(y,'LIVE',F(34),18)
c(y+80,'VENERDÌ 11 DICEMBRE 2026',F(46),8)
d.line((W/2-40,y+170,W/2+40,y+170),fill=OFF,width=2)
c(y+205,'ZOOBAR',F(64),14)
c(y+300,'VIA GEN. ROBERTO BENCIVENGA 1  ·  MONTESACRO  ·  ROMA',F(26),4)
bg.save(R+'social/assets/live/zoobar_11-12-2026_ig_simple.jpg',quality=95)
