from common import *
W=1140; X0=220; CW=430
o=[];a=o.append
def t(x,y,s,fs,fw=400,fill=INK,ls=0,anchor="start",it=False):
    a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-weight="{fw}" fill="{fill}" letter-spacing="{ls}"'+(' font-style="italic"' if it else '')+f'>{esc(s)}</text>')
def wrap(s,maxw,fs):
    words=s.split(); lines=[]; cur=""
    for wd in words:
        c=(cur+" "+wd).strip()
        if w(c)*fs/17.5>maxw and cur: lines.append(cur); cur=wd
        else: cur=c
    lines.append(cur); return lines
def cell(x,y,title,body,maxw,col=INK,dotc=None):
    if dotc:
        a(f'<circle cx="{x+5}" cy="{y-6}" r="5" fill="{dotc}"/>'); x2=x+18
    else: x2=x
    t(x2,y,title,17.5,600,col)
    ls=wrap(body,maxw,14.5)
    for k,l in enumerate(ls): t(x,y+25+k*21,l,14.5)
    return len(ls)
def hl(y,col=RULE,sw=1,x1=X0,x2=X0+2*CW,dash=False):
    a(f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{col}" stroke-width="{sw}"'+(' stroke-dasharray="5 5"' if dash else '')+'/>')
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} HH" width="{W}" height="HH" font-family="Inter Tight">')
a(f'<rect width="{W}" height="HH" fill="#fff"/>')
t(60,70,"The Capitalist World-System Self-Destruction Hypothesis",26,600,ls=-0.3)
S="Civilisations that develop AI within a capitalist world-system will, by default, trigger an existential catastrophe; unless they first transition to a post-capitalist world-government in which both the arms race and the market race are eliminated by design."
for k,l in enumerate(wrap(S,1000,18)): t(60,104+k*27,l,18,it=True)
Y0=200; hl(Y0,INK,1.2)
rows=[("Structure",[("Two interacting subsystems","The inter-state system of sovereign nation-states and the world market of transnational corporations",None,None)]),
("Dynamic",[("Arms race","Between states for imperial hegemony (statogenic)",None,AMB),("Market race","Between corporations for platform monopoly (capitalogenic)",None,AMB),("Coupled through great grower competition","Each race is sufficient on its own (Worlds B and C); together they reinforce one another (World A)",None,RED)]),
("Technology",[("Decisive military and economic advantage","Advanced AI can bypass the control mechanisms, power blocs and economic blocs, that have historically balanced power",None,None)]),
("Trajectory",[("Acceleration by default","Unilateral restraint is penalised at both levels, so capabilities accelerate while safety and security lag, towards recursive self-improvement and loss of control",None,None)]),
("Exit",[("Remain in Worlds A, B or C","At least one race remains in place: existential catastrophe by default",RED,RED),("Transition to World D","Without states or markets, a coordinated slowdown of AI development becomes possible",GRN,GRN)])]
y=Y0
for j,(lab,cells) in enumerate(rows):
    if j:
        hl(y)
    t(X0-28,y+46,str(j+1),36,300,anchor="end")
    t(X0-28,y+72,lab.upper(),12.5,600,ls=1.6,anchor="end")
    pair=[c for c in cells[:2]] if len(cells)>=2 else None
    if pair:
        n=0
        for i,(ti,bo,col,dc) in enumerate(pair): n=max(n,cell(X0+CW*i+32,y+46,ti,bo,360,col or INK,dc))
        h=46+25+n*21+28
        a(f'<line x1="{X0+CW}" x2="{X0+CW}" y1="{y}" y2="{y+h}" stroke="{RULE}"/>')
        if len(cells)==3:
            hl(y+h,RULE,1,X0+32,X0+2*CW-32,dash=True)
            ti,bo,col,dc=cells[2]; n=cell(X0+32,y+h+40,ti,bo,780,INK,dc); h+=40+25+n*21+28
    else:
        ti,bo,col,dc=cells[0]; n=cell(X0+32,y+46,ti,bo,780,col or INK,dc); h=46+25+n*21+28
    if j<4:
        a(f'<circle cx="{X0}" cy="{y+h}" r="13" fill="#fff" stroke="{RULE}"/>'); t(X0,y+h+6,"↓",15,anchor="middle")
    y+=h
hl(y,INK,1.2)
t(X0+32,y+38,"↓  Each step follows from the last; only a dual transition (post-nationalist and post-capitalist) breaks the chain",13)
P=["The hypothesis proceeds in five steps. The capitalist world-system is composed of two subsystems, each of which generates its own race; coupled through great grower competition, they reinforce one another. Advanced AI affords a decisive advantage capable of bypassing the mechanisms that have historically balanced power, and because unilateral restraint is penalised at both levels, capabilities accelerate by default.",
"The exit follows: a single transition leaves one race in place. Only a world-system without the institutional complexes that generate both races ({g:World D}) creates the conditions of possibility for a coordinated slowdown and, in turn, the avoidance of existential catastrophe."]
s,end=paras(P,60,y+110,960)
o+=s; H=int(end+20); o.append('</svg>')
o=[l.replace('HH',str(H)) for l in o]
finish(o,'hypothesis-chain',W,H)
