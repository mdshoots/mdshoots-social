import sys, os, random
sys.path.insert(0, '/home/claude/fh'); os.chdir('/home/claude/fh')
import gen  # Freehaven helpers (also regenerates its html; harmless)
from gen import CSS, sig, foot, grad, page, I, NAVY, DEEP, RED, GRAY
os.chdir('/home/claude/hol')
H = 'file:///home/claude/hol/img/'
G = '/usr/share/fonts/truetype/google-fonts/ofl/'
out = {}

def stars(n=60, seed=3, y0=0, y1=700, op=.9, rmin=4, rmax=13, x0=0, x1=1080):
    random.seed(seed); s = []
    for _ in range(n):
        x, y = random.uniform(x0, x1), random.uniform(y0, y1); r = random.uniform(rmin, rmax)
        o = op * (1 - (y - y0) / (y1 - y0)) ** 1.2
        pts = []
        import math
        for k in range(10):
            ang = math.pi / 2 + k * math.pi / 5; rr = r if k % 2 == 0 else r * .42
            pts.append(f'{x+rr*math.cos(ang):.1f},{y-rr*math.sin(ang):.1f}')
        s.append(f'<polygon points="{" ".join(pts)}" fill="#fff" fill-opacity="{o:.2f}"/>')
    return f'<svg class="a" style="left:0;top:0" width="1080" height="1350">{"".join(s)}</svg>'

# ---------------- FREEHAVEN ----------------
out['freehaven_christmas'] = page(f'''
<img class="bg" src="{I}d12.jpg" style="filter:grayscale(.6) brightness(.7)">
<div class="a" style="inset:0;background:linear-gradient(180deg,rgba(0,22,58,.97) 0%,rgba(0,22,58,.88) 45%,rgba(0,40,100,.55) 75%,rgba(0,22,58,.9) 100%)"></div>
{stars(70, y0=20, y1=760)}
<div class="a" style="left:0;top:560px;width:1080px;height:640px">{sig(1080,640,skew=-22,solid=4,w0=40,n=22,op=.55,flip=True)}</div>
<div class="a k" style="left:60px;top:80px;display:flex;align-items:center;gap:14px"><span style="width:12px;height:12px;background:{RED};display:inline-block;transform:skewX(-15deg)"></span>From all of us at Freehaven Materials</div>
<div class="a h" style="left:48px;top:150px;font-size:192px;line-height:.82;white-space:nowrap">Merry<br>Christmas.</div>
<div class="a" style="left:60px;top:590px;width:200px;height:6px;background:{RED};transform:skewX(-20deg)"></div>
<div class="a" style="left:60px;top:640px;width:820px;font-family:RC;font-style:italic;font-weight:700;font-stretch:80%;font-size:46px;line-height:1.15;text-transform:uppercase">Thank you to the contractors, haulers and crews who <span style="color:#9fb6dd">built Long Island with us this year.</span></div>
{foot()}
''')

out['freehaven_newyear'] = page(f'''
<img class="bg" src="{I}d15.jpg">
<div class="a n" style="left:22px;top:44px;font-size:215px;color:#fff;white-space:nowrap">2027</div>
<img class="bg" src="{I}d15_fg.png">
{grad('linear-gradient(0deg,rgba(0,22,58,1) 0%,rgba(0,22,58,.9) 30%,transparent 55%)')}
<div class="a" style="left:380px;top:820px;width:700px;height:530px">{sig(700,530,skew=-22,solid=4,w0=56,n=18,op=.75,flip=True)}</div>
<div class="a k" style="left:60px;top:880px;display:flex;align-items:center;gap:14px"><span style="width:12px;height:12px;background:{RED};display:inline-block;transform:skewX(-15deg)"></span>Happy New Year</div>
<div class="a h" style="left:52px;top:920px;font-size:120px;white-space:nowrap">Built for the<br>year ahead.</div>
<div class="a sub" style="left:60px;top:1140px;font-size:28px;font-style:italic;color:#cdd7e6">Thank you for a strong year. Here's to 2027.</div>
{foot()}
''')

# ---------------- A LOT GROUP ----------------
YEL, ABLUE = '#f5c400', '#1f6fd1'
ACSS = f"""@font-face{{font-family:AN;src:url('file://{G}anton/Anton-Regular.ttf')}}
.an{{font-family:AN;text-transform:uppercase;line-height:.9;letter-spacing:.005em}}
.ak{{font-family:Inter;font-weight:700;font-size:15px;letter-spacing:.26em;text-transform:uppercase}}"""
def chev(x, y, s=1, cols=(ABLUE, YEL)):
    return f'''<svg class="a" style="left:{x}px;top:{y}px" width="{220*s}" height="{120*s}" viewBox="0 0 220 120"><defs><linearGradient id="cg{x}{y}" x1="0" x2="1"><stop offset="0" stop-color="{cols[0]}" stop-opacity=".2"/><stop offset="1" stop-color="{cols[0]}"/></linearGradient></defs>
<polygon points="0,0 40,0 90,60 40,120 0,120 50,60" fill="url(#cg{x}{y})"/><polygon points="60,0 100,0 150,60 100,120 60,120 110,60" fill="{cols[0]}"/><polygon points="120,0 160,0 210,60 160,120 120,120 170,60" fill="{cols[1]}"/></svg>'''
def afoot():
    return f'''<div class="a" style="left:0;top:1236px;width:1080px;height:2px;background:linear-gradient(90deg,{YEL},{ABLUE} 60%,transparent)"></div>
<div class="a ak" style="left:56px;top:1206px;font-size:11px;color:#bfc5cc;letter-spacing:.22em">Trucking &amp; Transport &nbsp;·&nbsp; Equipment Sales &amp; Rentals &nbsp;·&nbsp; Commercial Property Management</div>
<img class="a" src="{H}alot_logo.png" style="left:52px;top:1252px;width:170px">
<div class="a" style="right:56px;top:1262px;display:flex;gap:40px;text-align:right">
 <div><div class="ak" style="font-size:11px;color:{YEL};letter-spacing:.2em">Nassau</div><div class="an" style="font-size:40px">(516) 804-2812</div></div>
 <div><div class="ak" style="font-size:11px;color:{YEL};letter-spacing:.2em">Suffolk</div><div class="an" style="font-size:40px">(631) 648-8767</div></div></div>'''

out['alot_christmas'] = page(f'''
<div class="a" style="inset:0;background:#07090c"></div>
<img class="a" src="{H}alot_photo.jpg" style="left:0;top:0;width:1080px;height:1050px;object-fit:cover;object-position:40% 70%;filter:brightness(.85)">
{grad('linear-gradient(180deg,rgba(7,9,12,.75) 0%,rgba(7,9,12,.1) 22%,rgba(7,9,12,.15) 50%,#07090c 80%)')}
{stars(55, seed=8, y0=20, y1=520, op=.75, rmin=3, rmax=8)}
<div class="a ak" style="left:60px;top:70px;color:{YEL}">From the A Lot Group family</div>
<div class="a an" style="left:56px;top:770px;font-size:120px;color:#fff">Merry</div>
<div class="a an" style="left:56px;top:870px;font-size:190px;color:{YEL}">Christmas.</div>
{chev(820, 830, .9)}
<div class="a" style="left:60px;top:1072px;width:900px;font-family:Inter;font-weight:500;font-size:24px;line-height:1.45;color:#dfe3e8">Thank you to our customers, drivers and crews for a great year. Stay safe out there this season.</div>
{afoot()}
''', ACSS)

out['alot_newyear'] = page(f'''
<div class="a" style="inset:0;background:radial-gradient(ellipse at 70% 30%,#16233a,#07090c 70%)"></div>
<img class="a" src="{H}alot_photo.jpg" style="left:0;top:330px;width:1080px;height:760px;object-fit:cover;object-position:75% 90%;filter:brightness(.55) saturate(.9)">
{grad('linear-gradient(180deg,#07090c 0%,rgba(7,9,12,.2) 40%,rgba(7,9,12,.3) 60%,#07090c 82%)')}
<div class="a ak" style="left:60px;top:70px;color:{YEL}">Happy New Year</div>
<div class="a an" style="left:44px;top:96px;font-size:400px;color:transparent;-webkit-text-stroke:3px rgba(255,255,255,.9);letter-spacing:-.01em">20<span style="color:{YEL};-webkit-text-stroke:0">27</span></div>
{chev(790, 150, .9)}
<div class="a an" style="left:56px;top:850px;font-size:120px;color:#fff;line-height:.95">Ready for<br><span style="color:{YEL}">whatever's next.</span></div>
<div class="a" style="left:60px;top:1100px;width:900px;font-family:Inter;font-weight:500;font-size:24px;line-height:1.45;color:#dfe3e8">Thank you for a great year. Here's to a strong 2027 from all of us at A Lot Group.</div>
{afoot()}
''', ACSS)

# ---------------- LAKE ----------------
LRED, LGOLD, LCH = '#e3191f', '#d9a54a', '#161616'
LCSS = f"""@font-face{{font-family:MS;src:url('file://{G}montserrat/Montserrat[wght].ttf');font-weight:100 900}}
.ms{{font-family:MS;font-weight:900;line-height:1.0;letter-spacing:-.01em;text-transform:uppercase}}
.lk{{font-family:Inter;font-weight:700;font-size:15px;letter-spacing:.3em;text-transform:uppercase}}"""
def lfoot():
    return f'''<div class="a" style="left:60px;top:1240px;width:960px;height:1px;background:rgba(255,255,255,.15)"></div>
<div class="a" style="left:60px;top:1258px"><div class="lk" style="font-size:11px;color:{LRED};letter-spacing:.24em">Call to order</div><div class="ms" style="font-size:40px;font-weight:700;margin-top:4px">(631) 585-2277</div></div>
<div class="a" style="right:60px;top:1268px;text-align:right;font-family:Inter;font-weight:600;font-size:17px;line-height:1.6">335 Ronkonkoma Avenue, Ronkonkoma, NY 11779<br><span style="color:{LGOLD}">LakeLandscapeAndMason.com</span></div>'''

out['lake_christmas'] = page(f'''
<div class="a" style="inset:0;background:{LCH}"></div>
<div class="a" style="inset:0;background:#2a0f10;clip-path:polygon(560px 0,1080px 0,1080px 520px)"></div>
<div class="a" style="left:0;top:470px;width:1080px;height:560px;overflow:hidden"><img src="{H}lake_photo.jpg" style="width:1080px;height:560px;object-fit:cover;object-position:50% 25%;filter:saturate(1.05)"></div>
{grad('linear-gradient(180deg,#161616 34%,rgba(22,22,22,0) 42%,rgba(22,22,22,0) 66%,#161616 77%)')}
<img class="a" src="{H}lake_logo.png" style="left:60px;top:60px;width:190px">
<div class="a lk" style="right:60px;top:80px;color:{LGOLD}">Merry Christmas</div>
<div class="a ms" style="left:56px;top:200px;font-size:112px">Merry<br>Christmas<span style="color:{LRED}">.</span></div>
{stars(40, seed=21, y0=140, y1=560, op=.6, rmin=3, rmax=7, x0=600)}
<div class="a" style="left:60px;top:1060px;width:900px;font-family:Inter;font-weight:500;font-size:25px;line-height:1.45;color:#e6e6e6">From our family to yours, merry Christmas. Thank you for building with us from Montauk to Manhattan.</div>
{lfoot()}
''', LCSS)

out['lake_newyear'] = page(f'''
<div class="a" style="inset:0;background:{LCH}"></div>
<div class="a" style="inset:0;background:{LRED};clip-path:polygon(0 1010px,1080px 760px,1080px 790px,0 1040px);opacity:.95"></div>
<div class="a" style="inset:0;background:#2a0f10;clip-path:polygon(0 1040px,1080px 790px,1080px 1350px,0 1350px)"></div>
<img class="a" src="{H}lake_logo.png" style="left:60px;top:60px;width:190px">
<div class="a lk" style="right:60px;top:80px;color:{LGOLD}">Happy New Year</div>
<div class="a ms" style="left:50px;top:230px;font-size:330px;letter-spacing:-.04em">2027<span style="color:{LRED}">.</span></div>
<div class="a ms" style="left:58px;top:600px;font-size:84px">Ready for<br>what's next<span style="color:{LRED}">.</span></div>
<div class="a" style="left:60px;top:1090px;width:900px;font-family:Inter;font-weight:500;font-size:25px;line-height:1.45;color:#e6e6e6">Thank you for a great year. Here's to 2027, from Montauk to Manhattan.</div>
{lfoot()}
''', LCSS)

os.makedirs('html', exist_ok=True)
for k, v in out.items():
    open(f'/home/claude/hol/html/{k}.html', 'w').write(v)
print(list(out))
