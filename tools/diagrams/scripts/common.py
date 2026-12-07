import re,base64
from PIL import ImageFont
INK="#151515"; RULE="#d6d6d1"; RED="#c8402f"; AMB="#d39222"; GRN="#3a8f55"
COL={'r':RED,'a':AMB,'g':GRN}
_f=ImageFont.truetype('/root/.fonts/InterTight.ttf',175); _f.set_variation_by_name('Regular')
def w(t): return _f.getlength(t)/10
def tokens(p):
    out=[]
    for m in re.finditer(r'\*([^*]+)\*|\{(\w):([^}]+)\}|([^*{]+)',p):
        if m.group(1): st=('i',None); t=m.group(1)
        elif m.group(2): st=(None,COL[m.group(2)]); t=m.group(3)
        else: st=(None,None); t=m.group(4)
        for part in re.split(r'(\s+)',t):
            if part: out.append((part,st))
    return out
def esc(t): return t.replace('&','&amp;').replace('<','&lt;')
def paras(PARAS,x,y0,maxw,FS=17.5,lh=28,gap=18):
    svg=[];y=y0
    for p in PARAS:
        line=[];lw=0
        def flush(line,y):
            while line and line[-1][0].isspace(): line.pop()
            s=''
            for t,(it,c) in line:
                at=(' font-style="italic"' if it else '')+(f' fill="{c}"' if c else '')
                s+=f'<tspan{at}>{esc(t)}</tspan>' if at else esc(t)
            svg.append(f'<text x="{x}" y="{y}" font-size="{FS}" fill="{INK}" xml:space="preserve">{s}</text>')
        for t,st in tokens(p):
            tw=w(t)
            if not t.isspace() and lw+tw>maxw and line:
                flush(line,y); y+=lh; line=[]; lw=0
            if t.isspace() and not line: continue
            line.append((t,st)); lw+=tw
        if line: flush(line,y)
        y+=lh+gap
    return svg,y
def finish(o,name,W,H):
    svg="\n".join(o)
    b=base64.b64encode(open('/root/.fonts/InterTight.ttf','rb').read()).decode()
    svg=svg.replace('>', f'><style>@font-face{{font-family:"Inter Tight";src:url(data:font/ttf;base64,{b});}}</style>',1)
    open(name+'.svg','w').write(svg)
    import subprocess; subprocess.run(['rsvg-convert','-w',str(W*3),'-b','white',name+'.svg','-o',name+'.png'],check=True)
