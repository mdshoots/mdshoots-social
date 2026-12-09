# CMM Sitework — house style (matches "Full Site Package" reference in img/):
# near-black base, heavy slab headline (white + orange), letter-spaced kickers with orange dash,
# dashed-circle callouts + dark label chips with orange left rule, corner frame brackets,
# service grid with orange ticks, logo bottom-left + italic tagline, orange->red rule.
import os
D = os.path.dirname(os.path.abspath(__file__)) + '/'
I = 'file://' + D + 'img/'
G = '/usr/share/fonts/truetype/google-fonts/ofl/'
OR, RED, INK = '#eb8123', '#d0202e', '#0e0d0c'

CSS = f"""
@font-face{{font-family:SL;src:url('file://{G}bitter/Bitter[wght].ttf');font-weight:100 900}}
@font-face{{font-family:RU;src:url('file://{G}roboto/Roboto[wdth,wght].ttf');font-weight:100 900;font-stretch:62.5% 100%}}
@font-face{{font-family:RI;src:url('file://{G}roboto/Roboto-Italic[wdth,wght].ttf');font-style:italic;font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;background:{INK};color:#fff;-webkit-font-smoothing:antialiased}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.a{{position:absolute}}
.h{{font-family:SL;font-weight:900;text-transform:uppercase;line-height:.92;letter-spacing:-.02em}}
.k{{font-family:RU;font-weight:700;text-transform:uppercase;letter-spacing:.3em;font-size:16px}}
.gt{{background:linear-gradient(100deg,#f59a2c 0%,{OR} 45%,{RED} 115%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.dash{{display:inline-block;width:30px;height:3px;background:linear-gradient(90deg,{OR},{RED});vertical-align:middle;margin-right:16px}}
.chip{{font-family:RU;font-weight:700;text-transform:uppercase;letter-spacing:.24em;font-size:15px;background:rgba(14,13,12,.88);padding:11px 16px;border-left:3px solid {OR};white-space:nowrap}}
"""

def page(b): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c">{b}</div></body></html>'
def grad(css): return f'<div class="a" style="inset:0;background:{css}"></div>'

def ring(cx, cy, r, col=OR):
    return f'<svg class="a" style="left:0;top:0" width="1080" height="1350"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="11 8"/></svg>'
def leader(pts, end_dot=True):
    p = ' '.join(f'{x},{y}' for x, y in pts); x, y = pts[-1] if end_dot else pts[0]
    return f'<svg class="a" style="left:0;top:0" width="1080" height="1350"><polyline points="{p}" fill="none" stroke="rgba(255,255,255,.85)" stroke-width="1.6"/><circle cx="{pts[0][0]}" cy="{pts[0][1]}" r="4" fill="#fff"/></svg>'
def dot(x, y): return f'<svg class="a" style="left:0;top:0" width="1080" height="1350"><circle cx="{x}" cy="{y}" r="8" fill="{OR}" stroke="#fff" stroke-width="2.5"/></svg>'
def chip(t, x, y, right=False):
    pos = f'right:{x}px' if right else f'left:{x}px'
    return f'<div class="a chip" style="{pos};top:{y}px">{t}</div>'
def frame(x1, y1, x2, y2, L=34):
    s = 'stroke="rgba(255,255,255,.75)" stroke-width="2" fill="none"'
    return f'''<svg class="a" style="left:0;top:0" width="1080" height="1350">
<polyline points="{x1},{y1+L} {x1},{y1} {x1+L},{y1}" {s}/><polyline points="{x2-L},{y1} {x2},{y1} {x2},{y1+L}" {s}/>
<polyline points="{x1},{y2-L} {x1},{y2} {x1+L},{y2}" {s}/><polyline points="{x2-L},{y2} {x2},{y2} {x2},{y2-L}" {s}/></svg>'''
def grid(items, x=60, y=1086, cw=240):
    out = []
    for i, t in enumerate(items):
        lx = x + i * cw
        out.append(f'<div class="a" style="left:{lx}px;top:{y}px;width:22px;height:3px;background:linear-gradient(90deg,{OR},{RED})"></div>'
                   f'<div class="a" style="left:{lx}px;top:{y+16}px;font-family:RU;font-weight:700;font-size:18px;letter-spacing:.06em;line-height:1.2;text-transform:uppercase">{t}</div>')
        if i: out.append(f'<div class="a" style="left:{lx-18}px;top:{y}px;width:1px;height:56px;background:rgba(255,255,255,.2)"></div>')
    return ''.join(out)
def footer(tag):
    return f'''<div class="a" style="left:60px;top:1196px;width:960px;height:1px;background:rgba(255,255,255,.18)"></div>
<img class="a" src="{I}logo_crop.png" style="left:56px;top:1212px;width:264px">
<div class="a" style="right:60px;top:1236px;width:420px;text-align:right;font-family:RI;font-style:italic;font-weight:300;font-size:20px;line-height:1.4;color:rgba(255,255,255,.86)">{tag}</div>
<div class="a" style="left:60px;top:1322px;width:960px;height:3px;background:linear-gradient(90deg,{OR},{RED})"></div>'''

# photo is shifted down 40px; positions are in canvas px
DX1, DY1, TX1, TY1, T2X, T2Y, EX, EY = 721, 740, 978, 530, 990, 745, 420, 700
D_ = {}
D_['01_septic-install'] = page(f'''
<img class="a" src="{I}septic.jpg" style="left:0;top:40px;width:1080px;height:1350px;object-fit:cover">
{grad(f'linear-gradient(180deg,{INK} 0%,rgba(14,13,12,.92) 14%,rgba(14,13,12,.55) 24%,rgba(14,13,12,.05) 36%,rgba(14,13,12,0) 58%,rgba(14,13,12,.7) 70%,{INK} 77%)')}
{grad('radial-gradient(90% 60% at 60% 48%,rgba(235,129,35,.10),rgba(0,0,0,0) 60%)')}
<div class="a k" style="left:60px;top:48px"><span class="dash"></span>From Dig-Out to Final Grade</div>
<div class="a h" style="left:56px;top:82px;font-size:128px">Septic</div>
<div class="a h gt" style="left:56px;top:196px;font-size:128px;padding-right:10px">Systems</div>
<div class="a k" style="left:60px;top:340px;font-size:17px"><span class="dash" style="width:22px;background:{RED}"></span>Install in Progress</div>
<div class="a k" style="right:44px;top:343px;font-size:13px;color:rgba(255,255,255,.7)">Aerial View</div>
{frame(40, 372, 1040, 960)}
{ring(DX1, DY1, 86)}
{leader([(DX1, DY1+86), (DX1, 900)])}
{chip('Leaching Ring', 560, 884)}
{ring(TX1, TY1, 74, '#fff')}
{leader([(TX1, TY1-74), (TX1, 420)])}
{chip('Septic Tank', 40, 404, right=True)}
{ring(T2X, T2Y, 80)}
{leader([(T2X, T2Y+80), (T2X, 840)])}
{chip('Leaching Pool', 40, 832, right=True)}
{dot(EX, EY)}
{leader([(EX, EY), (EX, 900)])}
{chip('Excavation', 300, 884)}
{grid(['Excavation', 'Septic<br>Tanks', 'Leaching<br>Rings', 'Backfill +<br>Grading'])}
{footer('Complete septic installs, from the first dig to the final grade.')}
''')

if __name__ == '__main__':
    for k, v in D_.items():
        open(D + f'html/{k}.html', 'w').write(v); print(k)
