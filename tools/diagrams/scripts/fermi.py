from common import *
W=1140; X0=220; CW=430
o=[];a=o.append
def t(x,y,s,fs,fw=400,fill=INK,ls=0,anchor="start",it=False):
    a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-weight="{fw}" fill="{fill}" letter-spacing="{ls}"'+(' font-style="italic"' if it else '')+f'>{esc(s)}</text>')
def ln(x1,y1,x2,y2,col=INK,sw=1.4,dash=False):
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}"'+(' stroke-dasharray="4 5"' if dash else '')+'/>')
def node(x,y,col=INK,fill=None): a(f'<circle cx="{x}" cy="{y}" r="6" fill="{fill or "#fff"}" stroke="{col}" stroke-width="1.6"/>')
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} HH" width="{W}" height="HH" font-family="Inter Tight">')
a(f'<rect width="{W}" height="HH" fill="#fff"/>')
t(60,70,"Two Solutions to the Fermi Paradox: Technology & World-Systemic Self-Destruction",26,600,ls=-0.3)
t(60,104,"Where the Great Filter lies: in technology itself, or in the world-system within which technology is developed",18)
Y0=190
for i,h in enumerate(["Technological self-destruction","World-systemic self-destruction"]):
    t(X0+CW*i+32,Y0-22,h.upper(),12.5,600,ls=1.6)
ln(X0,Y0-6,X0+2*CW,Y0-6,INK,1.2)
a(f'<line x1="{X0+CW}" x2="{X0+CW}" y1="{Y0-6}" y2="740" stroke="{RULE}"/>')
rows=[(250,"Life"),(330,"Intelligence"),(415,"Technological civilisation"),(505,"Great Filter"),(640,"Technological maturity")]
for y,lab in rows:
    parts=lab.upper().split(" ")
    if len(parts)==2 and len(lab)>14:
        t(X0-28,y-4,parts[0],12.5,600,ls=1.6,anchor="end"); t(X0-28,y+14,parts[1],12.5,600,ls=1.6,anchor="end")
    else: t(X0-28,y+5,lab.upper(),12.5,600,ls=1.6,anchor="end")
LX=X0+50; RX=X0+CW+50
for cx in (LX,RX):
    ln(cx,250,cx,415)
    for y in (250,330,415): node(cx,y)
    t(cx+26,255,"Abiogenesis",15); t(cx+26,335,"Intelligent species evolve",15)
t(LX+26,412,"Advanced technology develops",17,600); t(LX+26,436,"Nuclear, biological, artificial intelligence",14.5)
t(RX+26,412,"AI develops within a capitalist world-system",17,600); t(RX+26,436,"Driven by the arms race and the market race",14.5)
# filters
ln(LX,415,LX,500)
a(f'<rect x="{LX-24}" y="500" width="{X0+CW-20-(LX-24)}" height="9" fill="{RED}"/>')
t(LX+26,545,"The filter is technology itself",17,600,RED); t(LX+26,569,"Self-destruction as a property of technological",14.5); t(LX+26,590,"development as such",14.5)
ln(LX,509,LX,640,INK,1.2,dash=True); node(LX,640)
t(LX+26,636,"Few or none pass",17,600); t(LX+26,660,"The Great Silence",14.5)
XE=X0+2*CW-14
ln(RX,421,RX,500)
a(f'<path d="M{RX} 458 L{XE} 458 L{XE} 612 L{RX} 612 L{RX} 634" fill="none" stroke="{GRN}" stroke-width="1.6"/>')
a(f'<rect x="{RX-24}" y="500" width="{XE-28-(RX-24)}" height="9" fill="{RED}"/>')
t(RX+26,482,"Exit: a dual transition to World D",13.5,600,GRN)
t(RX+26,545,"The filter is the capitalist world-system",17,600,RED); t(RX+26,569,"Self-destruction as a property of the world-system",14.5); t(RX+26,590,"within which technology is developed",14.5)
node(RX,640,GRN,GRN)
t(RX+26,636,"Only post-capitalist civilisations pass",17,600,GRN); t(RX+26,660,"Post-nationalist and post-capitalist world-system",14.5)
ln(X0,740,X0+2*CW,740,INK,1.2)
t(X0+32,778,"→  The capitalist hypothesis relocates the filter from the technology to the structure that drives its development",13)
P=["The *Technological Self-Destruction Hypothesis* isolates the Great Filter in technology itself: civilisations destroy themselves with the technologies they develop before becoming spacefaring.",
"The capitalist variation of the hypothesis diagnoses the filter as the structure of the world-system within which technology is developed. At the universal level, the Fermi Paradox would then be explained by the failure of civilisations to transition to a {g:post-nationalist and post-capitalist world-system} before developing advanced AI."]
s,end=paras(P,60,860,960)
o+=s; H=int(end+20); o.append('</svg>')
o=[l.replace('HH',str(H)) for l in o]
finish(o,'fermi-two-solutions',W,H)
