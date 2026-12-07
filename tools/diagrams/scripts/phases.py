from common import *
W=1140; X0=220; CW=430
o=[];a=o.append
def t(x,y,s,fs,fw=400,fill=INK,ls=0,anchor="start"):
    a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-weight="{fw}" fill="{fill}" letter-spacing="{ls}">{esc(s)}</text>')
def wrap(s,maxw,fs):
    words=s.split(); lines=[]; cur=""
    for wd in words:
        c=(cur+" "+wd).strip()
        if w(c)*fs/17.5>maxw and cur: lines.append(cur); cur=wd
        else: cur=c
    lines.append(cur); return lines
def cell(x,y,title,body,maxw,col=INK):
    t(x,y,title,17.5,600,col)
    for k,l in enumerate(wrap(body,maxw,14.5)): t(x,y+25+k*21,l,14.5)
def hl(y,col=RULE,sw=1,x1=X0,x2=X0+2*CW,dash=False):
    a(f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{col}" stroke-width="{sw}"'+(' stroke-dasharray="5 5"' if dash else '')+'/>')
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} HH" width="{W}" height="HH" font-family="Inter Tight">')
a(f'<rect width="{W}" height="HH" fill="#fff"/>')
t(60,70,"Five Phases of the Capitalist World-System",26,600,ls=-0.3)
t(60,104,"How competition, attractor states and control mechanisms are disrupted by advanced AI",18)
Y0=190
for i,h in enumerate(["Inter-state system · power","World market · economy"]):
    t(X0+CW*i+32,Y0-22,h.upper(),12.5,600,ls=1.6)
hl(Y0-6,INK,1.2)
rows=[("System dynamics",[("Power competition","States compete for security, preservation and power in an anarchic, multi-centric world-polity"),("Economic competition","Economies and corporations compete for growth, market share and capital accumulation")],("Technological competition","Advanced technologies enhance military capability and economic development, and open new market niches for profit"),INK),
("Attractor states",[("World-empire","A single agent (nation, corporation or complex) forms a global unitary political structure"),("World-monopoly","A single agent (nation, corporation or complex) takes over the entire global market")],None,INK),
("Control mechanisms",[("Power blocs","Alliances and spheres of influence stabilise the balance of power"),("Economic blocs","Trade zones, currency areas and competition regimes stabilise market power")],None,INK),
("Disruptive technology",[("Decisive military advantage","Autonomous command-and-control, militaries and factories outcompete rivals in speed and scale"),("Decisive economic advantage","Total automation and centralisation of production, replacing labour and the market")],None,RED),
("New equilibrium?",None,("Diffusion of military and economic AI","Capabilities distributed across multiple states and mutually verifiable, so that gains by any one state are equalised by commensurate gains made by others"),INK)]
y=Y0
for j,(lab,cells,span,col) in enumerate(rows):
    if j: hl(y)
    top=y
    t(X0-28,y+46,str(j+1),36,300,anchor="end")
    lw=wrap(lab.upper(),150,12.5)
    for k,l in enumerate(lw): t(X0-28,y+72+k*18,l,12.5,600,ls=1.6,anchor="end")
    h=0
    if cells:
        for i,(ti,bo) in enumerate(cells): cell(X0+CW*i+32,y+44,ti,bo,360,col)
        a(f'<line x1="{X0+CW}" x2="{X0+CW}" y1="{y}" y2="{y+128}" stroke="{RULE}"/>')
        h=128
    if span:
        if cells: hl(y+h,RULE,1,X0+32,X0+2*CW-32,dash=True)
        cell(X0+32,y+h+40,span[0],span[1],780,col); h+=100 if cells else 112
    y+=h
hl(y,INK,1.2)
t(X0+32,y+38,"↑  Phase 4 bypasses phase 3: advanced AI threatens to reach the attractor states that control mechanisms exist to prevent",13)
P=["The capitalist world-system is characterised by system dynamics of competition, conflict and control: military and economic competition between states and market competition between corporations. These dynamics vector towards two attractor states, {r:world-empire} and {r:world-monopoly}, which are held off by supranational control mechanisms: power blocs and economic blocs.",
"Advanced AI disrupts this equilibrium. A decisive military or economic advantage could bypass the control mechanisms altogether. Whether a new equilibrium can be maintained depends on diffusing military and economic AI so that no single state’s gains go unmatched."]
s,end=paras(P,60,y+110,960)
o+=s; H=int(end+20); o.append('</svg>')
o=[l.replace('HH',str(H)) for l in o]
finish(o,'five-phases',W,H)
