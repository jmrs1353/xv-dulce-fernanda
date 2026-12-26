import math,cairosvg
DEFS='''<defs><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".5" stop-color="#cfe9ff" stop-opacity=".4"/><stop offset="1" stop-color="#8fc3f0" stop-opacity=".7"/></linearGradient><linearGradient id="gd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d6"/><stop offset="1" stop-color="#d9b65e"/></linearGradient><filter id="gw" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter><symbol id="st" viewBox="-10 -10 20 20"><path d="M0-10C1-2 2-1 10 0C2 1 1 2 0 10C-1 2-2 1-10 0C-2-1-1-2 0-10Z" fill="#fff"/></symbol></defs>'''
def sp(lst): return '<g filter="url(#gw)">'+''.join(f'<use href="#st" x="{x}" y="{y}" width="{s}" height="{s}"/>' for x,y,s in lst)+'</g>'
def dots(lst,c): return f'<g fill="{c}">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in lst)+'</g>'
D1=dots([(30,40,1.4),(196,46,1.5),(40,130,1.2),(186,128,1.3),(100,14,1.1),(150,20,1.2)],'#f6e7b3')
# 1 tiara
tiara=f'''<path d="M14 128C60 142 160 142 206 124" fill="none" stroke="#f6e7b3" stroke-width="2" stroke-linecap="round" stroke-dasharray="0.5 8" filter="url(#gw)"/>
<g filter="url(#gw)"><path d="M40 112L58 82L74 104L92 62L110 26L128 62L146 104L162 82L180 112Q110 98 40 112Z" fill="url(#gl)" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M38 112Q110 97 182 112L180 122Q110 108 40 122Z" fill="url(#gd)" stroke="#fff" stroke-width="1.5"/>
<path d="M74 104Q92 84 110 92Q128 84 146 104" fill="none" stroke="#fff" stroke-width="1.5" opacity=".8"/>
<circle cx="110" cy="60" r="7" fill="#a3d2f6" stroke="#fff" stroke-width="2"/><circle cx="92" cy="82" r="4" fill="#dff1ff" stroke="#fff"/><circle cx="128" cy="82" r="4" fill="#dff1ff" stroke="#fff"/><circle cx="60" cy="98" r="3.5" fill="#a3d2f6" stroke="#fff"/><circle cx="160" cy="98" r="3.5" fill="#a3d2f6" stroke="#fff"/>
<g fill="#fff">{''.join(f'<circle cx="{x}" cy="{y}" r="1.6"/>' for x,y in [(60,117),(80,114),(100,112),(120,112),(140,114),(160,117)])}</g></g>
{sp([(100,2,20),(30,60,16),(176,52,14),(150,30,9),(60,30,9),(104,120,10)])}{D1}'''
# 2 wand
cx,cy,R,r=150,42,26,11
pts=' '.join(f'{cx+(R if i%2==0 else r)*math.sin(i*math.pi/5):.1f},{cy-(R if i%2==0 else r)*math.cos(i*math.pi/5):.1f}' for i in range(10))
wand=f'''<path d="M150 42C180 60 200 90 190 118S140 140 110 132" fill="none" stroke="#f6e7b3" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="1 7" filter="url(#gw)"/>
<path d="M150 42C170 70 176 96 160 116" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="0.5 9"/>
<g filter="url(#gw)"><path d="M44 132L140 52" stroke="#fff" stroke-width="5" stroke-linecap="round"/><path d="M44 132L70 110" stroke="url(#gd)" stroke-width="7" stroke-linecap="round"/>
<polygon points="{pts}" fill="url(#gl)" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/><circle cx="150" cy="42" r="4" fill="#fff"/></g>
{sp([(176,8,20),(112,14,12),(196,70,14),(178,124,12),(130,96,9),(92,60,10)])}{D1}'''
# 3 carriage
carr=f'''<path d="M6 132C50 146 120 144 160 124S214 80 196 40" fill="none" stroke="#f6e7b3" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="1 7" filter="url(#gw)"/>
<g filter="url(#gw)"><path d="M110 44C150 44 168 64 166 88C164 108 144 116 110 116C76 116 56 108 54 88C52 64 70 44 110 44Z" fill="url(#gl)" stroke="#fff" stroke-width="2.2"/>
<path d="M110 44C94 60 92 100 110 116M110 44C126 60 128 100 110 116M110 44C76 56 70 100 84 114M110 44C144 56 150 100 136 114" fill="none" stroke="#fff" stroke-width="1.3" opacity=".8"/>
<path d="M98 66Q110 52 122 66V88H98Z" fill="#5f9bd6" fill-opacity=".6" stroke="url(#gd)" stroke-width="2"/>
<path d="M110 44C106 34 112 26 120 28C116 32 114 38 110 44Z" fill="url(#gd)" stroke="#fff" stroke-width="1"/><path d="M104 36C96 30 98 20 106 22" fill="none" stroke="#f6e7b3" stroke-width="2" stroke-linecap="round"/>
<path d="M58 112H162" stroke="url(#gd)" stroke-width="3" stroke-linecap="round"/>
<circle cx="76" cy="124" r="14" fill="none" stroke="#fff" stroke-width="2.2"/><circle cx="146" cy="124" r="14" fill="none" stroke="#fff" stroke-width="2.2"/>
{''.join(f'<path d="M{c} 124l{14*math.cos(a):.1f} {14*math.sin(a):.1f}" stroke="#fff" stroke-width="1.2"/>' for c in (76,146) for a in [i*math.pi/4 for i in range(8)])}
<circle cx="76" cy="124" r="3" fill="url(#gd)"/><circle cx="146" cy="124" r="3" fill="url(#gd)"/></g>
{sp([(170,14,20),(30,40,14),(186,64,12),(40,92,10),(130,20,9)])}{D1}'''
open('opts.py','w').write(repr({'tiara':tiara,'wand':wand,'carr':carr,'DEFS':DEFS}))
def one(body): return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 220 150">{DEFS}{body}</svg>'
for n,b in [('1',tiara),('2',wand),('3',carr)]:
    open(n+'.svg','w').write(one(b))
labels=['1. Corona de cristal','2. Varita mágica','3. Carruaje de calabaza']
big=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 230"><defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f2a5c"/><stop offset="1" stop-color="#5d9ad6"/></linearGradient></defs><rect width="720" height="230" fill="url(#bg)"/>'
for i,b in enumerate([tiara,wand,carr]):
    big+=f'<svg x="{10+i*235}" y="10" width="220" height="150" viewBox="0 0 220 150">{DEFS.replace("id=\"","id=\"p%d"%i).replace("url(#","url(#p%d"%i).replace("href=\"#","href=\"#p%d"%i)}{b.replace("url(#","url(#p%d"%i).replace("href=\"#","href=\"#p%d"%i)}</svg><text x="{120+i*235}" y="205" fill="#fff" font-family="Georgia" font-size="19" text-anchor="middle">{labels[i]}</text>'
big+='</svg>'
open('big.svg','w').write(big)
cairosvg.svg2png(url='big.svg',write_to='big.png',output_width=1440)
