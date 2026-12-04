import sys, glob, os
from playwright.sync_api import sync_playwright
os.makedirs('out', exist_ok=True)
fs = sorted(glob.glob('html/*.html'))
if sys.argv[1:]: fs = [f for f in fs if any(a in f for a in sys.argv[1:])]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width':1080,'height':1350}, device_scale_factor=int(os.environ.get('DSF','1')))
    for f in fs:
        pg.goto('file://' + os.path.abspath(f)); pg.wait_for_timeout(250)
        name = os.path.basename(f).replace('.html', '')
        pg.screenshot(path=f'out/Freehaven-{name}.png'); print(name)
    b.close()
