import re
from PIL import ImageFont
FS=17.5
_f=ImageFont.truetype('/root/.fonts/InterTight.ttf',175); _f.set_variation_by_name('Regular')
def w(t): return _f.getlength(t)/10
PARAS=[
 "The four *world-systems* cross two variables: whether political power is distributed across multiple sovereign states or structured through a *singleton*, and whether the economy is capitalist or post-capitalist.",
 "Each variable carries its own race. Multiple sovereign states generate an arms race through the security dilemma (the *statogenic* driver); capitalism generates a market race through the systemic imperative to accumulate (the *capitalogenic* driver).",
 "In {r:World A} both races operate and reinforce each other, which makes the actually-existing capitalist interstate system the most dangerous. {a:Worlds B and C} each eliminate one race but not the other, so risk is reduced but not zero.",
 "Only {g:World D}, a post-capitalist democratic world-government, eliminates both, which is why systematically designing out the two races together is a precondition for *macrosecurity*. Each transition also carries its own *transition risk*: the period of world-systems change from {r:World A} to {g:World D} may be as dangerous as the condition it exits.",
]
COL={'r':'#c8402f','a':'#d39222','g':'#3a8f55'}
def tokens(p):
    out=[]
    for m in re.finditer(r'\*([^*]+)\*|\{(\w):([^}]+)\}|([^*{]+)',p):
        if m.group(1): style=('i',None); txt=m.group(1)
        elif m.group(2): style=(None,COL[m.group(2)]); txt=m.group(3)
        else: style=(None,None); txt=m.group(4)
        for part in re.split(r'(\s+)',txt):
            if part: out.append((part,style))
    return out
def esc(t): return t.replace('&','&amp;').replace('<','&lt;')
def render(x,y0,maxw,ink,lh=28,gap=18):
    svg=[];y=y0
    for p in PARAS:
        line=[];lw=0
        def flush(line,y):
            while line and line[-1][0].isspace(): line.pop()
            s=''
            for t,(it,c) in line:
                attrs=(' font-style="italic"' if it else '')+(f' fill="{c}"' if c else '')
                s+=f'<tspan{attrs}>{esc(t)}</tspan>' if attrs else esc(t)
            svg.append(f'<text x="{x}" y="{y}" font-size="{FS}" fill="{ink}" xml:space="preserve">{s}</text>')
        for t,st in tokens(p):
            tw=w(t)
            if not t.isspace() and lw+tw>maxw and line:
                flush(line,y); y+=lh; line=[];lw=0
            if t.isspace() and not line: continue
            line.append((t,st)); lw+=tw
        if line: flush(line,y)
        y+=lh+gap
    return svg,y
