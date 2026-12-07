from common import *
W=1140; X0=220; CW=430; Y0=190; RH=150
o=[];a=o.append
def t(x,y,s,fs,fw=400,fill=INK,ls=0,anchor="start",it=False):
    a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}" font-weight="{fw}" fill="{fill}" letter-spacing="{ls}"'+(' font-style="italic"' if it else '')+f'>{esc(s)}</text>')
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} HH" width="{W}" height="HH" font-family="Inter Tight">')
a(f'<rect width="{W}" height="HH" fill="#fff"/>')
t(60,70,"Three Perspective-Shifts",26,600,ls=-0.3)
t(60,104,"From the AI race as a contest between superpowers to the AI race as a dynamic of the world-system",18)
for i,h in enumerate(["Conventional IR commentary","World-systems analysis"]):
    t(X0+CW*i+32,Y0-22,h.upper(),12.5,600,ls=1.6)
a(f'<line x1="{X0}" x2="{X0+2*CW}" y1="{Y0-6}" y2="{Y0-6}" stroke="{INK}" stroke-width="1.2"/>')
R=[("Unit of analysis",("Nation-states and great men","The meso and micro scales:","the US and China, their presidents"),("The world-system","The macro scale:","civilisational dynamics")),
   ("Lens",("Liberal philosophy","Capitalist relations as an ambient","background condition, or desirable"),("Critical political economy","The operational logic of wealth","and power made explicit")),
   ("Orientation",("Detached observation","Analysts and agents stand","outside the system they describe"),("Reflexivity","Second-order cybernetics: oneself and","others positioned within the system"))]
for j,(lab,c1,c2) in enumerate(R):
    y=Y0+RH*j
    if j: a(f'<line x1="{X0}" x2="{X0+2*CW}" y1="{y}" y2="{y}" stroke="{RULE}"/>')
    t(X0-28,y+52,str(j+1),40,300,anchor="end")
    t(X0-28,y+80,lab.upper(),12.5,600,ls=1.6,anchor="end")
    for i,c in enumerate((c1,c2)):
        x=X0+CW*i+32
        t(x,y+56,c[0],18.5,600,ls=-0.1)
        t(x,y+84,c[1],15); t(x,y+106,c[2],15)
    pass
a(f'<line x1="{X0+CW}" x2="{X0+CW}" y1="{Y0-6}" y2="{Y0+3*RH+6}" stroke="{RULE}"/>')
[ (a(f'<circle cx="{X0+CW}" cy="{Y0+RH*k+74}" r="14" fill="#fff" stroke="{RULE}"/>'), t(X0+CW,Y0+RH*k+80,"→",17,anchor="middle")) for k in range(3)]
a(f'<line x1="{X0}" x2="{X0+2*CW}" y1="{Y0+3*RH+6}" y2="{Y0+3*RH+6}" stroke="{INK}" stroke-width="1.2"/>')
t(X0+32,Y0+3*RH+44,"→  Each shift moves the explanation of the AI race from actors to the structure that selects and drives them",13)
P=["Most commentary on the AI race fixates on two national administrations, the US and China, and their respective presidents and ideologies. World-systems analysis, as pioneered by Wallerstein, shifts the perspective in three ways.",
"First, it takes the *world-system* as the unit of analysis, rather than nation-states or individuals. Second, it reads history through *critical political economy*, making the logic of wealth and power explicit rather than treating capitalism as a neutral background. Third, it is *reflexive*: it positions the analyst and other agents within the system, which is critical to seeing the AI race as a social construction of technology, geopolitics and game theory."]
s,end=paras(P,60,Y0+3*RH+125,960)
o+=s; H=int(end+20); o.append('</svg>')
o=[l.replace('HH',str(H)) for l in o]
finish(o,'three-perspective-shifts',W,H)
