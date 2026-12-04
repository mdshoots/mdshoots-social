src=open('/home/claude/rm/prep.py').read().split("def sky_mask")[0].replace("OUT = '/home/claude/rm/img/'","OUT = '/home/claude/pc3/img/'")
exec(src)
from PIL import Image
def mk(n, s, box, size, **g):
    im=Image.open(U+s+'-image.jpg').convert('RGB').crop(box).resize(size, Image.LANCZOS); grade(im, **g).save(OUT+n+'.jpg', quality=95)
mk('p_lydel', 'd5a20fac', (820, 380, 1880, 1620), (900, 1050), contrast=1.16)   # Lydel silos aerial
mk('p_east',  'b48ce4ff', (620, 420, 1680, 1660), (900, 1050), contrast=1.14)   # East Island plant
mk('p_rt28',  'f749e036', (620, 330, 1680, 1570), (900, 1050), contrast=1.12)   # Route 28 silos
mk('b_top',   '2b74dea7', (100, 700, 1449, 1790), (780, 630), contrast=1.06)    # night paving
mk('b_bot',   '96fc1031', (0, 600, 1449, 1770), (780, 630), contrast=1.06)      # Lydel plant at night
print('ok')
