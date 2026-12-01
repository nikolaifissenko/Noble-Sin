# Noble Sin gig poster, no photo: Nebo camo texture + logo, Cormorant caps. 1080x1350.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R='/home/user/Noble-Sin/'; N=R+'social/assets/nebo/'; L=R+'social/assets/live/'
W,H=1080,1350; OW=(240,236,228); DIM=(190,184,174)
src=Image.open(N+'profile_pic_square_camo.jpg').convert('RGB')        # 1400x1400, logo centred
im=src.crop((140,0,1260,1400)).resize((W,H),Image.LANCZOS)            # logo centre lands ~y675
txt=Image.new('L',(W,H),0); d=ImageDraw.Draw(txt)
CG=lambda n:ImageFont.truetype(N+'fonts/CG.ttf',n)
def ct(t,y,f,tr=0,fill=255,sw=0):
    w=sum(d.textlength(c,font=f) for c in t)+tr*(len(t)-1); x=(W-w)/2
    for c in t: d.text((x,y),c,font=f,fill=fill,stroke_width=sw,stroke_fill=fill); x+=d.textlength(c,font=f)+tr
ct('LIVE',150,CG(150),40,sw=1)
ct('11 · 12 · 2026',350,CG(56),12,sw=1)
y=930; ct('ZOOBAR',y,CG(118),14,sw=2)
y+=165; d.line([(W/2-200,y),(W/2+200,y)],fill=170,width=2); d.ellipse([W/2-5,y-5,W/2+5,y+5],fill=255)
ct('ROMA',y+34,CG(44),18,sw=1)
ct('VIA GEN. ROBERTO BENCIVENGA 1',y+110,CG(28),6,200)
im.paste((0,0,0),(0,0),txt.filter(ImageFilter.GaussianBlur(8)).point(lambda v:int(v*0.9)))
im.paste(OW,(0,0),txt)
im.save(L+'zoobar_11-12-2026_ig_camo.jpg',quality=94)
