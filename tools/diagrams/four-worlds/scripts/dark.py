W,H=1140,1215
ink,quiet,rule="#f2f1ed","#f2f1ed","#3a3a37"
X0,Y0,CW,CH=220,190,430,230
Q=[("A","Capitalist interstate system","Arms race and market race","Highest risk","#e8604d",0,0),
   ("B","Capitalist corporatist world-empire","Market race only","Reduced risk","#e9ac3f",1,0),
   ("C","Post-capitalist interstate system","Arms race only","Reduced risk","#e9ac3f",0,1),
   ("D","Post-capitalist democratic world-government","Neither race","Lowest risk","#55b877",1,1)]
PARA='The four world-systems cross two variables: whether political power is distributed across multiple sovereign states or structured through a singleton, and whether the economy is capitalist or post-capitalist. Each variable carries its own race. Multiple sovereign states generate an arms race through the security dilemma (the statogenic driver); capitalism generates a market race through the systemic imperative to accumulate (the capitalogenic driver). In World A both races operate and reinforce each other, which makes the actually-existing capitalist interstate system the most dangerous. Worlds B and C each eliminate one race but not the other, so risk is reduced but not zero. Only World D, a post-capitalist democratic world-government, eliminates both, which is why systematically designing out the two races together is a precondition for macrosecurity. Each transition also carries its own transition risk: the period of world-systems change from World A to World D may be as dangerous as the condition it exits.'
o=[];a=o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter Tight">')
a(f'<rect width="{W}" height="{H}" fill="#111111"/>')
a(f'<text x="60" y="70" font-size="26" font-weight="600" fill="{ink}" letter-spacing="-0.3">Four Possible World-Systems</text>')
a(f'<text x="60" y="104" font-size="18" fill="{quiet}">Eliminating the arms race <tspan font-style="italic">and</tspan> the market race as civilisational dynamics is a precondition for macrosecurity</text>')
for i,t in enumerate(["Multiple sovereign states","Singleton"]):
    a(f'<text x="{X0+CW*i+32}" y="{Y0-22}" font-size="12.5" font-weight="600" fill="{quiet}" letter-spacing="1.6">{t.upper()}</text>')
for j,t in enumerate(["Capitalist","Post-capitalist"]):
    a(f'<text x="{X0-28}" y="{Y0+CH*j+76}" text-anchor="end" font-size="12.5" font-weight="600" fill="{quiet}" letter-spacing="1.6">{t.upper()}</text>')
a(f'<line x1="{X0+CW}" x2="{X0+CW}" y1="{Y0-6}" y2="{Y0+2*CH+6}" stroke="{rule}"/>')
a(f'<line x1="{X0}" x2="{X0+2*CW}" y1="{Y0+CH}" y2="{Y0+CH}" stroke="{rule}"/>')
a(f'<line x1="{X0}" x2="{X0+2*CW}" y1="{Y0-6}" y2="{Y0-6}" stroke="{ink}" stroke-width="1.2"/>')
for k,name,races,risk,col,i,j in Q:
    x=X0+CW*i+32; y=Y0+CH*j
    a(f'<rect x="{X0+CW*i+(0.5 if i else 0)}" y="{Y0-5.4 if j==0 else Y0+CH+0.5}" width="{CW-0.5}" height="{CH+4.9 if j==0 else CH+4.9}" fill="{col}" fill-opacity="0.16"/>')
    a(f'<text x="{x}" y="{y+76}" font-size="52" font-weight="300" fill="{col}">{k}</text>')
    a(f'<text x="{x}" y="{y+118}" font-size="18.5" font-weight="600" fill="{ink}" letter-spacing="-0.1">{name}</text>')
    a(f'<text x="{x}" y="{y+144}" font-size="15" fill="{quiet}">{races}</text>')
    a(f'<circle cx="{x+5}" cy="{y+182}" r="5" fill="{col}"/>')
    a(f'<text x="{x+18}" y="{y+187}" font-size="13.5" font-weight="600" fill="{ink}" letter-spacing="1.3">{risk.upper()}</text>')
a(f'<line x1="{X0}" x2="{X0+2*CW}" y1="{Y0+2*CH+6}" y2="{Y0+2*CH+6}" stroke="{ink}" stroke-width="1.2"/>')
a(f'<text x="{X0+32}" y="{Y0+2*CH+44}" font-size="13" fill="{quiet}">→  This transition (moving right) removes the statogenic driver</text>')
a(f'<text x="{X0+CW+32}" y="{Y0+2*CH+44}" font-size="13" fill="{quiet}">↓  This transition (moving down) removes the capitalogenic driver</text>')
import sys; sys.path.insert(0,'/home/claude/fourworlds'); import para; para.COL.update({'r':'#e8604d','a':'#e9ac3f','g':'#55b877'}); from para import render
lines,_end=render(60,Y0+2*CH+160,960,ink)
for l in lines: a(l)
a('</svg>')
open('four-worlds-dark.svg','w').write("\n".join(o))
