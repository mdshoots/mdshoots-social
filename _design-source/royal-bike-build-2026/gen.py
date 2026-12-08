# Royal Waste Services: Bike Build Family Event 2026 recap set (hero + 5 info posts).
# Run: python3 gen.py && DSF=2 python3 render.py
import os
D = os.path.dirname(os.path.abspath(__file__))
I = f'file://{D}/img/'
G = '/usr/share/fonts/truetype/google-fonts/ofl/'
NAVY, BLUE, RED, CREAM, INK = '#0b2547', '#0a58a5', '#e3302a', '#f8f4ec', '#14233a'

SNOW = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'>"
        "<g stroke='%230a58a5' stroke-width='1.6' stroke-linecap='round' opacity='.10'>"
        "<path d='M40 26v28M26 40h28M30 30l20 20M50 30L30 50'/><path d='M130 112v20M120 122h20M123 115l14 14M137 115l-14 14'/>"
        "</g><circle cx='100' cy='48' r='2' fill='%230a58a5' opacity='.12'/><circle cx='30' cy='140' r='2.4' fill='%23e3302a' opacity='.12'/></svg>")

CSS = f"""@font-face{{font-family:GS;src:url('file://{G}gelasio/Gelasio[wght].ttf');font-weight:400 700}}
@font-face{{font-family:GS;src:url('file://{G}gelasio/Gelasio-Italic[wght].ttf');font-style:italic;font-weight:400 700}}
@font-face{{font-family:MS;src:url('file://{G}montserrat/Montserrat[wght].ttf');font-weight:100 900}}
@font-face{{font-family:DS;src:url('file://{G}dmsans/DMSans[opsz,wght].ttf');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;background:{CREAM};color:{INK};-webkit-font-smoothing:antialiased}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden;background:{CREAM} url("{SNOW}") 0 0/180px 180px}}
.a{{position:absolute}}
.sf{{font-family:GS;font-weight:700;color:{NAVY};letter-spacing:-.01em;line-height:1.02}}
.it{{font-style:italic;color:{RED};font-weight:600}}
.kk{{font-family:MS;font-weight:700;font-size:16px;letter-spacing:.32em;text-transform:uppercase;color:{RED}}}
.bd{{font-family:DS;font-weight:400;font-size:27px;line-height:1.5;color:#2c3a50}}
.ph{{overflow:hidden;border-radius:26px;box-shadow:0 18px 40px rgba(11,37,71,.22)}}
.ph img{{width:100%;height:100%;object-fit:cover;display:block}}
.rib{{height:6px;background:{RED};border-radius:3px}}"""

def foot(dark=False):
    return f'''<div class="a" style="left:0;top:1262px;width:1080px;height:88px;background:{NAVY}"></div>
<div class="a" style="left:0;top:1256px;width:1080px;height:6px;background:{RED}"></div>
<div class="a" style="left:64px;top:1292px;font-family:MS;font-weight:700;font-size:15px;letter-spacing:.26em;text-transform:uppercase;color:#fff">Bike Build Family Event</div>
<div class="a" style="right:64px;top:1290px;font-family:DS;font-weight:500;font-size:19px;color:#c9d6ea">Jamaica, Queens &nbsp;·&nbsp; With the NYPD 103rd Precinct</div>'''

def logo(x, y, w):
    return f'<img class="a" src="{I}royal_logo.png" style="left:{x}px;top:{y}px;width:{w}px">'

def page(body):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c">{body}</div></body></html>'

def ph(src, x, y, w, h, pos='50% 50%', r=26):
    return f'<div class="a ph" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px"><img src="{I}{src}.jpg" style="object-position:{pos}"></div>'

P = {}

# 1 HERO
P['01_hero'] = page(f'''
{logo(400, 46, 280)}
<div class="a kk" style="left:0;width:1080px;text-align:center;top:250px">Annual Bike Build &nbsp;·&nbsp; Jamaica, Queens</div>
<div class="a sf" style="left:0;width:1080px;text-align:center;top:292px;font-size:92px">Building bikes.<br><span class="it">Building smiles.</span></div>
<div class="a" style="left:64px;top:536px;width:952px;height:560px;border-radius:30px;background:{RED};transform:rotate(-1.6deg)"></div>
{ph('hero', 64, 528, 952, 560, '50% 62%', 30)}
<div class="a" style="left:744px;top:470px;width:250px;height:250px;border-radius:50%;background:{NAVY};box-shadow:0 14px 34px rgba(11,37,71,.35);border:6px solid #fff"></div>
<div class="a" style="left:744px;top:528px;width:250px;text-align:center;font-family:GS;font-weight:700;font-size:80px;line-height:1;color:#fff">100<span style="color:{RED}">+</span></div>
<div class="a" style="left:744px;top:624px;width:250px;text-align:center;font-family:MS;font-weight:700;font-size:15px;letter-spacing:.2em;text-transform:uppercase;color:#fff;line-height:1.45">Bikes built<br>for kids</div>
<div class="a bd" style="left:90px;width:900px;text-align:center;top:1120px;font-size:26px">Together with the <b style="color:{NAVY}">NYPD 103rd Precinct</b>, our team built over 100 bikes for kids in need across the greater Jamaica area.</div>
{foot()}''')

# 2 FAMILY DAY
P['02_family-day'] = page(f'''
{logo(64, 56, 190)}
<div class="a kk" style="left:64px;top:236px">What it is</div>
<div class="a sf" style="left:64px;top:272px;font-size:78px">A family day<br>with a <span class="it">mission.</span></div>
<div class="a rib" style="left:64px;top:470px;width:90px"></div>
<div class="a bd" style="left:64px;top:500px;width:900px">Every year, Royal opens its Jamaica maintenance shop for an afternoon of building, grilling and celebrating. Our team and their families build bikes side by side, and the kids get to climb into the trucks.</div>
{ph('cab', 64, 648, 952, 576, '55% 50%')}
{foot()}''')

# 3 BY THE NUMBERS
def stat(x, y, num, lab, sub):
    return f'''<div class="a" style="left:{x}px;top:{y}px;width:440px;height:300px;background:#fff;border-radius:24px;box-shadow:0 12px 30px rgba(11,37,71,.10)"></div>
<div class="a" style="left:{x+36}px;top:{y+30}px;font-family:GS;font-weight:700;font-size:110px;line-height:1;color:{NAVY}">{num}</div>
<div class="a" style="left:{x+38}px;top:{y+168}px;font-family:MS;font-weight:800;font-size:19px;letter-spacing:.18em;text-transform:uppercase;color:{RED}">{lab}</div>
<div class="a bd" style="left:{x+38}px;top:{y+204}px;width:370px;font-size:21px;line-height:1.45">{sub}</div>'''
P['03_by-the-numbers'] = page(f'''
{logo(64, 56, 190)}
<div class="a kk" style="left:64px;top:236px">By the numbers</div>
<div class="a sf" style="left:64px;top:272px;font-size:78px">One afternoon.<br><span class="it">A lot of joy.</span></div>
{stat(64, 500, '100<span style="color:'+RED+'">+</span>', 'Bikes built', 'Assembled by hand, many with helmets, baskets and training wheels.')}
{stat(576, 500, '4', 'Hours', 'Of building, grilling and holiday fun at our maintenance shop.')}
{stat(64, 830, '1', 'Neighborhood', 'Every bike stays in the greater Jamaica area of Queens.')}
{stat(576, 830, '103<span style="font-size:58px;vertical-align:top;line-height:1.5">rd</span>', 'Precinct', 'Our NYPD partners in getting bikes to the kids who need them.')}
<div class="a bd" style="left:64px;top:1160px;width:952px;font-size:20px;color:#5a6577;text-align:center">Saturday, December 5 &nbsp;·&nbsp; 168-46 Douglas Ave, Jamaica, NY</div>
{foot()}''')

# 4 THE CREW
P['04_the-crew'] = page(f'''
{ph('crew2', 0, 0, 1080, 760, '50% 52%', 0)}
<div class="a" style="left:0;top:560px;width:1080px;height:200px;background:linear-gradient(180deg,rgba(248,244,236,0) 0%,{CREAM} 100%)"></div>
<div class="a" style="left:58px;top:48px;padding:22px 26px;background:rgba(248,244,236,.94);border-radius:18px">{logo(0,0,0).replace('class="a"','').replace('left:0px;top:0px;width:0px','width:170px;display:block')}</div>
<div class="a kk" style="left:64px;top:792px">Built by the Royal family</div>
<div class="a sf" style="left:64px;top:828px;font-size:76px">Wrenches, grills<br>&amp; <span class="it">holiday spirit.</span></div>
<div class="a rib" style="left:64px;top:1018px;width:90px"></div>
<div class="a bd" style="left:64px;top:1046px;width:940px">From the bike stands to the grill, our people showed up in full holiday spirit to make the day happen.</div>
{foot()}''')

# 5 WHERE THE BIKES GO
P['05_where-they-go'] = page(f'''
{logo(64, 56, 190)}
<div class="a kk" style="left:64px;top:236px">Where the bikes go</div>
<div class="a sf" style="left:64px;top:272px;font-size:78px">Right here<br>in <span class="it">our neighborhood.</span></div>
<div class="a rib" style="left:64px;top:470px;width:90px"></div>
<div class="a bd" style="left:64px;top:500px;width:930px">Every bike goes to a kid in need in the greater Jamaica area, through our partners at the <b style="color:{NAVY}">NYPD 103rd Precinct</b>. Built in Jamaica. Ridden in Jamaica.</div>
{ph('rows', 64, 648, 952, 576, '50% 62%')}
<div class="a" style="left:96px;top:1142px;padding:12px 20px;background:{NAVY};border-radius:999px;font-family:MS;font-weight:700;font-size:15px;letter-spacing:.2em;text-transform:uppercase;color:#fff">Greater Jamaica, Queens</div>
{foot()}''')

# 6 THANK YOU
P['06_thank-you'] = page(f'''
{ph('window', 0, 0, 1080, 1262, '50% 40%', 0)}
<div class="a" style="left:0;top:0;width:1080px;height:1262px;background:linear-gradient(180deg,rgba(11,37,71,.0) 35%,rgba(11,37,71,.55) 62%,rgba(11,37,71,.92) 100%)"></div>
<div class="a" style="left:58px;top:48px;padding:22px 26px;background:rgba(248,244,236,.95);border-radius:18px"><img src="{I}royal_logo.png" style="width:170px;display:block"></div>
<div class="a kk" style="left:64px;top:880px;color:#ffb3ae">From all of us at Royal</div>
<div class="a sf" style="left:64px;top:916px;font-size:96px;color:#fff">Thank <span class="it" style="color:#ff6a5f">you.</span></div>
<div class="a bd" style="left:64px;top:1036px;width:930px;color:#e6ecf5">To every volunteer, every family and our partners at the NYPD 103rd Precinct. We'll see you next year.</div>
{foot()}''')

os.makedirs(f'{D}/html', exist_ok=True)
for k, v in P.items():
    open(f'{D}/html/{k}.html', 'w').write(v)
print('ok', len(P))
