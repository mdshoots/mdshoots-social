import os, math
D = '/home/claude/rm/'
I = 'file://' + D + 'img/'
G = '/usr/share/fonts/truetype/google-fonts/ofl/'
BLK, GRA, GR2, SIL, OFF, RED = '#0b0c0e', '#1b1e22', '#2b2f35', '#c4c8ce', '#eeebe5', '#c8102e'

CSS = f"""
@font-face{{font-family:RX;src:url('file://{G}roboto/Roboto-Italic[wdth,wght].ttf');font-style:italic;font-weight:100 900;font-stretch:62.5% 100%}}
@font-face{{font-family:RU;src:url('file://{G}roboto/Roboto[wdth,wght].ttf');font-weight:100 900;font-stretch:62.5% 100%}}
@font-face{{font-family:FX;src:url('file://{G}firasans/FiraSans-BlackItalic.ttf');font-style:italic;font-weight:900}}
@font-face{{font-family:FX;src:url('file://{G}firasans/FiraSans-BoldItalic.ttf');font-style:italic;font-weight:700}}
@font-face{{font-family:AP;src:url('file://{G}anonymouspro/AnonymousPro-Bold.ttf')}}
@font-face{{font-family:FS;src:url('file://{G}firasans/FiraSans-Regular.ttf');font-weight:400}}
@font-face{{font-family:FS;src:url('file://{G}firasans/FiraSans-SemiBold.ttf');font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;background:{BLK};color:{OFF};-webkit-font-smoothing:antialiased}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.a{{position:absolute}}
.bg{{position:absolute;left:0;top:0;width:1080px;height:1350px;object-fit:cover}}
.hx{{font-family:FX;font-style:italic;font-weight:900;text-transform:uppercase;line-height:.9;letter-spacing:-.015em}}
.met{{color:#9ea4ad}}
.out{{color:transparent;-webkit-text-stroke:2px rgba(238,235,229,.85)}}
.tag{{font-family:AP;font-weight:700;font-size:16px;letter-spacing:.2em;text-transform:uppercase}}
.body{{font-family:FS;font-weight:400;font-size:24px;line-height:1.45;color:#d8d6d1}}
.red{{color:{RED}}}
.rule{{height:1px;background:rgba(238,235,229,.35)}}
"""

def striation(w, h, skew=-18, op=.5, fade='to right', col='#eeebe5', seed=1, dense=1.0):
    """Signature: milling-drum striations — repeating groups of fine parallel cuts."""
    x, i, lines = 0.0, 0, []
    pat = [(1.4, 5), (1.4, 5), (3.2, 16)]
    while x < w + h:
        lw, gap = pat[i % 3]
        lines.append(f'<rect x="{x:.1f}" y="-{h}" width="{lw}" height="{h*3}" fill="{col}"/>')
        x += (lw + gap) / dense; i += 1
    return f'''<svg class="a" width="{w}" height="{h}" style="opacity:{op};-webkit-mask-image:linear-gradient({fade},#000,transparent)"><g transform="skewX({skew}) translate({h*math.tan(math.radians(-skew)):.0f},0)">{"".join(lines)}</g></svg>'''

def redline(x, y, w, ang=0, th=10):
    """Signature: the Rosemar line — solid red stripe with a parallel dashed lane line."""
    return f'''<div class="a" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({ang}deg);transform-origin:left center">
<div style="height:{th}px;background:linear-gradient(90deg,{RED},{RED} 70%,rgba(200,16,46,0))"></div>
<div style="height:3px;margin-top:8px;background:repeating-linear-gradient(90deg,rgba(238,235,229,.85) 0 34px,transparent 34px 56px);-webkit-mask-image:linear-gradient(90deg,#000 50%,transparent)"></div></div>'''

def grid(x, y, w, h, op=.18, step=40, fade='to bottom'):
    return f'''<div class="a" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:{op};background-image:linear-gradient(rgba(238,235,229,.9) 1px,transparent 1px),linear-gradient(90deg,rgba(238,235,229,.9) 1px,transparent 1px);background-size:{step}px {step}px;-webkit-mask-image:linear-gradient({fade},#000,transparent)"></div>'''

def ticks(x, y, w, n=24, col='#eeebe5', op=.7):
    s = ''.join(f'<line x1="{i*w/n:.1f}" y1="0" x2="{i*w/n:.1f}" y2="{14 if i%4==0 else 7}" stroke="{col}" stroke-width="1.5"/>' for i in range(n + 1))
    return f'<svg class="a" style="left:{x}px;top:{y}px;opacity:{op}" width="{w+2}" height="16">{s}</svg>'

def grad(css):
    return f'<div class="a" style="inset:0;background:{css}"></div>'

def halftone(x, y, w, h, op=.25, step=12, fade='to right'):
    pid = f'h{x}{y}{w}'
    return f'''<svg class="a" style="left:{x}px;top:{y}px;opacity:{op};-webkit-mask-image:linear-gradient({fade},#000,transparent)" width="{w}" height="{h}"><defs><pattern id="{pid}" width="{step}" height="{step}" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="{step/2}" cy="{step/2}" r="{step*.24}" fill="#eeebe5"/></pattern></defs><rect width="{w}" height="{h}" fill="url(#{pid})"/></svg>'''

def foot():
    plants = [('Lydel Asphalt', '19 Stiriz Rd, Brookhaven, NY 11719'), ('East Island Asphalt', '1217 Speonk-Riverhead Rd, Speonk, NY 11972'), ('Route 28 Asphalt', '530 NY-28, Kingston, NY 12401')]
    reps = [('Matt Scalice', '631-714-1775'), ('Niko Fountis', '631-603-2781')]
    p = ''.join(f'<div style="flex:1"><div class="tag" style="font-size:12px;letter-spacing:.14em;color:{OFF}">{n}</div><div style="font-family:FS;font-size:13px;color:#9da2a9;margin-top:3px;letter-spacing:.01em">{a}</div></div>' for n, a in plants)
    r = ''.join(f'<div style="flex:1"><div style="font-family:FS;font-weight:600;font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:#b9bdc3">{n}</div><div class="hx" style="font-size:40px;font-weight:700;letter-spacing:.02em;margin-top:2px">{t}</div></div>' for n, t in reps)
    return f'''<div class="a" style="left:0;top:1150px;width:1080px;height:200px;background:linear-gradient(180deg,rgba(11,12,14,.0),{BLK} 22%)"></div>
<div class="a" style="left:0;top:1176px;width:1080px;height:4px;background:linear-gradient(90deg,{RED} 0 38%,rgba(200,16,46,.0) 72%)"></div>
<img class="a" src="{I}logo.png" style="left:44px;top:1200px;width:232px">
<div class="a" style="left:320px;top:1196px;width:716px"><div class="tag" style="font-size:12px;color:{RED};letter-spacing:.3em">Sales &amp; Service</div><div style="display:flex;margin-top:4px">{r}</div></div>
<div class="a" style="left:44px;top:1290px;width:992px;height:1px;background:rgba(238,235,229,.14)"></div>
<div class="a" style="left:44px;top:1302px;width:992px;display:flex;gap:18px">{p}</div>'''

def page(body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c">{body}</div></body></html>'

R = {}

# 01 FLAGSHIP — headline in the sky, tucked behind the raised bucket
R['01_foundation-every-mile'] = page(f'''
<img class="bg" src="{I}r01.jpg">
{grad('linear-gradient(180deg,rgba(11,12,14,.55) 0%,rgba(11,12,14,0) 22%)')}
<div class="a tag" style="left:56px;top:292px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>Rosemar Materials Group</div>
<div class="a hx" style="left:46px;top:330px;font-size:122px;white-space:nowrap">The foundation</div>
<div class="a hx" style="left:46px;top:428px;font-size:122px;white-space:nowrap">of every mile<span class="red">.</span></div>
<img class="bg" src="{I}r01_fg.png">
{grad('linear-gradient(180deg,transparent 52%,rgba(11,12,14,.75) 72%,rgba(11,12,14,.97) 84%)')}
<div class="a" style="left:0;top:820px;width:1080px;height:330px">{striation(1080,330,op=.22,fade='to left')}</div>
{redline(56, 940, 520)}
<div class="a body" style="left:56px;top:985px;width:700px">Asphalt, construction materials and equipment services for Long Island and the Hudson Valley.</div>
{foot()}''')

# 02 THREE PLANTS — technical stacked bands
def band(y, img, num, name, place):
    photo = f'<img src="{I}{img}.jpg" style="position:absolute;inset:0;width:1080px;height:250px;object-fit:cover;filter:grayscale(.35) contrast(1.05)">' if img else striation(1080, 250, op=.35, fade='to left') + grid(0, 0, 1080, 250, op=.12, fade='to left')
    return f'''<div class="a" style="left:0;top:{y}px;width:1080px;height:250px;overflow:hidden;background:{GRA}">{photo}
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,12,14,.95) 0%,rgba(11,12,14,.78) 42%,rgba(11,12,14,.05) 80%)"></div>
<div class="hx out" style="position:absolute;left:40px;top:40px;font-size:200px;-webkit-text-stroke:2px rgba(200,16,46,.9)">{num}</div>
<div style="position:absolute;left:250px;top:70px"><div class="hx" style="font-size:74px">{name}</div><div class="tag" style="margin-top:12px;color:{SIL};font-size:15px">{place}</div></div></div>
<div class="a" style="left:0;top:{y+250}px;width:1080px;height:2px;background:{BLK}"></div>'''
R['02_three-plants'] = page(f'''
<div class="a" style="inset:0;background:linear-gradient(170deg,{GRA},{BLK} 60%)"></div>
{grid(0,0,1080,420,op=.14)}
<div class="a tag" style="left:56px;top:66px;color:{SIL}">Long Island · Hudson Valley</div>
<div class="a hx" style="left:48px;top:102px;font-size:150px">Three plants.</div>
<div class="a hx met" style="left:48px;top:228px;font-size:150px">One standard.</div>
{ticks(56, 368, 968)}
{band(400,'r02a','1','Lydel Asphalt','Brookhaven, NY')}
{band(652,'r02b','2','East Island Asphalt','Speonk, NY')}
{band(904,'r02c','3','Route 28 Asphalt','Kingston, NY')}
{foot()}''')

# 03 EAST ISLAND SPOTLIGHT — full-bleed aerial, the yard's curves
R['03_east-island-spotlight'] = page(f'''
<img class="bg" src="{I}r03.jpg">
{grad('linear-gradient(180deg,rgba(11,12,14,.85) 0%,rgba(11,12,14,.2) 26%,transparent 40%,transparent 62%,rgba(11,12,14,.9) 80%)')}
<div class="a tag" style="left:56px;top:62px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>Plant Spotlight</div>
<div class="a hx" style="left:48px;top:98px;font-size:132px">East Island</div>
<div class="a hx out" style="left:48px;top:206px;font-size:132px">Asphalt</div>
<div class="a" style="right:56px;top:96px;text-align:right"><div class="tag" style="color:{SIL};font-size:14px">1217 Speonk-Riverhead Rd</div><div class="tag" style="font-size:14px;margin-top:6px">Speonk, NY 11972</div></div>
{ticks(612, 160, 412, n=16)}
{redline(56, 930, 460)}
<div class="a hx" style="left:52px;top:965px;font-size:96px">Engineered for<br><span class="met">the road ahead.</span></div>
{foot()}''')

# 04 LYDEL SPOTLIGHT — oversized background type in the clouds
R['04_lydel-spotlight'] = page(f'''
<img class="bg" src="{I}r04.jpg">
{grad('linear-gradient(180deg,rgba(11,12,14,.7) 0%,rgba(11,12,14,.15) 30%,transparent 45%,rgba(11,12,14,.55) 68%,rgba(11,12,14,.97) 84%)')}
<div class="a hx" style="left:-30px;top:40px;font-size:330px;color:transparent;-webkit-text-stroke:2px rgba(238,235,229,.55);letter-spacing:.02em">Lydel</div>
<div class="a tag" style="left:56px;top:60px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>Plant Spotlight</div>
<div class="a" style="left:0;top:720px;width:620px;height:430px">{striation(620,430,op=.3,fade='to right')}</div>
<div class="a hx met" style="left:48px;top:820px;font-size:150px">Lydel Asphalt</div>
<div class="a" style="left:56px;top:960px;display:flex;gap:22px;align-items:center"><span style="width:120px;height:6px;background:{RED}"></span><span class="tag" style="font-size:16px">19 Stiriz Rd · Brookhaven, NY</span></div>
<div class="a body" style="left:56px;top:1010px;width:760px">Hot-mix asphalt production serving contractors across Long Island.</div>
{foot()}''')

# 05 PRODUCTION — behind the scenes, halftone + angled frame
R['05_production-without-compromise'] = page(f'''
<img class="bg" src="{I}r05.jpg">
{grad('linear-gradient(180deg,rgba(11,12,14,.92) 0%,rgba(11,12,14,.55) 22%,transparent 40%,transparent 60%,rgba(11,12,14,.95) 82%)')}
{halftone(0,0,1080,360,op=.16,fade='to bottom')}
<div class="a tag" style="left:56px;top:62px;color:{SIL}">Behind the scenes</div>
<div class="a hx" style="left:48px;top:96px;font-size:150px">Production</div>
<div class="a hx" style="left:48px;top:222px;font-size:150px"><span class="out">without</span> <span class="red">compromise.</span></div>
<svg class="a" style="left:0;top:0" width="1080" height="1350"><g fill="none" stroke="#eeebe5" stroke-width="2" opacity=".85"><path d="M690 560 h-30 v30"/><path d="M990 560 h30 v30"/><path d="M690 930 h-30 v-30"/><path d="M990 930 h30 v-30"/></g></svg>
<div class="a tag" style="left:660px;top:950px;font-size:13px;color:{SIL}">Loader feeding the plant</div>
{redline(56, 1000, 420)}
<div class="a body" style="left:56px;top:1040px;width:560px">Hot-mix asphalt produced at scale for paving, highway and commercial work.</div>
{foot()}''')

# 06 BINDER / SUPERPAVE — real mix macro, type over the blurred machine
R['06_quality-every-load'] = page(f'''
<img class="bg" src="{I}r06b.jpg" style="filter:saturate(.75)">
{grad('linear-gradient(180deg,rgba(11,12,14,.88) 0%,rgba(11,12,14,.55) 34%,rgba(11,12,14,.0) 52%,rgba(11,12,14,.0) 62%,rgba(11,12,14,.92) 82%)')}
<div class="a tag" style="left:56px;top:66px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>Rosemar asphalt</div>
<div class="a hx" style="left:48px;top:104px;font-size:170px">Quality in</div>
<div class="a hx met" style="left:48px;top:250px;font-size:170px">every load<span class="red">.</span></div>
{ticks(56, 470, 600, n=24)}
<div class="a body" style="left:56px;top:500px;width:560px">Hot-mix asphalt produced to a consistent standard at all three of our plants.</div>
<div class="a" style="left:56px;top:950px;width:968px;display:flex;gap:28px">{''.join(f'<div style="flex:1;border-top:2px solid {RED};padding-top:12px"><div class="tag" style="font-size:14px">{t}</div></div>' for t in ['Consistent production','Three plants','Call Sales &amp; Service'])}</div>
{foot()}''')

# 07 1/4" MIX — fresh mix raked at the curb
R['07_quarter-inch-mix'] = page(f'''
<img class="bg" src="{I}r07b.jpg">
{grad('linear-gradient(160deg,rgba(11,12,14,.9) 0%,rgba(11,12,14,.55) 30%,rgba(11,12,14,0) 50%)')}
{grad('linear-gradient(180deg,transparent 62%,rgba(11,12,14,.95) 82%)')}
<div class="a tag" style="left:56px;top:66px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>Asphalt mix</div>
<div class="a hx" style="left:40px;top:96px;font-size:330px;line-height:.85">1/4<span class="red">&Prime;</span></div>
<div class="a hx" style="left:52px;top:390px;font-size:110px">Asphalt mix<span class="red">.</span></div>
<div class="a" style="left:0;top:900px;width:1080px;height:250px">{striation(1080,250,op=.2,fade='to left')}</div>
{redline(56, 960, 380)}
<div class="a body" style="left:56px;top:1000px;width:640px">1/4&Prime; asphalt mix for paving contractors. Call Sales &amp; Service for availability.</div>
{foot()}''')

# 08 TACK COAT — headline in the sky behind the silos; services below
R['08_tack-coat'] = page(f'''
<div class="a" style="inset:0;background:{BLK}"></div>
<img class="a" src="{I}r08.jpg" style="left:0;top:0;width:1080px;height:720px">
<div class="a hx" style="left:185px;top:56px;font-size:156px;white-space:nowrap;letter-spacing:.01em">Tack coat</div>
<img class="a" src="{I}r08_fg.png" style="left:0;top:0;width:1080px;height:720px">
{grad('linear-gradient(180deg,transparent 40%,rgba(11,12,14,.85) 52%,#0b0c0e 56%)')}
<div class="a" style="left:0;top:740px;width:1080px;height:400px">{striation(1080,400,op=.14,fade='to left')}</div>
<div class="a tag" style="left:56px;top:770px;color:{RED}">Available + Equipment Rentals</div>
<div class="a hx" style="left:50px;top:806px;font-size:108px">Distributor truck<br><span class="met">rentals.</span></div>
<div class="a" style="left:56px;top:1030px;width:968px;display:flex;gap:28px">{''.join(f'<div style="flex:1;border-top:2px solid {RED};padding-top:12px"><div class="tag" style="font-size:14px">{t}</div></div>' for t in ['Tack coat available','Tack coat distributor trucks','Full-service rentals'])}</div>
{foot()}''')

# 09 MORE THAN JUST ASPHALT — maintenance product spec sheet
prods = [('Crafco', 'Driveway Sealer', 'Protects against water, oxidation and wear for a clean black finish.'),
         ('Crafco', 'Hot-Applied Crack Sealant', 'Rubberized sealant that flexes with temperature for long-term crack repair.'),
         ('STAR Seal', '5G Cold Pour Crack Sealant', 'Ready-to-use, cold-applied crack filler. No heating required.'),
         ('Aquaphalt', '6.0 Mix', 'Premium cold patch for permanent pothole and utility cut repairs.')]
rows = ''.join(f'''<div style="display:flex;gap:26px;padding:20px 0;border-top:1px solid rgba(238,235,229,.2)">
<div class="tag" style="width:150px;font-size:14px;color:{RED};padding-top:6px">{b}</div>
<div style="flex:1"><div class="hx" style="font-size:50px;font-weight:700">{n}</div><div style="font-family:FS;font-size:18px;color:#a9aeb5;margin-top:6px">{d}</div></div></div>''' for b, n, d in prods)
R['09_more-than-asphalt'] = page(f'''
<div class="a" style="inset:0;background:linear-gradient(180deg,{GRA},{BLK} 70%)"></div>
<img class="a" src="{I}r09.jpg" style="left:0;top:0;width:1080px;height:420px;object-fit:cover;opacity:.55;filter:grayscale(.6)">
{grad('linear-gradient(180deg,rgba(27,30,34,.2) 0%,#1b1e22 31%,#0b0c0e 75%)')}
{grid(0,0,1080,1150,op=.08)}
<div class="a tag" style="left:56px;top:66px;color:{SIL}">Pavement maintenance</div>
<div class="a hx" style="left:48px;top:100px;font-size:140px">More than</div>
<div class="a hx met" style="left:48px;top:216px;font-size:140px">just asphalt.</div>
<div class="a" style="left:56px;top:390px;width:968px">{rows}</div>
<div class="a" style="left:56px;top:1000px;width:968px;border-top:1px solid rgba(238,235,229,.2);padding-top:18px;display:flex;gap:16px;align-items:center"><span class="tag" style="font-size:13px;color:{SIL}">Also available</span><span class="tag" style="font-size:13px">Commercial driveway sealer · Hot-applied crack sealant · Oil &amp; stone</span></div>
{foot()}''')

# 10 MILLING — technical cross-section composition
R['10_milling-services'] = page(f'''
<div class="a" style="inset:0;background:{BLK}"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1150px">{striation(1080,1150,op=.16,fade='to bottom',dense=.8)}</div>
<img class="a" src="{I}r10.jpg" style="left:0;top:690px;width:1080px;height:432px;opacity:.35;filter:grayscale(1) contrast(1.2);-webkit-mask-image:linear-gradient(180deg,transparent,#000 40%,#000 70%,transparent)">
<div class="a tag" style="left:56px;top:66px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>Equipment services</div>
<div class="a hx" style="left:48px;top:100px;font-size:150px">Full-depth.</div>
<div class="a hx out" style="left:48px;top:226px;font-size:150px">Partial-depth.</div>
<div class="a hx met" style="left:48px;top:352px;font-size:150px">Milling.</div>
<svg class="a" style="left:56px;top:560px" width="968" height="330">
 <rect x="0" y="40" width="968" height="56" fill="#3a3e45"/><rect x="0" y="96" width="968" height="70" fill="#2a2d32"/><rect x="0" y="166" width="968" height="90" fill="#1d1f23"/>
 <rect x="0" y="40" width="968" height="56" fill="url(#ag)" opacity=".35"/>
 <defs><pattern id="ag" width="9" height="9" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1.6" fill="#eeebe5"/><circle cx="7" cy="7" r="1" fill="#eeebe5"/></pattern></defs>
 <path d="M120 40 h300 v56 h-300z" fill="{BLK}"/><path d="M560 40 h330 v126 h-330z" fill="{BLK}"/>
 <g stroke="{RED}" stroke-width="2" fill="none"><path d="M120 40 h300 v56 h-300z"/><path d="M560 40 h330 v126 h-330z"/></g>
 <g stroke="#eeebe5" stroke-width="1.5"><line x1="440" y1="40" x2="440" y2="96"/><line x1="434" y1="40" x2="446" y2="40"/><line x1="434" y1="96" x2="446" y2="96"/><line x1="910" y1="40" x2="910" y2="166"/><line x1="904" y1="40" x2="916" y2="40"/><line x1="904" y1="166" x2="916" y2="166"/></g>
 <text x="120" y="24" font-family="AP" font-weight="700" font-size="15" letter-spacing="3" fill="#eeebe5">PARTIAL-DEPTH</text>
 <text x="560" y="24" font-family="AP" font-weight="700" font-size="15" letter-spacing="3" fill="#eeebe5">FULL-DEPTH</text>
 <text x="0" y="290" font-family="AP" font-weight="700" font-size="13" letter-spacing="3" fill="#9da2a9">SURFACE · BINDER · BASE (ILLUSTRATIVE)</text>
</svg>
<div class="a" style="left:56px;top:910px;width:968px;display:flex;gap:28px">{''.join(f'<div style="flex:1;border-top:2px solid {RED};padding-top:12px"><div class="tag" style="font-size:14px">{t}</div></div>' for t in ['Full-depth milling','Partial-depth milling','Sweeper truck services'])}</div>
<div class="a body" style="left:56px;top:990px;width:820px">Full-service equipment for paving contractors. Call Sales &amp; Service to schedule.</div>
{foot()}''')

# 11 KEEPING NEW YORK MOVING — aerial, oversized outlined word bleeding off edge
R['11_keeping-ny-moving'] = page(f'''
<img class="bg" src="{I}r11.jpg">
{grad('linear-gradient(180deg,rgba(11,12,14,.75) 0%,rgba(11,12,14,.1) 24%,transparent 50%,rgba(11,12,14,.9) 78%)')}
<div class="a hx" style="left:-20px;top:40px;font-size:300px;color:transparent;-webkit-text-stroke:2.5px rgba(238,235,229,.8);white-space:nowrap">Keeping</div>
<div class="a" style="left:0;top:860px;width:1080px;height:290px">{striation(1080,290,op=.25,fade='to left',skew=18)}</div>
<div class="a hx" style="left:48px;top:880px;font-size:140px">New York</div>
<div class="a hx met" style="left:48px;top:1000px;font-size:140px">moving.</div>
<div class="a" style="right:56px;top:1030px;text-align:right"><div class="tag" style="font-size:13px;color:{SIL}">Long Island</div><div class="tag" style="font-size:13px;margin-top:6px;color:{SIL}">Hudson Valley</div><div style="width:120px;height:4px;background:{RED};margin:12px 0 0 auto"></div></div>
{foot()}''')

# 12 YOUR SOURCE FOR ASPHALT — contractor sales, product chips
R['12_your-source'] = page(f'''
<img class="bg" src="{I}r12.jpg">
{grad('linear-gradient(180deg,transparent 46%,rgba(11,12,14,.85) 64%,rgba(11,12,14,.98) 76%)')}
{grad('linear-gradient(180deg,rgba(11,12,14,.55),transparent 18%)')}
<div class="a tag" style="left:56px;top:60px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>For contractors</div>
<div class="a hx" style="left:48px;top:770px;font-size:150px">Your source</div>
<div class="a hx met" style="left:48px;top:892px;font-size:150px">for asphalt.</div>
<div class="a" style="left:56px;top:1052px;display:flex;gap:10px;flex-wrap:wrap;width:968px">{''.join(f'<span class="tag" style="font-size:13px;padding:9px 13px;border:1px solid rgba(238,235,229,.4)">{t}</span>' for t in ['Binder','Superpave','1/4&Prime; Mix','Tack Coat','Oil &amp; Stone','Crack Sealant','Driveway Sealer'])}</div>
{foot()}''')


# 13 FULL-DEPTH RECLAMATION — hero
R['13_fdr-reclaim-the-road'] = page(f'''
<img class="bg" src="{I}n1.jpg">
{grad('linear-gradient(180deg,rgba(11,12,14,.85) 0%,rgba(11,12,14,.35) 22%,transparent 36%,transparent 58%,rgba(11,12,14,.92) 76%)')}
<div class="a tag" style="left:56px;top:66px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>Full-depth reclamation</div>
<div class="a hx" style="left:48px;top:104px;font-size:150px">Reclaim</div>
<div class="a hx met" style="left:48px;top:236px;font-size:150px">the road<span class="red">.</span></div>
<div class="a" style="left:0;top:830px;width:1080px;height:320px">{striation(1080,320,op=.18,fade='to left')}</div>
<div class="a body" style="left:56px;top:880px;width:900px;font-size:25px">Our reclaimer grinds failed pavement and the base beneath it in place, then blends it into a new, uniform foundation. The old road becomes the new base, so there is less to haul away.</div>
<div class="a" style="left:56px;top:1046px;width:968px;display:flex;gap:28px">{''.join(f'<div style="flex:1;border-top:2px solid {RED};padding-top:12px"><div class="tag" style="font-size:14px">{t}</div></div>' for t in ['Reuses existing material','Fixes base failures','Fewer trucks, less waste'])}</div>
{foot()}''')

# 14 FULL-DEPTH RECLAMATION — how it works / benefits explainer
steps = [('Pulverize', 'Existing asphalt and base are ground in place to a uniform depth.'),
         ('Stabilize', 'Material is blended, with stabilizing agents when the design calls for it.'),
         ('Compact', 'The mix is shaped, graded and compacted into a new, solid base.'),
         ('Pave', 'Ready for a fresh asphalt surface.')]
srows = ''.join(f'''<div style="display:flex;gap:16px;padding:13px 0;border-top:1px solid rgba(238,235,229,.18)"><div class="hx" style="font-size:38px;color:{RED};width:40px">{i+1}</div><div><div class="hx" style="font-size:30px;font-weight:700">{t}</div><div style="font-family:FS;font-size:17px;color:#a9aeb5;margin-top:4px;line-height:1.35">{d}</div></div></div>''' for i,(t,d) in enumerate(steps))
ben = ['Reuses the existing road as the new base','Corrects base failures, not just the surface','Less trucking and landfill waste','Faster than full remove-and-replace','Cost-effective road rehabilitation']
use = ['Residential and municipal roads','Parking lots and private roads','Pavement with widespread cracking, rutting or potholes']
lst = lambda xs: ''.join(f'<div style="display:flex;gap:12px;align-items:flex-start;padding:7px 0"><span style="width:14px;height:3px;background:{RED};margin-top:11px;flex:none"></span><span style="font-family:FS;font-size:18px;line-height:1.35;color:#dcdad5">{x}</span></div>' for x in xs)
R['14_fdr-how-it-works'] = page(f'''
<div class="a" style="inset:0;background:linear-gradient(180deg,{GRA},{BLK} 60%)"></div>
<img class="a" src="{I}n2.jpg" style="left:0;top:0;width:1080px;height:480px">
<div class="a" style="left:0;top:0;width:1080px;height:480px;background:linear-gradient(180deg,rgba(11,12,14,.6) 0%,rgba(11,12,14,0) 35%,rgba(11,12,14,.2) 60%,#1b1e22 100%)"></div>
{grid(0,480,1080,670,op=.07)}
<div class="a tag" style="left:56px;top:56px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>Equipment services</div>
<div class="a hx" style="left:48px;top:330px;font-size:92px">Full-depth</div>
<div class="a hx met" style="left:48px;top:410px;font-size:92px">reclamation<span class="red">.</span></div>
<div class="a" style="left:56px;top:530px;width:480px"><div class="tag" style="font-size:13px;color:{SIL};margin-bottom:6px">How it works</div>{srows}</div>
<div class="a" style="left:590px;top:530px;width:434px"><div class="tag" style="font-size:13px;color:{SIL};margin-bottom:4px">Benefits</div>{lst(ben)}<div class="tag" style="font-size:13px;color:{SIL};margin:18px 0 4px">Ideal for</div>{lst(use)}</div>
{foot()}''')

# 15 FROM PRODUCTION TO PAVEMENT — night paving
R['15_production-to-pavement'] = page(f'''
<img class="bg" src="{I}n3.jpg">
{grad('linear-gradient(180deg,rgba(11,12,14,.6) 0%,transparent 30%,transparent 70%,rgba(11,12,14,.95) 86%)')}
<div class="a tag" style="left:56px;top:66px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>On the job</div>
<div class="a hx" style="left:48px;top:104px;font-size:132px">From production</div>
<div class="a hx met" style="left:48px;top:220px;font-size:132px">to pavement<span class="red">.</span></div>
{ticks(56, 360, 520, n=20)}
<div class="a body" style="left:56px;top:1010px;width:760px">From our plants to the paving crew, supplying the mix that keeps road projects moving.</div>
{foot()}''')

# 16 LOADOUT — scale under the silos
R['16_loaded-weighed-rolling'] = page(f'''
<img class="bg" src="{I}n4.jpg">
{grad('linear-gradient(180deg,transparent 48%,rgba(11,12,14,.82) 64%,rgba(11,12,14,.97) 78%)')}
<div class="a" style="left:0;top:760px;width:1080px;height:390px">{striation(1080,390,op=.16,fade='to left')}</div>
<div class="a tag" style="left:56px;top:790px;color:{SIL}">Behind the scenes · Loadout</div>
<div class="a hx" style="left:48px;top:826px;font-size:112px">Loaded<span class="red">.</span> Weighed<span class="red">.</span></div>
<div class="a hx met" style="left:48px;top:924px;font-size:112px">On the road<span class="red">.</span></div>
<div class="a body" style="left:56px;top:1050px;width:820px">Every load is weighed at the scale before it leaves the plant.</div>
{foot()}''')

# 17 BUILT FOR DEMANDING PROJECTS — Lydel plant at night
R['17_built-for-demanding-projects'] = page(f'''
<div class="a" style="inset:0;background:#050607"></div>
<img class="bg" src="{I}n5.jpg">
{grad('linear-gradient(180deg,rgba(5,6,7,.7) 0%,transparent 16%,transparent 58%,rgba(5,6,7,.85) 70%)')}
<div class="a tag" style="left:56px;top:66px;display:flex;gap:14px;align-items:center"><span style="width:34px;height:4px;background:{RED}"></span>Lydel Asphalt · Brookhaven, NY</div>
<div class="a hx" style="left:48px;top:820px;font-size:116px">Built for</div>
<div class="a hx met" style="left:48px;top:920px;font-size:116px">demanding projects<span class="red">.</span></div>
{foot()}''')

import re
def _scale(html):
    def f(m):
        tag=m.group(0)
        if 'hx' not in tag.split('class="')[1].split('"')[0]: return tag
        return re.sub(r'font-size:(\d+)px', lambda n: f'font-size:{round(int(n.group(1))*SC)}px', tag)
    return re.sub(r'<(div|span)[^>]*class="[^"]*"[^>]*>', f, html)
SC=0.86
R={k:_scale(v) for k,v in R.items()}
os.makedirs(D + 'html', exist_ok=True)
for k, v in R.items():
    open(D + f'html/{k}.html', 'w').write(v)
print(len(R))
