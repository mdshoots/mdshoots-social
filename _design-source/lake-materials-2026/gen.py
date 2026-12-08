# Lake Landscape & Mason Supplies: year-round materials posts (Dec 2026 / Jan 2027).
# Same look as the Lake winter posts. Run: python3 gen.py && DSF=2 python3 render.py
import os
D = os.path.dirname(os.path.abspath(__file__))
I = f'file://{D}/img/'
G = '/usr/share/fonts/truetype/google-fonts/ofl/'
RED, GOLD, CH = '#e3191f', '#d9a54a', '#141414'

CSS = f"""@font-face{{font-family:MS;src:url('file://{G}montserrat/Montserrat[wght].ttf');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;background:{CH};font-family:Inter,sans-serif;color:#fff;-webkit-font-smoothing:antialiased}}
.c{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.a{{position:absolute}}
.ms{{font-family:MS;font-weight:900;line-height:.98;letter-spacing:-.015em;text-transform:uppercase}}
.lk{{font-family:Inter;font-weight:700;letter-spacing:.3em;text-transform:uppercase}}
.cl{{font-family:MS;font-weight:800;font-size:27px;letter-spacing:.02em;text-transform:uppercase;line-height:1.3}}"""

def post(photo, pos, eyebrow, head, sub, tag, call1, call2, head_size=150, photo_top=380, brands=None):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="c">
<div class="a" style="left:0;top:{photo_top}px;width:1080px;height:{1220-photo_top}px;overflow:hidden">
 <img src="{I}{photo}.jpg" style="width:100%;height:100%;object-fit:cover;object-position:{pos};filter:saturate(1.05) contrast(1.03)"></div>
<div class="a" style="left:0;top:{photo_top}px;width:1080px;height:340px;background:linear-gradient(180deg,{CH} 0%,rgba(20,20,20,.55) 45%,rgba(20,20,20,0) 100%)"></div>
<div class="a" style="left:0;top:950px;width:1080px;height:270px;background:linear-gradient(0deg,rgba(10,10,10,.85) 0%,rgba(10,10,10,0) 100%)"></div>
<div class="a" style="left:0;top:0;width:1080px;height:1350px;background:radial-gradient(rgba(255,255,255,.05) 1.2px,transparent 1.3px) 0 0/14px 14px;-webkit-mask:linear-gradient(180deg,#000 0,#000 300px,transparent 460px)"></div>
<div class="a" style="right:-140px;top:-60px;width:120px;height:900px;background:{RED};opacity:.75;transform:rotate(-38deg);transform-origin:top"></div>
<img class="a" src="{I}lake_logo.png" style="right:64px;top:58px;width:188px">
<div class="lk a" style="left:56px;top:76px;font-size:17px;color:#e8e8e8">{eyebrow}</div>
<div class="a ms" style="left:50px;top:142px;font-size:{head_size}px">{head}<span style="color:{RED}">.</span></div>
<div class="a" style="left:56px;top:{142+int(head_size*0.98*head.count('<br>')+head_size*0.98)+18}px;width:600px;font-family:Inter;font-weight:500;font-size:25px;line-height:1.42;color:#ececec;text-shadow:0 2px 12px rgba(0,0,0,.6)">{sub}</div>
{brand_block(brands) if brands else f'''<svg class="a" style="left:54px;top:1104px" width="52" height="58" viewBox="0 0 52 58"><path d="M0 0h22l30 29-30 29H0l30-29z" fill="{RED}"/></svg>
<div class="a cl" style="left:130px;top:1100px;text-shadow:0 2px 12px rgba(0,0,0,.7)">{call1}<br><span style="color:{GOLD}">{call2}</span></div>'''}
<div class="a" style="left:0;top:1220px;width:1080px;height:130px;background:#0c0c0c"></div>
<div class="a" style="left:56px;top:1246px"><div class="lk" style="font-size:13px;color:{RED};letter-spacing:.3em">Call to order</div><div class="ms" style="font-size:44px;font-weight:700;margin-top:6px;letter-spacing:0">(631) 585-2277</div></div>
<div class="a" style="right:56px;top:1258px;text-align:right;font-family:Inter;font-weight:600;font-size:22px;line-height:1.55">335 Ronkonkoma Avenue, Ronkonkoma, NY 11779<br><span style="color:{GOLD}">LakeLandscapeAndMason.com</span></div>
</div></body></html>'''

def brand_block(brands):
    dot = f' <span style="color:{GOLD};padding:0 6px">·</span> '
    return f'''<div class="a" style="left:0;top:990px;width:1080px;height:230px;background:linear-gradient(0deg,rgba(8,8,8,.92) 0%,rgba(8,8,8,.75) 70%,rgba(8,8,8,0) 100%)"></div>
<div class="a lk" style="left:56px;top:1040px;font-size:14px;color:{RED};letter-spacing:.3em">Also carrying</div>
<div class="a" style="left:56px;top:1068px;width:975px;font-family:MS;font-weight:800;font-size:21px;line-height:1.6;letter-spacing:.02em;text-transform:uppercase;color:#fff">{dot.join(f'<span style="white-space:nowrap">{b}</span>' for b in brands)}</div>'''

P = {
 '01c_only-at-lake': post('pavers', '50% 50%', '<span style="display:inline-block;border:2px solid #d9a54a;color:#d9a54a;padding:11px 18px 10px 20px;margin-top:-12px">Exclusive Cambridge dealer</span>', 'Only<br>at Lake', 'Exclusive <span style="color:#d9a54a;font-weight:700">Cambridge</span> colorways you won\'t find at any other yard. In stock, on pallets and ready for your next project.', '', '', '', head_size=158, brands=['ProVia','MSI','Stone Henge','Stonecraft','Markrete','R Stone','Herb Kilmer &amp; Sons','Environmental StoneWorks','Beon Stone','ALLSTONE','Glen-Gery','Belden Brick','Redland Brick','Boral']),
 '02_bulk-materials': post('bulk', '42% 50%', 'Landscape materials', 'Bulk<br>materials', 'Mulch, topsoil, sand, gravel and stone, loaded at the yard.', 'Bulk materials · Ronkonkoma', 'Loaded at the yard', 'Delivery from Montauk to Manhattan'),
 '03_mason-supplies': post('mason', '50% 62%', 'Mason supplies', 'Mason<br>supplies', 'Cement, mortar, sand, block and brick for every job.', 'Mason supplies · Ronkonkoma', 'Contractors and homeowners', 'Delivery from Montauk to Manhattan'),
 '04b_natural-stone': post('stone2', '45% 28%', 'Flagstone &amp; natural stone', 'Natural<br>stone', 'Flagstone, steps, wall stone and boulders for patios, walkways and walls.', 'Natural stone · Ronkonkoma', 'Pick it out at the yard', 'Delivery from Montauk to Manhattan'),
 '05_sand-gravel-stone': post('sand', '50% 60%', 'Sand · gravel · stone', 'Sand, gravel<br>&amp; stone', 'Screened sand and stone for bases, bedding and backfill.', 'Bulk aggregates · Ronkonkoma', 'Bulk bags and full loads', 'Delivery from Montauk to Manhattan', head_size=124),
 '06b_we-deliver': post('deliver2', '50% 66%', 'Delivery', 'We<br>deliver', 'Pavers, stone and bulk materials delivered to your job site.', 'Lake fleet · Ronkonkoma', 'On time, on site', 'From Montauk to Manhattan'),
}
os.makedirs(f'{D}/html', exist_ok=True)
for k, v in P.items():
    open(f'{D}/html/{k}.html', 'w').write(v)
print('ok', len(P))
