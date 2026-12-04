import os, math
D = '/home/claude/fh/'
I = 'file://' + D + 'img/'
G = '/usr/share/fonts/truetype/google-fonts/ofl/'
NAVY, DEEP, CHAR, GRAY, RED = '#003177', '#00163a', '#1b1f25', '#9aa1ab', '#e0141c'

CSS = f"""
@font-face{{font-family:RC;src:url('file://{G}roboto/Roboto-Italic[wdth,wght].ttf');font-style:italic;font-weight:100 900;font-stretch:62.5% 100%}}
@font-face{{font-family:RU;src:url('file://{G}roboto/Roboto[wdth,wght].ttf');font-weight:100 900;font-stretch:62.5% 100%}}
@font-face{{font-family:AB;src:url('file://{G}archivoblack/ArchivoBlack-Regular.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;background:{DEEP};font-family:Inter,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.a{{position:absolute}}
.bg{{position:absolute;inset:0;width:1080px;height:1350px;object-fit:cover}}
.h{{font-family:RC;font-style:italic;font-weight:900;font-stretch:75%;text-transform:uppercase;line-height:.84;letter-spacing:-.005em}}
.n{{font-family:AB;transform:skewX(-11deg);transform-origin:left bottom;line-height:.8;letter-spacing:-.04em}}
.k{{font-family:Inter;font-weight:700;font-size:15px;letter-spacing:.28em;text-transform:uppercase}}
.b{{font-family:Inter;font-weight:500;font-size:22px;line-height:1.35}}
.sub{{font-family:RU;font-weight:600;font-stretch:80%;text-transform:uppercase;letter-spacing:.06em}}
.red{{color:{RED}}}
.spec{{display:flex;gap:14px;align-items:center;font-family:Inter;font-weight:600;font-size:21px;letter-spacing:.01em}}
.tick{{width:22px;height:4px;background:{RED};transform:skewX(-20deg);flex:none}}
.rule{{height:2px;background:rgba(255,255,255,.55)}}
"""

def sig(w, h, skew=-22, solid=4, w0=70, ratio=.72, gap0=12, ggrow=1.18, n=16, color=NAVY, flip=False, op=1.0, start_op=1.0):
    """Signature: parallel slanted bands, solid navy -> progressively thinner, fading lines."""
    rects, x, gw = [], 0.0, gap0
    for i in range(n):
        if i < solid:
            bw = w0; o = start_op
        else:
            k = i - solid + 1
            bw = max(1.6, w0 * ratio ** k)
            o = start_op * max(.08, 1 - k / (n - solid + 1))
        rects.append(f'<rect x="{x:.1f}" y="-{h}" width="{bw:.1f}" height="{h*3}" fill="{color}" fill-opacity="{o:.3f}"/>')
        x += bw + (gw if i >= solid - 1 else 6)
        if i >= solid - 1: gw *= ggrow
    tf = f'skewX({skew})'
    if flip: tf = f'translate({w},0) scale(-1,1) ' + tf
    return f'<svg class="a" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="opacity:{op};overflow:hidden"><g transform="{tf} translate({h*math.tan(math.radians(-skew)) if skew<0 else 0:.0f},0)">{"".join(rects)}</g></svg>'

def logo(w, x, y, extra=''):
    return f'<img class="a" src="{I}logo_rev.png" style="left:{x}px;top:{y}px;width:{w}px;{extra}">'

def foot(*args, **kw):
    # white title bar with original-color logo + prominent phone
    return f'''<div class="a" style="left:0;top:1120px;width:1080px;height:230px;background:linear-gradient(180deg,rgba(255,255,255,0) 0%,rgba(255,255,255,.18) 45%,rgba(255,255,255,0) 46%)"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1350px;background:#fff;clip-path:polygon(0 1238px,1080px 1206px,1080px 1350px,0 1350px)"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1350px;background:{RED};clip-path:polygon(0 1232px,1080px 1200px,1080px 1206px,0 1238px)"></div>
<img class="a" src="{I}logo_orig.png" style="left:56px;top:1258px;width:196px">
<div class="a" style="left:282px;top:1290px;font-family:Inter;font-weight:600;font-size:14px;letter-spacing:.16em;text-transform:uppercase;color:{CHAR}">19 Stiriz Rd &nbsp;·&nbsp; Brookhaven, NY 11719</div>
<div class="a" style="right:56px;top:1250px;text-align:right;color:{NAVY}"><div class="k" style="font-size:12px;color:{RED};letter-spacing:.3em">Call today</div><div style="font-family:RC;font-style:italic;font-weight:900;font-stretch:75%;font-size:50px;line-height:1;letter-spacing:.01em;margin-top:4px">631-714-1775</div></div>'''

def page(body, extra=''):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{extra}</style></head><body><div class="c">{body}</div></body></html>'

def specs(items, x, y, gap=46, size=21, w=520):
    return ''.join(f'<div class="a spec" style="left:{x}px;top:{y+i*gap}px;width:{w}px;font-size:{size}px"><span class="tick"></span>{t}</div>' for i, t in enumerate(items))

def grad(css, z=''):
    return f'<div class="a" style="inset:0;background:{css};{z}"></div>'

def grain(op=.10):
    return f'<svg class="a" width="1080" height="1350" style="inset:0;opacity:{op};mix-blend-mode:overlay"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="1080" height="1350" filter="url(#g)"/></svg>'

def halftone(x, y, w, h, op=.35, step=14, rot=-22, fade='to right'):
    pid = f'ht{x}{y}'
    return f'''<svg class="a" style="left:{x}px;top:{y}px;opacity:{op};-webkit-mask-image:linear-gradient({fade},#000,transparent)" width="{w}" height="{h}">
<defs><pattern id="{pid}" width="{step}" height="{step}" patternUnits="userSpaceOnUse" patternTransform="rotate({rot})"><circle cx="{step/2}" cy="{step/2}" r="{step*.26}" fill="#fff"/></pattern></defs><rect width="{w}" height="{h}" fill="url(#{pid})"/></svg>'''

def tech(x1, y1, x2, y2, label, side='r', col='#fff'):
    pos = f'left:{x2+8}px' if side=='r' else f'right:{1080-x2+8}px'
    return f'''<svg class="a" style="left:0;top:0" width="1080" height="1350"><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-width="1.6"/><circle cx="{x1}" cy="{y1}" r="9" fill="none" stroke="#fff" stroke-width="2"/><circle cx="{x1}" cy="{y1}" r="3" fill="{RED}"/></svg>
<div class="a k" style="{pos};top:{y2-17}px;font-size:14px;letter-spacing:.2em;background:rgba(0,22,58,.88);padding:9px 12px;border-left:3px solid {RED}">{label}</div>'''
def _old_tech(x1, y1, x2, y2, label, side='r', col='#fff'):
    # thin technical callout: dot -> angled leader -> label
    tx = x2 + (12 if side == 'r' else -12)
    anchor = 'start' if side == 'r' else 'end'
    return f'''<svg class="a" style="left:0;top:0" width="1080" height="1350"><circle cx="{x1}" cy="{y1}" r="7" fill="none" stroke="{col}" stroke-width="2"/><circle cx="{x1}" cy="{y1}" r="2.5" fill="{RED}"/>
<polyline points="{x1},{y1} {x2-(0 if side=='r' else 0)},{y2}" stroke="{col}" stroke-width="1.6" fill="none"/>
<text x="{tx}" y="{y2+6}" text-anchor="{anchor}" font-family="Inter" font-weight="700" font-size="16" letter-spacing="3" fill="{col}">{label}</text></svg>'''

D_ = {}

# 01 — C33 APPROVED SAND: giant C33 masked behind falling sand, spec stack lower right
D_['01_c33-approved-sand'] = page(f'''
<img class="bg" src="{I}d01.jpg">
{grad('linear-gradient(180deg,rgba(0,22,58,.0) 0%,rgba(0,22,58,.0) 45%,rgba(0,22,58,.82) 80%,rgba(0,22,58,.96) 100%)')}
<div class="a h" style="left:30px;top:60px;font-size:560px;color:#fff;letter-spacing:-.03em">C33</div>
<img class="bg" src="{I}d01_fg.png">
{grad('linear-gradient(180deg,rgba(0,22,58,.0) 55%,rgba(0,22,58,.78) 82%,rgba(0,22,58,.95) 100%)')}
{sig(520, 520, skew=-24, solid=3, w0=54, n=15, flip=True, op=.92).replace('class="a"', 'class="a" style="right:0;top:0;opacity:.0"') if False else ''}
<div class="a" style="left:60px;top:48px" ><span class="k" style="color:{NAVY};background:#fff;padding:9px 14px">NYSDOT Approved</span></div>
<div class="a h" style="left:60px;top:930px;font-size:132px">Approved<br><span style="color:#fff">Sand.</span></div>
<div class="a" style="left:60px;top:1188px;width:260px;height:6px;background:{RED};transform:skewX(-20deg)"></div>
{specs(['NYSDOT approved','Ideal for backfill &amp; utility work','Consistent, clean gradation'], 620, 1008, gap=52, w=420)}
<div class="a rule" style="left:620px;top:986px;width:400px"></div>
{foot(1282)}
''')

# 02 — FINE SAND: photo top, charcoal base with diagonal cut, headline straddles
D_['02_fine-sand'] = page(f'''
<img class="bg" src="{I}d02.jpg" style="height:1350px">
<div class="a" style="left:0;top:0;width:1080px;height:1350px;background:{CHAR};clip-path:polygon(0 1010px,1080px 880px,1080px 1350px,0 1350px)"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1350px;background:{NAVY};clip-path:polygon(0 1000px,1080px 870px,1080px 884px,0 1014px)"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1350px;clip-path:polygon(0 1010px,1080px 880px,1080px 1350px,0 1350px)">{halftone(0,880,1080,470,op=.12,step=12,fade='to left')}</div>
<div class="a h" style="left:52px;top:772px;font-size:270px;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.35)">Fine</div>
<div class="a h" style="left:470px;top:960px;font-size:250px;color:transparent;-webkit-text-stroke:3px rgba(255,255,255,.9)">Sand</div>
<div class="a sub" style="left:60px;top:1040px;font-size:30px;line-height:1.25">Smooth. Screened.<br><span class="red">Ready to spread.</span></div>
{specs(['Great for bedding &amp; leveling','Easy to spread and compact'], 60, 1128, gap=40, size=20)}
<div class="a k" style="right:60px;top:60px;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.4)">Freehaven Materials &nbsp;/&nbsp; Brookhaven NY</div>
{foot(1290, w=960)}
''')

# 03 — 3/4" CRUSHED: duotone navy tower in slanted window, giant numerals left
D_['03_three-quarter-crushed'] = page(f'''
<div class="a" style="inset:0;background:linear-gradient(160deg,{DEEP},#000814)"></div>
{sig(1080,1350,skew=-14,solid=5,w0=46,ratio=.78,gap0=10,ggrow=1.12,n=22,color=NAVY,op=.55)}
<div class="a" style="left:430px;top:0;width:650px;height:1350px;clip-path:polygon(170px 0,650px 0,650px 1350px,0 1350px);overflow:hidden">
  <img src="{I}d03.jpg" style="position:absolute;left:-330px;top:0;width:1080px;height:1350px;filter:grayscale(.25) contrast(1.1)">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,49,119,.15),rgba(0,22,58,.55) 70%,rgba(0,22,58,.95));mix-blend-mode:multiply"></div>
</div>
<div class="a" style="left:430px;top:0;width:8px;height:1350px;background:{RED};clip-path:polygon(170px 0,178px 0,8px 1350px,0 1350px);width:180px"></div>
<div class="a n" style="left:44px;top:250px;font-size:212px;color:#fff;white-space:nowrap">3/4<span style="color:{RED}">"</span></div>
<div class="a h" style="left:56px;top:560px;font-size:118px">Crushed<br>Natural<br><span style="color:transparent;-webkit-text-stroke:2px #fff">LI Stone</span></div>
<div class="a rule" style="left:60px;top:930px;width:360px"></div>
{specs(['Angular for strong compaction','Excellent base material','Locks in place under load'], 60, 960, gap=50, size=21, w=440)}
<div class="a sub" style="left:60px;top:1140px;font-size:46px;letter-spacing:.02em;font-style:italic">Strength in every load.</div>
{foot()}
''')

# 04 — 5/8" CRUSHED: numerals run off right edge, masked behind gantry/stacker
D_['04_five-eighths-crushed'] = page(f'''
<img class="bg" src="{I}d04.jpg">
<div class="a n" style="left:400px;top:430px;font-size:340px;color:#fff;white-space:nowrap;opacity:.97">5/8<span style="color:{RED};font-size:.7em">"</span></div>
<img class="bg" src="{I}d04_fg.png">
{grad('linear-gradient(0deg,rgba(0,22,58,1) 0%,rgba(0,22,58,.92) 28%,rgba(0,22,58,.0) 58%)')}
<div class="a" style="left:0;top:770px;width:1080px;height:300px">{sig(1080,300,skew=-30,solid=2,w0=120,ratio=.7,gap0=14,n=16,op=.85,flip=True)}</div>
<div class="a k" style="left:60px;top:800px;color:{GRAY}">Mid-size crushed stone</div>
<div class="a h" style="left:56px;top:850px;font-size:122px;white-space:nowrap">Crushed Natural<br>LI Stone.</div>
{specs(['Strong interlock'], 60, 1150, gap=0, size=20)}<div class="a spec" style="left:300px;top:1150px;font-size:20px"><span class="tick"></span>Ideal for sub-base layers</div>

{foot(1292)}
''')

# 05 — 3/8" CRUSHED: split; top angled photo window, bottom navy w/ outline+solid numerals
D_['05_three-eighths-crushed'] = page(f'''
<div class="a" style="inset:0;background:{DEEP}"></div>
<div class="a" style="left:0;top:0;width:1080px;height:760px;clip-path:polygon(0 0,1080px 0,1080px 640px,0 760px);overflow:hidden"><img src="{I}d05.jpg" style="width:1080px;height:1350px;margin-top:-260px"></div>
{grad('linear-gradient(180deg,rgba(0,22,58,.35),transparent 30%)')}
<div class="a" style="left:0;top:0;width:1080px;height:1350px;clip-path:polygon(0 760px,1080px 640px,1080px 1350px,0 1350px)">{sig(1080,1350,skew=-20,solid=3,w0=40,ratio=.8,n=24,color='#0a3f8f',op=.5)}</div>
<div class="a" style="left:0;top:0;width:1080px;height:1350px;background:{RED};clip-path:polygon(0 760px,1080px 640px,1080px 646px,0 766px)"></div>
<div class="a n" style="left:50px;top:520px;font-size:330px;color:#fff;text-shadow:0 20px 50px rgba(0,0,0,.35)">3/8<span style="color:{RED}">"</span></div>
<div class="a h" style="left:60px;top:900px;font-size:84px;white-space:nowrap">Crushed Natural LI Stone</div>
<div class="a rule" style="left:60px;top:1020px;width:960px;opacity:.35"></div>
<div class="a" style="left:60px;top:1050px;display:flex;gap:56px">
 <div><div class="k" style="color:{GRAY};font-size:13px">Profile</div><div class="sub" style="font-size:34px;margin-top:6px">Fine crushed</div></div>
 <div><div class="k" style="color:{GRAY};font-size:13px">Performance</div><div class="sub" style="font-size:34px;margin-top:6px">Tight compaction</div></div>
 <div><div class="k" style="color:{GRAY};font-size:13px">Finish</div><div class="sub" style="font-size:34px;margin-top:6px">Smooth surface</div></div>
</div>
<div class="a k" style="left:60px;top:50px;background:{NAVY};padding:9px 14px">Produced in Brookhaven, Long Island</div>
{foot(1280, logo_w=150)}
''')

# 06 — OVERSIZED: heavy-duty loader, giant stacked word bleeding off left edge
D_['06_oversized-natural'] = page(f'''
<img class="bg" src="{I}d06.jpg">
{grad('linear-gradient(90deg,rgba(0,22,58,.95) 0%,rgba(0,22,58,.75) 38%,rgba(0,22,58,.05) 72%)')}
{grad('linear-gradient(0deg,rgba(0,0,0,.85),transparent 35%)')}
<div class="a" style="left:-60px;top:0;width:520px;height:1350px">{sig(520,1350,skew=-12,solid=1,w0=150,ratio=.68,gap0=16,ggrow=1.25,n=12,op=.75)}</div>
<div class="a h" style="left:-24px;top:70px;font-size:250px;line-height:.8">Over<br>sized</div>
<div class="a h" style="left:60px;top:500px;font-size:84px;line-height:.9">Natural<br>LI Stone.</div>
<div class="a" style="left:60px;top:700px;width:200px;height:6px;background:{RED};transform:skewX(-20deg)"></div>
<div class="a sub" style="left:60px;top:740px;font-size:30px;line-height:1.3;width:420px">Large, durable stone for heavy-duty site applications.</div>
{specs(['Excellent for erosion control','Large &amp; durable','Heavy-duty applications'], 60, 1040, gap=50)}
{foot(1292, w=700)}
''')

# 07 — 1–2" NATURAL: wash spray full-bleed, giant numerals bottom-left on band pattern
D_['07_mission-statement'] = page(f'''
<img class="bg" src="{I}d07.jpg">
{grad('linear-gradient(180deg,rgba(0,22,58,.55) 0%,rgba(0,22,58,.25) 30%,rgba(0,22,58,.88) 58%,rgba(0,22,58,.98) 100%)')}
<div class="a" style="left:0;top:520px;width:1080px;height:830px">{sig(1080,830,skew=-22,solid=5,w0=34,ratio=.82,n=26,op=.45)}</div>
<div class="a k" style="left:60px;top:60px;display:flex;align-items:center;gap:14px"><span style="width:12px;height:12px;background:{RED};display:inline-block;transform:skewX(-15deg)"></span>Our Mission</div>
<div class="a h" style="left:56px;top:110px;font-size:150px;line-height:.82">Reclaim.<br>Refine.<br>Rebuild.</div>
<div class="a" style="left:60px;top:640px;width:120px;height:6px;background:{RED};transform:skewX(-20deg)"></div>
<div class="a" style="left:60px;top:680px;width:930px;font-family:RC;font-style:italic;font-weight:700;font-stretch:80%;font-size:54px;line-height:1.12;text-transform:uppercase">To transform excavated material into clean, reliable construction aggregates &mdash; <span style="color:#9fb6dd">supplying the contractors who build Long Island and giving every load a second life.</span></div>
<div class="a rule" style="left:60px;top:1100px;width:960px;opacity:.35"></div>
<div class="a" style="left:60px;top:1128px;width:960px;display:flex;justify-content:space-between">
 {''.join(f'<div><div class="k" style="color:{GRAY};font-size:13px">{x}</div><div class="sub" style="font-size:28px;margin-top:6px">{y}</div></div>' for x,y in [('Innovation','CDE technology'),('Quality','Washed &amp; screened'),('Responsibility','Recycled aggregates')])}
</div>
{foot(1286, logo_w=150)}
''')

# 08 — 3/4" NATURAL: macro texture, navy angular panel, dimension bracket callout
D_['08_three-quarter-natural'] = page(f'''
<img class="bg" src="{I}d08.jpg">
{grad('radial-gradient(ellipse at 70% 30%,transparent 30%,rgba(0,0,0,.45))')}
<div class="a" style="left:0;top:0;width:1080px;height:1350px;background:rgba(0,35,90,.9);clip-path:polygon(0 640px,1080px 470px,1080px 1350px,0 1350px)"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1350px;clip-path:polygon(0 640px,1080px 470px,1080px 1350px,0 1350px)">{sig(1080,1350,skew=8,solid=3,w0=60,n=16,color='#001a44',op=.8,flip=True)}</div>
<svg class="a" style="left:0;top:0" width="1080" height="1350"><g stroke="#fff" stroke-width="2" fill="none"><line x1="700" y1="210" x2="700" y2="160"/><line x1="900" y1="210" x2="900" y2="160"/><line x1="700" y1="180" x2="900" y2="180"/></g><polygon points="700,180 712,174 712,186" fill="#fff"/><polygon points="900,180 888,174 888,186" fill="#fff"/><text x="800" y="150" fill="#fff" font-family="Inter" font-weight="700" font-size="16" letter-spacing="4" text-anchor="middle">WASHED &amp; CONSISTENT</text></svg>
<div class="a n" style="left:40px;top:470px;font-size:470px;color:#fff;text-shadow:0 20px 60px rgba(0,0,0,.4)">3/4"</div>
<div class="a h" style="left:60px;top:880px;font-size:120px">Natural LI Stone</div>
<div class="a" style="left:60px;top:1010px;width:140px;height:6px;background:{RED};transform:skewX(-20deg)"></div>
{specs(['Versatile drainage material','Common for concrete &amp; asphalt prep','Washed and consistent'], 60, 1050, gap=48, w=600)}
<div class="a sub" style="right:60px;top:1060px;font-size:42px;font-style:italic;text-align:right;line-height:1">Naturally<br>strong.</div>
{foot(1288)}
''')

# 09 — 3/8" NATURAL: pebbles falling, slanted hand inset, numerals masked behind conveyor
D_['09_three-eighths-natural'] = page(f'''
<img class="bg" src="{I}d09.jpg">

{grad('linear-gradient(0deg,rgba(0,22,58,.97) 0%,rgba(0,22,58,.85) 30%,transparent 58%)')}
<div class="a" style="left:610px;top:250px;width:420px;height:525px;clip-path:polygon(70px 0,420px 0,350px 525px,0 525px);overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.5)"><img src="{I}d09_hand.jpg" style="width:420px;height:525px;object-fit:cover"></div>
<div class="a" style="left:610px;top:250px;width:420px;height:525px;clip-path:polygon(70px 0,78px 0,8px 525px,0 525px);background:{RED}"></div>
<div class="a n" style="left:40px;top:560px;font-size:300px;color:#fff;text-shadow:0 20px 50px rgba(0,0,0,.4)">3/8<span style="color:{RED}">"</span></div>
<div class="a h" style="left:60px;top:860px;font-size:110px">Natural LI Stone</div>
<div class="a sub" style="left:60px;top:968px;font-size:30px;font-style:italic">Tight. Uniform. Precise.</div>
{specs(['Smaller drainage aggregate','Tight, uniform stone size','Great for detailed applications'], 60, 1050, gap=46, w=520)}
{foot(1288)}
''')

# 10 — CLEAN FILL A: photo top, navy base, huge headline + red CTA bar
D_['10_clean-fill-accepting'] = page(f'''
<div class="a" style="inset:0;background:{DEEP}"></div>
<img class="a" src="{I}d10.jpg" style="left:0;top:0;width:1080px;height:1103px">
{grad('linear-gradient(180deg,transparent 45%,rgba(0,22,58,.9) 70%,{DEEP} 82%)')}
<div class="a" style="left:0;top:860px;width:1080px;height:490px">{sig(1080,490,skew=-26,solid=3,w0=70,n=16,op=.7,flip=True)}</div>
<div class="a k" style="left:60px;top:780px;color:#fff;display:flex;align-items:center;gap:14px"><span style="width:12px;height:12px;background:{RED};display:inline-block;transform:skewX(-15deg)"></span>Now accepting</div>
<div class="a h" style="left:52px;top:820px;font-size:230px;line-height:.8">Clean<br>Fill.</div>
<div class="a sub" style="left:560px;top:1000px;font-size:34px;line-height:1.2;width:460px;text-align:right;font-style:italic">Your next<br>dump destination.</div>
<div class="a" style="left:560px;top:1100px;width:460px;height:64px;background:{RED};transform:skewX(-14deg)"></div>
<div class="a" style="left:560px;top:1100px;width:460px;height:64px;display:flex;align-items:center;justify-content:center;font-family:RC;font-style:italic;font-weight:800;font-stretch:80%;font-size:25px;letter-spacing:.04em;text-transform:uppercase;white-space:nowrap">Accepting clean fill to dump</div>
{foot()}
''')

# 11 — CLEAN FILL B: headline in sky masked behind stockpile/plant; process strip
D_['11_clean-fill-destination'] = page(f'''
<img class="bg" src="{I}d11.jpg">
<div class="a h" style="left:44px;top:46px;font-size:128px;line-height:.82;white-space:nowrap">Your next dump<br><span style="font-size:176px">Destination.</span></div>
<img class="bg" src="{I}d11_fg.png">
{grad('linear-gradient(0deg,rgba(0,22,58,.96) 0%,rgba(0,22,58,.6) 20%,transparent 40%)')}
<div class="a" style="left:0;top:1040px;width:1080px;height:2px;background:rgba(255,255,255,.4)"></div>
<div class="a" style="left:60px;top:1066px;display:flex;gap:0;width:960px">
 {''.join(f'<div style="margin-right:44px;display:flex;align-items:baseline;gap:10px"><span class="n" style="font-size:44px;color:{RED};display:inline-block">0{i+1}</span><span class="h" style="font-size:58px">{w}</span></div>' for i,w in enumerate(['Excavate.','Dump.','Recycle.']))}
</div>
<div class="a k" style="left:60px;top:1150px;color:{GRAY};font-size:14px">Accepting clean fill from construction &amp; excavation contractors</div>
{foot(1286, logo_w=0)}
''')

# 12 — FACILITY A: full-bleed aerial with technical callouts
D_['12_facility-engineered'] = page(f'''
<img class="bg" src="{I}d12.jpg">
{grad('linear-gradient(180deg,rgba(0,22,58,.85) 0%,rgba(0,22,58,.0) 26%,rgba(0,0,0,0) 62%,rgba(0,22,58,.95) 88%)')}
<div class="a" style="left:0;top:0;width:520px;height:340px">{sig(520,340,skew=-22,solid=2,w0=60,n=14,op=.55,flip=True)}</div>
<div class="a k" style="right:60px;top:60px;text-align:right">Brookhaven, Long Island</div>
<div class="a h" style="right:56px;top:96px;font-size:116px;text-align:right">Engineered<br>for production.</div>
{tech(588,585,700,470,'CDE WASH PLANT')}
{tech(150,200,250,330,'WHEEL LOADER')}
{tech(930,455,980,360,'HAULING','l')}
{tech(450,930,330,1020,'STOCKPILES','l')}
<div class="a" style="left:60px;top:1110px;display:flex;gap:44px">
 {''.join(f'<div><div class="k" style="color:{GRAY};font-size:13px">{a}</div><div class="sub" style="font-size:30px;margin-top:6px">{b}</div></div>' for a,b in [('Wash','Advanced CDE'),('Screen','Separation'),('Produce','Clean aggregates')])}
</div>
{foot(1286, logo_w=0)}
''')

# 13 — FACILITY B: stacking conveyors, PROGRESS DOESN'T HIBERNATE vertical stack right
D_['13_mission-commitment'] = page(f'''
<img class="bg" src="{I}d13.jpg">
{grad('linear-gradient(180deg,rgba(0,22,58,.55) 0%,transparent 14%,transparent 40%,rgba(0,22,58,.92) 60%,rgba(0,22,58,1) 70%)')}
<div class="a" style="right:0;top:640px;width:760px;height:710px">{sig(760,710,skew=-22,solid=4,w0=44,n=20,op=.6,flip=True)}</div>
<div class="a k" style="left:60px;top:60px;display:flex;align-items:center;gap:14px"><span style="width:12px;height:12px;background:{RED};display:inline-block;transform:skewX(-15deg)"></span>Our Commitment</div>
<div class="a h" style="left:52px;top:600px;font-size:108px;line-height:.86;white-space:nowrap">From excavation<br>to <span style="color:#9fb6dd">infrastructure.</span></div>
<div class="a" style="left:60px;top:860px;width:540px;font-family:Inter;font-weight:500;font-size:25px;line-height:1.5;color:#dbe3ef">Every load that comes through our gate is washed, screened and refined into aggregates Long Island contractors can build on &mdash; reliably, responsibly, at production scale.</div>
<div class="a" style="left:640px;top:850px;width:380px">
 {''.join(f'<div style="display:flex;gap:16px;align-items:baseline;padding:16px 0;border-top:1px solid rgba(255,255,255,.3)"><span class="n" style="font-size:34px;color:{RED};display:inline-block">0{i+1}</span><span class="h" style="font-size:40px;line-height:.95">{t}</span></div>' for i,t in enumerate(['Production you<br>can count on','Quality in<br>every load','Responsible<br>recycling']))}
</div>
{foot(1286, logo_w=150)}
''')

# 14 — RECYCLING: three slanted panels, Reclaim / Refine / Rebuild
def panel(i, img, word, sub):
    x = [-40, 330, 700][i]
    return f'''<div class="a" style="left:{x}px;top:360px;width:420px;height:720px;clip-path:polygon(104px 0,420px 0,316px 720px,0 720px);overflow:hidden"><img src="{I}{img}.jpg" style="position:absolute;height:720px;width:832px;left:-210px;object-fit:cover">
<div style="position:absolute;inset:0;background:linear-gradient(0deg,rgba(0,22,58,.95),rgba(0,22,58,.1) 50%)"></div></div>
<div class="a" style="left:{x+44}px;top:935px;width:300px"><div class="n" style="font-size:40px;color:{RED};display:inline-block">0{i+1}</div><div class="h" style="font-size:72px;margin-top:4px">{word}</div><div class="k" style="font-size:12px;margin-top:10px;color:#cdd3db">{sub}</div></div>'''
D_['14_recycling-power'] = page(f'''
<div class="a" style="inset:0;background:linear-gradient(170deg,{DEEP},#000a1e)"></div>
{sig(1080,1350,skew=-24,solid=6,w0=26,ratio=.86,gap0=8,ggrow=1.1,n=34,color='#0b3a85',op=.45)}
<div class="a k" style="left:60px;top:70px;color:{GRAY}">From clean fill to quality aggregates</div>
<div class="a h" style="left:56px;top:104px;font-size:128px;white-space:nowrap">The power of<br>recycling.</div>
{panel(0,'d14a','Reclaim.','Excavated material in')}
{panel(1,'d14b','Refine.','Washed &amp; screened')}
{panel(2,'d14c','Rebuild.','Aggregates out')}
<div class="a sub" style="left:60px;top:1140px;font-size:34px;font-style:italic;width:960px">Turning excavation into opportunity.</div>
{foot(1286, logo_w=170)}
''', extra='')

# 15 — FLAGSHIP: plant hero, headline masked behind cyclone tower, big logo
D_['15_flagship-ground-up'] = page(f'''
<img class="bg" src="{I}d15.jpg">
<div class="a h" style="left:34px;top:30px;font-size:290px;line-height:.8;white-space:nowrap">Built</div>
<img class="bg" src="{I}d15_fg.png">
{grad('linear-gradient(0deg,rgba(0,22,58,.97) 0%,rgba(0,22,58,.85) 26%,transparent 50%)')}
<div class="a" style="left:380px;top:880px;width:700px;height:470px">{sig(700,370,skew=-22,solid=4,w0=56,n=18,op=.8,flip=True)}</div>
<div class="a h" style="left:52px;top:990px;font-size:106px;white-space:nowrap">From the ground up.</div>
<div class="a sub" style="left:500px;top:1120px;width:520px;text-align:right;font-size:30px;font-style:italic;line-height:1.2;white-space:nowrap">Materials that build Long Island.</div>
<div class="a" style="left:800px;top:1170px;width:220px;height:6px;background:{RED};transform:skewX(-20deg)"></div>
{foot(1288)}
''')

os.makedirs(D + 'html', exist_ok=True)
for k, v in D_.items():
    open(D + f'html/{k}.html', 'w').write(v)
print(len(D_))
