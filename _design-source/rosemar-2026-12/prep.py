import cv2, numpy as np, sys, os
from PIL import Image, ImageEnhance, ImageFilter
from scipy import ndimage as ndi

U = '/mnt/user-data/uploads/'
OUT = '/home/claude/rm/img/'; os.makedirs(OUT, exist_ok=True)

def grade(im, contrast=1.14, sat=.9, bright=1.0, green_mute=.75, lift=0.0):
    a = np.asarray(im).astype(np.float32) / 255.
    s = 0.5 + (a - 0.5) * contrast
    s = np.where(s > 0.86, 0.86 + (s - 0.86) * 0.5, s)          # protect highlights
    s = np.where(s < 0.12, s * 0.82, s)                         # richer blacks
    s = np.clip(s, 0, 1)
    im = Image.fromarray((s * 255).astype(np.uint8))
    # mute greens/environment
    hsv = np.asarray(im.convert('HSV')).astype(np.float32)
    h = hsv[..., 0] * 360 / 255
    g = (h > 60) & (h < 170)
    hsv[..., 1] = np.where(g, hsv[..., 1] * green_mute, hsv[..., 1])
    im = Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB')
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Brightness(im).enhance(bright)
    return im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=30, threshold=3))

def sky_mask(rgb, kind='blue'):
    hsv = cv2.cvtColor(cv2.GaussianBlur(rgb,(0,0),1.5), cv2.COLOR_RGB2HSV)
    h, sa, v = [hsv[..., i].astype(int) for i in range(3)]
    if kind == 'blue':
        sky = (h >= 88) & (h <= 128) & (v > 110) & (sa < 215)
    else:
        sky = (sa < 45) & (v > 135)
    sky = ndi.binary_opening(sky, iterations=2)
    lab, n = ndi.label(sky)
    top = set(np.unique(lab[:4, :])) - {0}
    sky = np.isin(lab, list(top))
    sky = ndi.binary_closing(sky, iterations=2)
    return sky

def make(name, src, box, size=(1080, 1350), mask=False, mk={}, **g):
    im = Image.open(U + src + '-image.jpg').convert('RGB').crop(box).resize(size, Image.LANCZOS)
    im = grade(im, **g)
    im.save(OUT + name + '.jpg', quality=93)
    if mask:
        rgb = np.asarray(im)
        sky = sky_mask(rgb, **mk)
        alpha = cv2.GaussianBlur((~sky).astype(np.float32), (0, 0), 1.0)
        Image.fromarray(np.dstack([rgb, (alpha * 255).astype(np.uint8)]), 'RGBA').save(OUT + name + '_fg.png')
        Image.fromarray(((~sky) * 255).astype(np.uint8)).save(OUT + name + '_m.png')

J = [
 ('r01', 'a0e401ce', (0, 300, 1449, 2111), (1080, 1350), True, {}, {}),
 ('r02a', 'd5a20fac', (560, 640, 2400, 1203), (1080, 330), False, {}, {}),
 ('r02b', 'b48ce4ff', (300, 760, 2350, 1387), (1080, 330), False, {}, {}),
 ('r03', '79525ed7', (290, 0, 1869, 1974), (1080, 1350), False, {}, {}),
 ('r04', 'd5a20fac', (600, 0, 2143, 1929), (1080, 1350), False, {}, {'contrast': 1.18}),
 ('r05', '25b99417', (400, 0, 1600, 1500), (1080, 1350), False, {}, {}),
 ('r06', 'c2fe55a3', (815, 200, 1863, 1510), (1080, 1350), False, {}, {'sat': .8}),
 ('r07', '39728c56', (900, 100, 1717, 1121), (1080, 1350), False, {}, {'sat': .85}),
 ('r08', '7e67a310', (0, 0, 2576, 1717), (1080, 720), True, {}, {}),
 ('r09', 'a0e401ce', (0, 1900, 1449, 2576), (1080, 504), False, {}, {'sat': .7}),
 ('r10', '79525ed7', (100, 1150, 2160, 1974), (1080, 432), False, {}, {'sat': .6}),
 ('r11', '374ffead', (500, 0, 2043, 1929), (1080, 1350), False, {}, {}),
 ('r06b', '087248e7', (0, 300, 1449, 2111), (1080, 1350), False, {}, {'sat': .78, 'green_mute': 1}),
 ('r07b', 'ab6aa3e3', (0, 200, 1657, 2271), (1080, 1350), False, {}, {'sat': .85}),
 ('n1', '9e0707e6', (0, 380, 1449, 2191), (1080, 1350), False, {}, {'sat': .85}),
 ('n2', '9e0707e6', (0, 900, 1449, 1544), (1080, 480), False, {}, {'sat': .85}),
 ('n3', '2b74dea7', (0, 300, 1449, 2111), (1080, 1350), False, {}, {'contrast': 1.08, 'sat': .9}),
 ('n4', 'dcd6f0be', (0, 300, 1449, 2111), (1080, 1350), False, {}, {'contrast': 1.08, 'sat': .9}),
 ('n5', '96fc1031', (0, 450, 1449, 2261), (1080, 1350), False, {}, {'contrast': 1.08, 'sat': .9}),
 ('r02c', 'f749e036', (300, 560, 2212, 1144), (1080, 330), False, {}, {}),
 ('r12', '39728c56', (0, 250, 1717, 2396), (1080, 1350), True, {'kind': 'gray'}, {}),
]
only = sys.argv[1:]
for n, s, b, sz, m, mk, g in J:
    if only and n not in only: continue
    make(n, s, b, sz, m, mk, **g); print(n)
