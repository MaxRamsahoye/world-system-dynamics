from common import *
W=1140
o=[];a=o.append
def t(x,y,s,fs,fw=400,fill=INK,ls=0,anchor="start",it=False):
    a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-weight="{fw}" fill="{fill}" letter-spacing="{ls}"'+(' font-style="italic"' if it else '')+f'>{esc(s)}</text>')
def caps(x,y,s,anchor="start",fs=12.5): t(x,y,s.upper(),fs,600,ls=1.6,anchor=anchor)
def dot(x,y,s,col): a(f'<circle cx="{x+5}" cy="{y-5}" r="5" fill="{col}"/>'); t(x+18,y,s.upper(),13.5,600,ls=1.3)
def rect(x,y,w,h,stroke=INK,sw=1.2,fill="none",rx=0,dash=False):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'+(' stroke-dasharray="5 5"' if dash else '')+'/>')
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} HH" width="{W}" height="HH" font-family="Inter Tight">')
a('<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 1L9 5L0 9" fill="none" stroke="#151515" stroke-width="1.4"/></marker></defs>')
a(f'<rect width="{W}" height="HH" fill="#fff"/>')
t(60,70,"Anatomy of the Capitalist World-System",26,600,ls=-0.3)
t(60,104,"Two interacting, multi-agent subsystems, each generating its own race",18)
# outer frame
a(f'<line x1="60" x2="1080" y1="160" y2="160" stroke="{INK}" stroke-width="1.2"/>')
caps(60,192,"The capitalist world-system")
LX,RX,PW,PY,PH=60,670,410,220,430
rect(LX,PY,PW,PH,stroke=RULE)
rect(RX,PY,PW,PH,stroke=RULE)
# left
x=LX+32
t(x,PY+64,"1",44,300)
t(x,PY+104,"Inter-state system",19,600)
t(x,PY+130,"Units: sovereign nation-states",15)
caps(x,PY+160,"Geopolitical organisation")
dot(x,PY+196,"Arms race",AMB); t(x+18,PY+220,"Between states for imperial hegemony",15)
NX,NY,NW,NH=LX+20,PY+250,PW-40,160
rect(NX,NY,NW,NH,stroke=RULE,dash=True)
x2=NX+24
t(x2,NY+44,"1.1",28,300)
t(x2,NY+44,"",1)
t(x2+50,NY+42,"World-economy",17.5,600)
t(x2,NY+72,"Units: national economies",15)
caps(x2,NY+100,"Macroeconomic organisation")
dot(x2,NY+134,"Great grower competition",RED)
# right
x=RX+32
t(x,PY+64,"2",44,300)
t(x,PY+104,"World market",19,600)
t(x,PY+130,"Units: transnational corporations",15)
caps(x,PY+160,"Mesoeconomic organisation")
dot(x,PY+196,"Market race",AMB); t(x+18,PY+220,"Between corporations for platform monopoly",15)
t(x,PY+290,"Competition for market share and",15)
t(x,PY+312,"profit maximisation, with capital",15)
t(x,PY+334,"mobile across national borders",15)
# coupling arrows
CX=(LX+PW+RX)/2
a(f'<line x1="{LX+PW+8}" x2="{RX-8}" y1="{PY+150}" y2="{PY+150}" stroke="{INK}" stroke-width="1.2" marker-end="url(#ar)"/>')
t(CX,PY+120,"Embed, regulate,",13,anchor="middle"); t(CX,PY+138,"subsidise, command",13,anchor="middle")
a(f'<line x1="{RX-8}" x2="{LX+PW+8}" y1="{PY+260}" y2="{PY+260}" stroke="{INK}" stroke-width="1.2" marker-end="url(#ar)"/>')
t(CX,PY+230,"Lobby, capture,",13,anchor="middle"); t(CX,PY+248,"play states off",13,anchor="middle")
a(f'<line x1="{NX+NW+2}" x2="{RX-8}" y1="{NY+129}" y2="{NY+129}" stroke="{RED}" stroke-width="1.2" stroke-dasharray="4 4" marker-end="url(#ar)"/>')
t(CX+10,NY+118,"Couples",13,anchor="middle",fill=RED)
a(f'<line x1="60" x2="1080" y1="{PY+PH+30}" y2="{PY+PH+30}" stroke="{INK}" stroke-width="1.2"/>')
t(92,PY+PH+68,"↔  Great grower competition couples the arms race and the market race: growth is pursued as an instrument of geopolitical power",13)
P=["The capitalist world-system can be decomposed into two interacting, multi-agent subsystems. The *inter-state system* of sovereign nation-states is the fundamental arrangement of geopolitical organisation; nested within it, the *world-economy* of national economies is the arrangement of macroeconomic organisation. The *world market* of transnational corporations is the arrangement of mesoeconomic organisation.",
"Each subsystem generates its own race: the {a:arms race} between states for imperial hegemony and the {a:market race} between corporations for platform monopoly. The two are coupled through {r:great grower competition} between national economies, and through the embedding of corporations in states: states regulate, subsidise and command their firms, while firms lobby, capture and play states off against one another."]
s,end=paras(P,60,PY+PH+135,960)
o+=s; H=int(end+20); o.append('</svg>')
o=[l.replace('HH',str(H)) for l in o]
finish(o,'anatomy-world-system',W,H)
