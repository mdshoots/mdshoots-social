import os, math
D = '/home/claude/pc3/'; I = 'file://' + D + 'img/'
G = '/usr/share/fonts/truetype/google-fonts/ofl/'
BLK, GRA, SIL, OFF, RED = '#0b0c0e', '#1b1e22', '#b9bdc3', '#eeebe5', '#c8102e'
B = 12.5
CSS = f"""
@font-face{{font-family:FX;src:url('file://{G}firasans/FiraSans-BlackItalic.ttf');font-style:italic;font-weight:900}}
@font-face{{font-family:FS;src:url('file://{G}firasans/FiraSans-Regular.ttf');font-weight:400}}
@font-face{{font-family:FS;src:url('file://{G}firasans/FiraSans-Medium.ttf');font-weight:500}}
@font-face{{font-family:AP;src:url('file://{G}anonymouspro/AnonymousPro-Bold.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:725px;height:525px;overflow:hidden;background:{BLK};color:{OFF};-webkit-font-smoothing:antialiased}}
.c{{position:relative;width:725px;height:525px;overflow:hidden}}
.a{{position:absolute}} .full{{position:absolute;left:0;top:0;width:725px;height:525px}}
.hx{{font-family:FX;font-style:italic;font-weight:900;text-transform:uppercase;line-height:.9;letter-spacing:-.01em}}
.tag{{font-family:AP;font-weight:700;text-transform:uppercase;letter-spacing:.2em;font-size:7.6px}}
.body{{font-family:FS;font-size:10.6px;line-height:1.55;color:#d6d4cf}}
"""
MSG1 = 'Thank you for your continued trust, loyalty and partnership throughout 2026. We look forward to building another successful year together.'
MSG2 = 'From all of us at Rosemar Materials Group, we wish you and your families a happy, healthy and prosperous New Year.'

def striation(w, h, skew=-18, op=.5, fade='to right', dense=1.0):
    x, i, L = 0.0, 0, []
    pat = [(.7, 2.5), (.7, 2.5), (1.6, 8)]
    while x < w + h:
        lw, gap = pat[i % 3]; L.append(f'<rect x="{x:.1f}" y="-{h}" width="{lw}" height="{h*3}" fill="#eeebe5"/>'); x += (lw + gap) / dense; i += 1
    return f'<svg class="a" width="{w}" height="{h}" style="opacity:{op};-webkit-mask-image:linear-gradient({fade},#000,transparent)"><g transform="skewX({skew}) translate({h*math.tan(math.radians(-skew)):.0f},0)">{"".join(L)}</g></svg>'

def redline(x, y, w, th=5):
    return f'''<div class="a" style="left:{x}px;top:{y}px;width:{w}px"><div style="height:{th}px;background:linear-gradient(90deg,{RED},{RED} 70%,rgba(200,16,46,0))"></div>
<div style="height:1.6px;margin-top:4px;background:repeating-linear-gradient(90deg,rgba(238,235,229,.85) 0 17px,transparent 17px 28px);-webkit-mask-image:linear-gradient(90deg,#000 50%,transparent)"></div></div>'''

def ticks(x, y, w, n=24, op=.6):
    s = ''.join(f'<line x1="{i*w/n:.1f}" y1="0" x2="{i*w/n:.1f}" y2="{7 if i%4==0 else 3.5}" stroke="#eeebe5" stroke-width=".8"/>' for i in range(n + 1))
    return f'<svg class="a" style="left:{x}px;top:{y}px;opacity:{op}" width="{w+2}" height="8">{s}</svg>'

def lydel_mark():
    return f'<div style="text-align:center;line-height:1"><div class="hx" style="font-size:22px;letter-spacing:.02em">Lydel</div><div class="tag" style="font-size:6.2px;letter-spacing:.42em;margin-top:3px;color:{SIL}">Asphalt</div></div>'

def logo_row(y, w=640):
    items = [f'<img src="{I}ei_white.png" style="height:30px">', f'<img src="{I}lydel_white.png" style="height:31px">',
             f'<img src="{I}rt28_white.png" style="height:38px">', f'<img src="{I}fh_white.png" style="height:25px">',
             f'<img src="{I}bam_white.png" style="height:28px">']
    sep = '<span style="width:1px;height:24px;background:rgba(238,235,229,.25);flex:none"></span>'
    return f'<div class="a" style="left:{362.5-w/2}px;top:{y}px;width:{w}px;height:38px;display:flex;align-items:center;justify-content:space-between">{sep.join(f"<div style=display:flex>{i}</div>" for i in items)}</div>'

def page(body, g=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c">{body}{g}</div></body></html>'

def guides(back):
    t = lambda v: v + B
    z = lambda x, y, w, h, lab, col: f'<div class="a" style="left:{t(x)}px;top:{t(y)}px;width:{w}px;height:{h}px;border:1.5px dashed {col};background:{col}22"><div style="font-family:FS;font-size:8px;color:{col};padding:3px 5px">{lab}</div></div>'
    g = f'<div class="full" style="border:{B}px solid rgba(255,0,180,.25)"></div><div class="a" style="left:{B}px;top:{B}px;width:700px;height:500px;border:1px dashed #ff00b4"></div><div class="a" style="left:{B+12.5}px;top:{B+12.5}px;width:675px;height:475px;border:1px dotted #00a2ff"></div>'
    if back:
        g += z(566, 14, 120, 98, 'POSTAGE', '#ff3b30') + z(262, 175, 410, 215, 'RECIPIENT ADDRESS', '#0a84ff') + z(225, 437.5, 475, 62.5, 'BARCODE CLEAR ZONE', '#30d158')
    return g

# ---------------- FRONT: three plants, one standard ----------------
def panel(i, img, name, town):
    w, sk = 290, 46                     # each panel, slanted edges
    x0 = -40 + i * 254
    return f'''<div class="a" style="left:{x0}px;top:0;width:{w}px;height:372px;clip-path:polygon({sk}px 0,{w}px 0,{w-sk}px 372px,0 372px);overflow:hidden">
<img src="{I}{img}.jpg" style="position:absolute;left:0;top:-10px;width:{w}px;height:392px;object-fit:cover">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,12,14,.55) 0%,rgba(11,12,14,0) 30%,rgba(11,12,14,.2) 60%,rgba(11,12,14,.95) 100%)"></div></div>
<div class="a tag" style="left:{x0+sk+14}px;top:{B+26}px;font-size:8px;color:{OFF};text-shadow:0 1px 6px rgba(0,0,0,.8)"><span style="display:inline-block;width:12px;height:2px;background:{RED};vertical-align:middle;margin-right:6px"></span>{name}<div style="color:{SIL};margin:4px 0 0 18px;letter-spacing:.16em;font-size:7px">{town}</div></div>'''

FRONT = f'''
<div class="full" style="background:{BLK}"></div>
{panel(0,'p_lydel','Lydel Asphalt','Brookhaven, NY')}
{panel(1,'p_east','East Island Asphalt','Speonk, NY')}
{panel(2,'p_rt28','Rt. 28 Material Supply','Kingston, NY')}
<div class="a" style="left:0;top:0;width:725px;height:372px;pointer-events:none">
 <svg width="725" height="372" style="position:absolute;left:0;top:0">{''.join(f'<line x1="{-40+i*254+290-0.5}" y1="0" x2="{-40+i*254+244-0.5}" y2="372" stroke="{RED}" stroke-width="2"/>' for i in range(2))}</svg></div>
<div class="a" style="left:0;top:276px;width:725px;height:249px;background:linear-gradient(180deg,rgba(11,12,14,0),#0b0c0e 34%)"></div>
<div class="a" style="left:0;top:336px;width:725px;height:150px">{striation(725,150,op=.16,fade='to left')}</div>
<img class="a" src="{I}rosemar_white.png" style="left:{725-B-26-118}px;top:{B+262}px;width:122px">
<div class="a hx" style="left:{B+24}px;top:{B+254}px;font-size:64px">Happy Holidays<span style="color:{RED}">.</span></div>
{redline(B+26, B+316, 290)}
<div class="a body" style="left:{B+26}px;top:{B+338}px;width:640px;font-size:10.8px">{MSG1} {MSG2}</div>
{ticks(B+26, B+388, 648, n=48, op=.35)}
{logo_row(B+404, 640)}
<div class="a tag" style="left:0;width:725px;top:{B+460}px;text-align:center;color:#7d8189;font-size:6.6px;letter-spacing:.32em">A Rosemar Materials Group Company Family · 2026</div>
'''

# ---------------- BACK: See you in 2027 ----------------
BACK = f'''
<div class="full" style="background:linear-gradient(160deg,#1b1e22,#0b0c0e 60%)"></div>
<div class="a" style="left:0;top:0;width:725px;height:525px">{striation(725,525,op=.08,fade='to left',dense=.7)}</div>
<div class="a" style="left:0;top:0;width:{B+300}px;height:525px;clip-path:polygon(0 0,100% 0,82% 100%,0 100%);overflow:hidden"><img src="{I}b_bot.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 40%"></div>
<div class="a" style="left:0;top:0;width:{B+300}px;height:525px;clip-path:polygon(0 0,100% 0,82% 100%,0 100%);background:linear-gradient(90deg,rgba(11,12,14,0) 55%,rgba(11,12,14,.55))"></div>
<svg class="a" style="left:0;top:0" width="725" height="525"><line x1="{B+300}" y1="0" x2="{(B+300)*.82}" y2="525" stroke="{RED}" stroke-width="2.4"/></svg>
<div class="a tag" style="left:{B+22}px;top:{B+452}px;font-size:7px;color:{OFF};text-shadow:0 1px 6px rgba(0,0,0,.9)"><span style="display:inline-block;width:12px;height:2px;background:{RED};vertical-align:middle;margin-right:6px"></span>Lydel Asphalt · Brookhaven, NY</div>
<div class="a tag" style="left:{B+330}px;top:{B+44}px;color:{SIL}"><span style="display:inline-block;width:16px;height:2px;background:{RED};vertical-align:middle;margin-right:7px"></span>Thank you for a great year</div>
<div class="a hx" style="left:{B+322}px;top:{B+66}px;font-size:76px;line-height:.9">See you<br>in <span style="color:{RED}">2027</span>.</div>
{redline(B+330, B+222, 300)}
<div class="a body" style="left:{B+330}px;top:{B+246}px;width:330px;font-size:11px">Here’s to another year of building Long Island and the Hudson Valley together. Happy holidays from our family to yours.</div>
{ticks(B+330, B+318, 340, n=34, op=.35)}
<img class="a" src="{I}rosemar_white.png" style="left:{B+330}px;top:{B+340}px;width:150px">
<div class="a" style="left:{B+330}px;top:{B+404}px;width:345px;height:1px;background:rgba(238,235,229,.18)"></div>
<div class="a" style="left:{B+330}px;top:{B+418}px;width:345px;height:34px;display:flex;align-items:center;justify-content:space-between">
<img src="{I}ei_white.png" style="height:21px"><img src="{I}lydel_white.png" style="height:23px"><img src="{I}rt28_white.png" style="height:30px"><img src="{I}fh_white.png" style="height:18px"><img src="{I}bam_white.png" style="height:21px"></div>
'''

os.makedirs(D + 'html', exist_ok=True)
for k, v in [('front', FRONT), ('back', BACK)]:
    open(D + f'html/{k}.html', 'w').write(page(v))
    open(D + f'html/{k}_GUIDES.html', 'w').write(page(v, guides(k == 'back')))
print('ok')
