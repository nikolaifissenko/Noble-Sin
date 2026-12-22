import math
W,D,H,F=95,65,200,12   # mm: front, side, height, glue flap
def orange(cx,cy,r):
    seg=''.join(f'<path d="M{cx} {cy} L{cx+r*.78*math.cos(a-.33):.2f} {cy+r*.78*math.sin(a-.33):.2f} A{r*.78} {r*.78} 0 0 1 {cx+r*.78*math.cos(a+.33):.2f} {cy+r*.78*math.sin(a+.33):.2f} Z" fill="#FF9A1F" stroke="#FFE3A8" stroke-width="1.3" stroke-linejoin="round"/>' for a in [i*math.pi/4 for i in range(8)])
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#F47B00"/><circle cx="{cx}" cy="{cy}" r="{r*.88}" fill="#FFE3A8"/>{seg}'
def t(x,y,s,txt,fill="#fff",f="Inter",w=700,a="middle",e=""): return f'<text x="{x}" y="{y}" font-family="{f}" font-weight="{w}" font-size="{s}" fill="{fill}" text-anchor="{a}" {e}>{txt}</text>'
G="#12683A"; c=W/2; s=W
rows=''.join(f'<line x1="{s+7}" x2="{s+D-7}" y1="{71+i*9}" y2="{71+i*9}" stroke="{G}" stroke-width=".4"/>'+t(s+7,77+i*9,4.2,a,G,w=400,a="start")+t(s+D-7,77+i*9,4.2,b,G,a="end") for i,(a,b) in enumerate([("Happiness","100%"),("Smiling","340%"),("Sugar","all of it"),("Sleep","2%"),("Truth","0%")]))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W+D+F}mm" height="{H}mm" viewBox="0 0 {W+D+F} {H}">
<defs><clipPath id="f"><rect width="{W}" height="{H}"/></clipPath></defs>
<rect width="{W}" height="{H}" fill="#FFC21A"/>
<g clip-path="url(#f)">{orange(30,166,33)}{orange(76,152,25)}
<path d="M44 124 q14 -20 34 -10 q-12 18 -34 10z" fill="{G}"/><path d="M42 126 q-20 -14 -32 0 q16 14 32 0z" fill="#1E8A4E"/></g>
<rect width="{W}" height="28" fill="{G}"/>{t(c,18.5,12,"Heaven",f="Chango",w=400)}
{t(c,43,6.6,"100% pure",G)}
{t(c,68,20.5,"Poison","#D7202B","Chango",400,e='stroke="#fff" stroke-width="2.4" paint-order="stroke" stroke-linejoin="round" textLength="84" lengthAdjust="spacingAndGlyphs"')}
{t(c,82,5.6,"Freshly squeezed, with pulp",G)}
{t(c,91,5.6,"For the whole family",G)}
<rect x="{W-27}" y="{H-13}" width="22" height="8.5" rx="4.2" fill="#fff"/>{t(W-16,H-7,5,"1 litre",G)}
<rect x="{W}" width="{D}" height="{H}" fill="#FFF3CF"/><rect x="{W}" width="{D}" height="28" fill="{G}"/>{t(s+D/2,17.5,8,"Heaven",f="Chango",w=400)}
{t(s+7,44,5.6,"Start every day",G,a="start")}{t(s+7,51,5.6,"with a smile.",G,a="start")}
{t(s+7,66,5,"Per glass",G,w=800,a="start")}{rows}
{t(s+7,130,4.4,"Ingredients",G,w=800,a="start")}{t(s+7,137,4.2,"Oranges, sugar, guilt,",G,w=400,a="start")}{t(s+7,143,4.2,"more sugar.",G,w=400,a="start")}
{t(s+7,158,4.4,"Shake well. Pour for",G,w=400,a="start")}{t(s+7,164,4.4,"someone you love.",G,w=400,a="start")}
{t(s+7,H-7,4,"Prop. Not a drink.",G,w=400,a="start")}
<rect x="{W+D}" width="{F}" height="{H}" fill="#fff" stroke="#999" stroke-width=".3"/>
<text transform="translate({W+D+7.5} {H/2}) rotate(90)" font-family="Inter" font-size="4" fill="#666" text-anchor="middle">glue under the next sheet</text>
</svg>'''
open("c.html","w").write(f'''<!doctype html><meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Chango&family=Inter:wght@400;700;800&display=swap"><style>@page{{size:A4 portrait;margin:0}}body{{margin:0;width:210mm;height:296mm;font:3.6mm/1.45 Inter}}svg{{display:block;margin:18mm auto 8mm}}p{{margin:0 19mm 2mm}}</style>{svg}<p><b>Print 2 copies per carton</b>, A4, colour, 100% scale (not "fit to page"). Cut around the outside, fold at the corner, wrap an empty 1-litre carton.</p><p>Made for a carton 95 mm wide, 65 mm deep, 200 mm tall. Measure yours first.</p>''')
