#!/usr/bin/env python3
"""Does a project still look like one of the family? Measures what brand/README.md says and names what differs.
usage: pip install numpy pillow, then check.py FOLDER...     a clone of Emperor, Splendida, Humboldt, Canary or a new member"""
import hashlib, os, re, sys
import numpy as np
from PIL import Image

GROUND = {'light': (((242, 245, 244), (253, 251, 245), (244, 246, 244), (255, 252, 245)), (16, 36, 55)), 'dark': (((20, 47, 69), (10, 26, 42), (18, 44, 65), (8, 23, 38)), (248, 246, 239))}
BASE = 239  # the line the letters stand on
def look(folder):
    wrong = []; d = f'{folder}/design/'; ok = lambda x, what: x or wrong.append(what)
    def picture(name, size):
        if not os.path.exists(d + name): wrong.append(f'design/{name} is missing'); return None
        im = Image.open(d + name); ok(im.size == size, f'design/{name} is {im.size[0]} x {im.size[1]}, not {size[0]} x {size[1]}'); return im if im.size == size else None
    for name, size in (('mascot.png', 512), ('icon.png', 64)):
        im = picture(name, (size, size))
        if im is None: continue
        a = np.array(im.convert('RGBA'))[..., 3]; ok(im.mode == 'RGBA' and a[0, 0] == 0 and a[-1, -1] == 0, f'design/{name} has no transparent ground')
        xs, ys = np.where(a.any(0))[0], np.where(a.any(1))[0]
        if len(xs): ok(xs[-1] - xs[0] >= .84 * size and ys[-1] - ys[0] >= .84 * size, f'the bird in design/{name} is smaller than those of the others')
    for name, (corners, ink) in GROUND.items():
        im = picture(name + '.png', (1440, 360))
        if im is None: continue
        a = np.array(im.convert('RGB')).astype(int)
        for (y, x), c in zip(((0, 0), (0, 1439), (359, 0), (359, 1439)), corners): ok(abs(a[y, x] - c).max() <= 2, f'the ground of design/{name}.png is another one: {tuple(int(v) for v in a[y, x])}, not {c}'); 
        lettering = (abs(a - ink).max(2) <= 3) & (np.arange(1440) >= 410)[None]
        rows = lettering.sum(1); foot = int(np.where(rows > 60)[0][-1]) if (rows > 60).any() else -1
        ok(abs(foot - BASE) <= 3, f'the letters in design/{name}.png stand on line {foot}, not {BASE}')
    if os.path.exists(d + 'SHA256SUMS'):
        for l in open(d + 'SHA256SUMS').read().split('\n'):
            if l.strip(): h, f = l.split(maxsplit=1); f = f.lstrip('*'); ok(os.path.exists(d + f) and hashlib.sha256(open(d + f, 'rb').read()).hexdigest() == h, f'design/{f} is not the file in SHA256SUMS')
    else: wrong.append('design/SHA256SUMS is missing')
    t = open(f'{folder}/README.md').read(); head = t[:900]; name = re.search(r'<img alt="([^"]+)" src="design/light\.png" width="720">', head)
    ok('prefers-color-scheme: dark)" srcset="design/dark.png"' in head and name, 'README.md does not begin with the wordmark for light and dark')
    title = re.search(r'^# (.+)$', t, re.M)
    if name and title: ok(title[1].strip().lower() != name[1].lower(), 'the title of README.md repeats the name; the others say there what the project claims')
    ok('](design/README.md)' in t, 'README.md does not lead to the artwork')
    return wrong
bad = 0
for f in sys.argv[1:] or sys.exit(__doc__):
    w = look(f.rstrip('/')); bad += len(w); print(f'{os.path.basename(os.path.abspath(f))}: ' + ('of the family' if not w else f'{len(w)} differences')); [print('  ' + x) for x in w]
sys.exit(bad > 0)
