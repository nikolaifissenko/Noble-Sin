# Writes l.html; print it to PDF from a browser (A4 landscape, 100%).
import math
W,D,H,F=95,65,200,12   # mm: front, side, height, glue flap
def orange(cx,cy,r):
    seg=''.join(f'<path d="M{cx} {cy} L{cx+r*.78*math.cos(a-.33):.2f} {cy+r*.78*math.sin(a-.33):.2f} A{r*.78} {r*.78} 0 0 1 {cx+r*.78*math.cos(a+.33):.2f} {cy+r*.78*math.sin(a+.33):.2f} Z" fill="#FF9A1F" stroke="#FFE3A8" stroke-width="1.3" stroke-linejoin="round"/>' for a in [i*math.pi/4 for i in range(8)])
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#F47B00"/><circle cx="{cx}" cy="{cy}" r="{r*.88}" fill="#FFE3A8"/>{seg}'
def t(x,y,s,txt,fill="#fff",f="Inter",w=700,a="middle",e=""): return f'<text x="{x}" y="{y}" font-family="{f}" font-weight="{w}" font-size="{s}" fill="{fill}" text-anchor="{a}" {e}>{txt}</text>'
W,H,F=265,95,10   # mm: bottle circumference, label height, glue overlap
G="#12683A"; R="#D7202B"; Y="#FFC21A"; X=W/2
FR=100; x0=X-FR/2
rows=''.join(f'<line x1="{x0+FR+10}" x2="{W-10}" y1="{35+i*8}" y2="{35+i*8}" stroke="{G}" stroke-width=".4"/>'+t(x0+FR+10,40.6+i*8,4.2,a,G,w=400,a="start")+t(W-10,40.6+i*8,4.2,b,G,a="end") for i,(a,b) in enumerate([("Happiness","100%"),("Smiling","340%"),("Sugar","all of it"),("Sleep","2%"),("Truth","0%")]))
art=f'''<defs><clipPath id="f"><rect x="{x0}" width="{FR}" height="{H}"/></clipPath></defs>
<rect width="{W}" height="{H}" fill="#FFF3CF"/><rect x="{x0}" width="{FR}" height="{H}" fill="{Y}"/>
<g clip-path="url(#f)">{orange(X-20,88,24)}{orange(X+20,90,20)}<path d="M{X-1} 69 q8 -10 19 -5 q-7 10 -19 5z" fill="{G}"/></g>
<rect width="{W}" height="13" fill="{G}"/>{t(X,9.6,8,"Heaven",f="Chango",w=400)}
{t(X,23,5,"Fresh orange juice",G)}
{t(X,45,23,"Toxic".upper(),R,"Chango",400,e='stroke="#fff" stroke-width="2.4" paint-order="stroke" stroke-linejoin="round" textLength="88" lengthAdjust="spacingAndGlyphs"')}
{t(X,55,4.8,"For the whole family",G)}
{t(10,27,5.6,"Start every day",G,w=800,a="start")}{t(10,34,5.6,"with a smile.",G,w=800,a="start")}
{t(10,47,4.2,"Ingredients: oranges, sugar,",G,w=400,a="start")}{t(10,53,4.2,"guilt, more sugar.",G,w=400,a="start")}
{t(10,65,4.2,"Shake well. Pour for",G,w=400,a="start")}{t(10,71,4.2,"someone you love.",G,w=400,a="start")}
{t(10,88,3.6,"Prop. Not a drink.",G,w=400,a="start")}
{t(x0+FR+10,28,5,"Per glass",G,w=800,a="start")}{rows}{t(W-10,88,4.2,"1 litre",G,a="end")}'''
L=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+F}mm" height="{H}mm" viewBox="0 0 {W+F} {H}">{art}<rect x="{W}" width="{F}" height="{H}" fill="#fff" stroke="#999" stroke-width=".3"/><text transform="translate({W+6} {H/2}) rotate(90)" font-family="Inter" font-size="3.6" fill="#666" text-anchor="middle">glue under the other end</text></svg>'
FONT='<!doctype html><meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Chango&family=Inter:wght@400;700;800&display=swap">'
open("l.html","w").write(FONT+f'<style>@page{{size:A4 landscape;margin:0}}body{{margin:0;width:297mm;font:3.8mm/1.45 Inter}}svg{{display:block;margin:24mm 11mm 9mm}}p{{margin:0 11mm 2mm}}</style>{L}<p><b>One sheet per bottle.</b> A4 landscape, colour, 100% scale (not "fit to page"). Cut around the outside and wrap.</p><p>Made for a straight-sided bottle 265 mm around (about 84 mm wide). Measure yours with a string first.</p>')
