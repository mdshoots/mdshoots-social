import cv2, numpy as np, sys, os
from PIL import Image, ImageEnhance, ImageFilter
from scipy import ndimage as ndi

U = '/mnt/user-data/uploads/'
P = {
 'sand_c33': '801e6c69', 'sand_fine': 'a69e9de8', 'plant_hero': 'fae9255e',
 'stacker': '3f46e5d1', 'aerial': '3dac843f', 'loader_truck': '808f34d5',
 'wash': '36972b2f', 'macro34': 'fff6356c', 'pebble_fall': '607c561b',
 'hand': 'ef5cd335', 'hopper': '78ddeb8d', 'stack_bays': '84c53d76',
 'belt_close': 'e399113e', 'bay_top': '3e3fceae', 'conv_land': 'c4df5db3',
}
OUT = '/home/claude/fh/img/'; os.makedirs(OUT, exist_ok=True)

def grade(im, contrast=1.12, sat=1.06, bright=1.0, warm=0.0):
    a = np.asarray(im).astype(np.float32) / 255.
    # gentle S-curve
    a = a + (contrast - 1) * (a - a**2) * (2*a - 1) * -2 * 0  # placeholder no-op
    x = a
    s = 0.5 + (x - 0.5) * contrast
    # soft shoulder/toe to protect highlights
    s = np.where(s > 0.85, 0.85 + (s - 0.85) * 0.55, s)
    s = np.where(s < 0.06, 0.06 * (s / 0.06) ** 1.4 if False else s * 0.9, s)
    s = np.clip(s, 0, 1)
    if warm:
        s[..., 0] = np.clip(s[..., 0] * (1 + warm), 0, 1); s[..., 2] = np.clip(s[..., 2] * (1 - warm), 0, 1)
    im = Image.fromarray((s * 255).astype(np.uint8))
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Brightness(im).enhance(bright)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=40, threshold=3))
    return im

def sky_mask(rgb):
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    h, s, v = hsv[..., 0].astype(int), hsv[..., 1].astype(int), hsv[..., 2].astype(int)
    blue = (h >= 92) & (h <= 125) & (v > 150) & (s < 175)
    cloud = (v > 195) & (s < 60)
    sky = blue | cloud
    sky = ndi.binary_opening(sky, iterations=2)
    lab, n = ndi.label(sky)
    top = set(np.unique(lab[:3, :])) - {0}
    sky = np.isin(lab, list(top))
    sky = ndi.binary_closing(sky, iterations=2)
    sky = ndi.binary_fill_holes(sky | ~ndi.binary_fill_holes(~sky)) if False else sky
    return sky

def make(name, key, box, size=(1080, 1350), mask=False, **g):
    im = Image.open(U + P[key] + '-image.jpg').convert('RGB')
    im = im.crop(box).resize(size, Image.LANCZOS)
    im = grade(im, **g)
    im.save(OUT + name + '.jpg', quality=92)
    if mask:
        rgb = np.asarray(im)
        sky = sky_mask(rgb)
        alpha = (~sky).astype(np.float32)
        alpha = cv2.GaussianBlur(alpha, (0, 0), 1.2)
        rgba = np.dstack([rgb, (alpha * 255).astype(np.uint8)])
        Image.fromarray(rgba, 'RGBA').save(OUT + name + '_fg.png')
        Image.fromarray(((~sky) * 255).astype(np.uint8)).save(OUT + name + '_m.png')

def r(w, cx, y0, y1):  # portrait 0.8 box helper
    hh = y1 - y0; ww = int(hh * 0.8); x0 = int(cx - ww / 2); return (x0, y0, x0 + ww, y1)

J = [
 ('d01', 'sand_c33', (0, 0, 1449, 1811), (1080, 1350), True, {}),
 ('d02', 'sand_fine', (0, 380, 1449, 2191), (1080, 1350), True, {}),
 ('d03', 'plant_hero', r(0, 1620, 0, 1250), (1080, 1350), False, {'contrast': 1.18}),
 ('d04', 'stacker', (0, 0, 1449, 1811), (1080, 1350), True, {}),
 ('d05', 'aerial', (1130, 330, 1900, 1293), (1080, 1350), False, {'contrast': 1.15, 'sat': 1.05}),
 ('d06', 'loader_truck', (300, 560, 1160, 1635), (1080, 1350), False, {'contrast': 1.15}),
 ('d07', 'wash', (0, 300, 1449, 2111), (1080, 1350), False, {'contrast': 1.12}),
 ('d08', 'macro34', (0, 200, 1449, 2011), (1080, 1350), False, {'contrast': 1.15, 'sat': 1.08}),
 ('d09', 'pebble_fall', (0, 0, 1449, 1811), (1080, 1350), True, {}),
 ('d09_hand', 'hand', (180, 1050, 1300, 2450), (560, 700), False, {'contrast': 1.1}),
 ('d10', 'hopper', (420, 0, 2310, 1930), (1080, 1103), False, {'contrast': 1.12}),
 ('d11', 'loader_truck', r(0, 1150, 0, 1929), (1080, 1350), True, {'contrast': 1.12}),
 ('d12', 'aerial', r(0, 1420, 0, 1447), (1080, 1350), False, {'contrast': 1.14}),
 ('d13', 'stack_bays', r(0, 1150, 0, 1929), (1080, 1350), True, {'contrast': 1.12}),
 ('d14a', 'hopper', (700, 520, 1900, 1560), (1080, 935), False, {'contrast': 1.15}),
 ('d14b', 'belt_close', (0, 600, 1449, 1854), (1080, 935), False, {'contrast': 1.12}),
 ('d14c', 'bay_top', (160, 700, 1636, 1978), (1080, 935), False, {'contrast': 1.12}),
 ('d15', 'plant_hero', r(0, 1350, 0, 1929), (1080, 1350), True, {'contrast': 1.12}),
]
only = sys.argv[1:]
for n, k, b, sz, m, g in J:
    if only and n not in only: continue
    make(n, k, b, sz, m, **g); print(n, b)
