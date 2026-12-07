from common import *
W=1140
o=[];a=o.append
def t(x,y,s,fs,fw=400,fill=INK,ls=0,anchor="start"):
    a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-weight="{fw}" fill="{fill}" letter-spacing="{ls}">{esc(s)}</text>')
def box(cx,y,w_,title,sub,col=INK,stroke=RULE):
    a(f'<rect x="{cx-w_/2}" y="{y}" width="{w_}" height="76" rx="10" fill="#fff" stroke="{stroke}" stroke-width="1.2"/>')
    t(cx,y+32,title,16.5,600,col,anchor="middle"); t(cx,y+56,sub,14,anchor="middle")
def arr(d,col=INK,dash=False):
    a(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.3"'+(' stroke-dasharray="5 4"' if dash else '')+f' marker-end="url(#m{"r" if col==RED else "k"})"/>')
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} HH" width="{W}" height="HH" font-family="Inter Tight">')
a('<defs>'+''.join(f'<marker id="m{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 1L9 5L0 9" fill="none" stroke="{c}" stroke-width="1.5"/></marker>' for k,c in (("k",INK),("r",RED)))+'</defs>')
a(f'<rect width="{W}" height="HH" fill="#fff"/>')
t(60,70,"Coupled Races in World A",26,600,ls=-0.3)
t(60,104,"Two reinforcing loops, each supplying the other’s justification",18)
a(f'<line x1="60" x2="1080" y1="160" y2="160" stroke="{INK}" stroke-width="1.2"/>')
L,R,BW=330,870,320
for cx,lab in ((L,"Arms race · states"),(R,"Market race · corporations")):
    tw=len(lab)*9.4; x=cx-(tw+18)/2
    a(f'<circle cx="{x+5}" cy="{195}" r="5" fill="{AMB}"/>'); t(x+18,200,lab.upper(),13.5,600,ls=1.3)
ys=[230,340,450]
box(L,ys[0],BW,"A rival state advances","Fear of a decisive strategic advantage")
box(L,ys[1],BW,"Restraint is penalised","Fall behind in the geopolitical arena")
box(L,ys[2],BW,"Accelerate national AI","Labs as R&D divisions of the state")
box(R,ys[0],BW,"A rival firm advances","Fear of losing the platform monopoly")
box(R,ys[1],BW,"Restraint is penalised","Lose market share and investment")
box(R,ys[2],BW,"Accelerate frontier models","Scale compute, ship capabilities")
for cx in (L,R):
    for y in ys[:2]: arr(f"M{cx} {y+78} L{cx} {y+106}")
# loops
lx=L-BW/2; rx=R+BW/2
arr(f"M{lx} {ys[2]+38} L{lx-40} {ys[2]+38} L{lx-40} {ys[0]+38} L{lx-2} {ys[0]+38}")
arr(f"M{rx} {ys[2]+38} L{rx+40} {ys[2]+38} L{rx+40} {ys[0]+38} L{rx+2} {ys[0]+38}")
for x in (lx-40,rx+40):
    a(f'<circle cx="{x}" cy="{ys[1]+38}" r="15" fill="#fff" stroke="{AMB}" stroke-width="1.4"/>'); t(x,ys[1]+44,"R",15,600,AMB,anchor="middle")
# coupling
m1,m2=L+BW/2,R-BW/2; mc=(m1+m2)/2
arr(f"M{m1+4} {ys[0]+30} L{m2-4} {ys[0]+30}",RED)
t(mc,ys[0]+58,"National security",13,anchor="middle"); t(mc,ys[0]+75,"justifies firms racing",13,anchor="middle")
arr(f"M{m2-4} {ys[1]+30} L{m1+4} {ys[1]+30}",RED)
t(mc,ys[1]+58,"Free-market ideology",13,anchor="middle"); t(mc,ys[1]+12,"",1)
t(mc,ys[1]+75,"justifies non-regulation",13,anchor="middle")
arr(f"M{m1+4} {ys[2]+30} L{m2-4} {ys[2]+30}",RED)
t(mc,ys[2]+58,"States override any",13,anchor="middle"); t(mc,ys[2]+75,"domestic slowdown",13,anchor="middle")
# convergence
oy=ys[2]+150
arr(f"M{L} {ys[2]+78} L{L} {ys[2]+112} L{570-150} {ys[2]+112} L{570-150} {oy-4}")
arr(f"M{R} {ys[2]+78} L{R} {ys[2]+112} L{570+150+30} {ys[2]+112} L{570+150+30} {oy-4}")
box(585,oy,420,"Capabilities accelerate by default","Safety and security lag behind")
arr(f"M585 {oy+78} L585 {oy+106}",RED)
box(585,oy+110,420,"Recursive self-improvement","Loss of control over superhuman AI",RED,RED)
by=oy+226
a(f'<line x1="60" x2="1080" y1="{by}" y2="{by}" stroke="{INK}" stroke-width="1.2"/>')
t(92,by+38,"R  Reinforcing loop: unilateral restraint is penalised, so no agent within one subsystem can break the loop alone",13)
P=["In World A, both the {a:arms race} and the {a:market race} are reinforcing loops: at each level, an agent that intentionally stops development is outcompeted by those that do not. Emergently, capabilities accelerate by default while safety and security lag.",
"The loops are {r:coupled}. States use AI corporations as semi-independent research and development divisions and would override any coordinated slowdown between their own labs; firms invoke national competition to justify racing, and governments invoke the free market to justify not regulating. Each race supplies the other’s justification, which is why world-systemogenic risk is greater than the sum of its capitalogenic and statogenic parts."]
s,end=paras(P,60,by+110,960)
o+=s; H=int(end+20); o.append('</svg>')
o=[l.replace('HH',str(H)) for l in o]
finish(o,'coupled-races',W,H)
