from common import *
W=1140; X0=220; Y0=190; CW=430; CH=290
o=[];a=o.append
def t(x,y,s,fs,fw=400,fill=INK,ls=0,anchor="start",it=False):
    a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-weight="{fw}" fill="{fill}" letter-spacing="{ls}"'+(' font-style="italic"' if it else '')+f'>{esc(s)}</text>')
def pill(cx,cy,s,col=INK):
    tw=w(s)*13/17.5+28
    a(f'<rect x="{cx-tw/2}" y="{cy-15}" width="{tw}" height="30" rx="15" fill="#fff" stroke="{col}" stroke-width="1.2"/>')
    t(cx,cy+5,s,13,500,col,anchor="middle")
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} HH" width="{W}" height="HH" font-family="Inter Tight">')
a(f'<defs><marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 1L9 5L0 9" fill="none" stroke="{INK}" stroke-width="1.5"/></marker></defs>')
a(f'<rect width="{W}" height="HH" fill="#fff"/>')
t(60,70,"Transition Risk",26,600,ls=-0.3)
t(60,104,"State risks exist during the tenure of each world-system; step risks exist during the transition periods",18)
for i,h in enumerate(["Multiple sovereign states","Singleton"]): t(X0+CW*i+32,Y0-22,h.upper(),12.5,600,ls=1.6)
for j,h in enumerate(["Capitalist","Post-capitalist"]): t(X0-28,Y0+CH*j+76,h.upper(),12.5,600,ls=1.6,anchor="end")
a(f'<line x1="{X0}" x2="{X0+2*CW}" y1="{Y0-6}" y2="{Y0-6}" stroke="{INK}" stroke-width="1.2"/>')
a(f'<line x1="{X0+CW}" x2="{X0+CW}" y1="{Y0-6}" y2="{Y0+2*CH+6}" stroke="{RULE}"/>')
a(f'<line x1="{X0}" x2="{X0+2*CW}" y1="{Y0+CH}" y2="{Y0+CH}" stroke="{RULE}"/>')
Q=[("A","Capitalist interstate system","Highest state risk",RED,0,0),("B","Capitalist corporatist world-empire","Reduced state risk",AMB,1,0),
   ("C","Post-capitalist interstate system","Reduced state risk",AMB,0,1),("D","Post-capitalist democratic world-government","Lowest state risk",GRN,1,1)]
for k,name,risk,col,i,j in Q:
    y=Y0+CH*j+(CH-195 if j else 0)
    if i==0:
        x=X0+32
        t(x,y+76,k,52,300,col); t(x,y+118,name,18.5,600,ls=-0.1)
        a(f'<circle cx="{x+5}" cy="{y+152}" r="5" fill="{col}"/>'); t(x+18,y+157,risk.upper(),13.5,600,ls=1.3)
    else:
        x=X0+2*CW-32
        t(x+4,y+76,k,52,300,col,anchor="end"); t(x,y+118,name,18.5,600,ls=-0.1,anchor="end")
        a(f'<circle cx="{x-5}" cy="{y+152}" r="5" fill="{col}"/>'); t(x-18+1.3,y+157,risk.upper(),13.5,600,ls=1.3,anchor="end")
# diagonal path
for (x1,y1,x2,y2) in ((X0+CW-110,Y0+CH-38,X0+CW+110,Y0+CH+38),(X0+CW+110,Y0+CH-38,X0+CW-110,Y0+CH+38)):
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="1.4" stroke-dasharray="6 5" marker-start="url(#g)" marker-end="url(#g)"/>')
pill(X0+CW,Y0+CH-92,"→  Hegemonic war, imperial conquest")
pill(X0+CW,Y0+CH+92,"→  Unification of states")
G=205
hw=lambda s:(w(s)*13/17.5+28)/2
pill(X0+CW-G-hw("↓  Economic systems change"),Y0+CH,"↓  Economic systems change")
pill(X0+CW+G+hw("↓  Socialisation of the economy"),Y0+CH,"↓  Socialisation of the economy")
pill(X0+CW,Y0+CH,"Dual transitions")
a(f'<line x1="{X0}" x2="{X0+2*CW}" y1="{Y0+2*CH+6}" y2="{Y0+2*CH+6}" stroke="{INK}" stroke-width="1.2"/>')
t(X0+32,Y0+2*CH+44,"●  Cells: state risk, from being in a world-system",13)
t(X0+CW+32,Y0+2*CH+44,"◯  Pills: step risk, from moving between them",13)
P=["Bostrom distinguishes *state risks*, which arise from being in a given condition, from *step risks*, which arise from moving between conditions. Each world-system carries a state risk; each transition between them carries a step risk.",
"There are three paths from {r:World A} to {g:World D}, and a dual transition is also possible between Worlds B and C. Moving right first passes through a world-empire, historically reached through hegemonic war or conquest; moving down first passes through a post-capitalist interstate system, reached through economic systems change. In the capitalist world-system, transitions between hegemonic orders have come through long periods of systemic chaos and general war (Arrighi; Wallerstein).",
"The direct path, a *dual transition*, avoids the state risk of Worlds B and C, but the period of world-systems change from World A to World D may be as dangerous as the condition it exits."]
s,end=paras(P,60,Y0+2*CH+150,960)
o+=s; H=int(end+20); o.append('</svg>')
o=[l.replace('HH',str(H)) for l in o]
finish(o,'transition-risk',W,H)
