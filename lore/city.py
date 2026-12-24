#!/usr/bin/env python3
"""Draws the City on and in Mount Vinson, cut open in front: city.png.    usage: pip install cairocffi, then city.py
Everything that looks like chance comes from one fixed number, so it is the same picture each time."""
import math, os, random
import cairocffi as C
W, H = 1600, 1000; r = random.Random(4892)
def rgb(h, a=1.): return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)
def mix(a, b, t): return ''.join('%02x' % round(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (0, 2, 4))
s = C.ImageSurface(C.FORMAT_ARGB32, W, H); c = C.Context(s); c.set_line_join(C.LINE_JOIN_ROUND)
def ramp(y0, y1, *stops, x0=0, x1=0):
    g = C.LinearGradient(x0, y0, x1, y1)
    for i, h in enumerate(stops): g.add_color_stop_rgba(i / (len(stops) - 1), *(rgb(h) if isinstance(h, str) else rgb(*h)))
    c.set_source(g)
def poly(p): c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
def glow(x, y, rad, h, a):
    g = C.RadialGradient(x, y, 0, x, y, rad); g.add_color_stop_rgba(0, *rgb(h, a)); g.add_color_stop_rgba(1, *rgb(h, 0)); c.set_source(g); c.arc(x, y, rad, 0, 7); c.fill()
# ---- the sky of the polar night
ramp(0, 620, '081726', '12304a', '2b5a78', '5f7fa6'); c.paint()
for _ in range(420): x, y = r.random() * W, r.random() ** 1.6 * 560; c.arc(x, y, r.choice([.7, .8, 1, 1.3]), 0, 7); c.set_source_rgba(*rgb('f8f6ef', r.uniform(.25, .9))); c.fill()
for ra, de, m in ((12.443, -63.10, .77), (12.795, -59.69, 1.25), (12.519, -57.11, 1.63), (12.252, -58.75, 2.79), (12.356, -60.40, 3.59), (14.660, -60.83, -.27), (14.064, -60.37, .61)):
    x, y = 1420 - (ra - 12.6) * 90, 120 - (de + 60) * 12; glow(x, y, 9, 'f8f6ef', .5); c.arc(x, y, max(1.4, 4.4 - m * .75), 0, 7); c.set_source_rgba(*rgb('ffffff')); c.fill()
for k, (h, top, base, a) in enumerate((('8d55dc', 70, 330, .34), ('ffd4fb', 130, 350, .20), ('7ff0d8', 40, 270, .20))):     # southern lights
    for x in range(-20, W + 20, 5):
        w = math.sin(x / 210 + k * 1.9) * 58 + math.sin(x / 71 + k) * 17; b = base + w; t = top + w * .55 - 30 * math.sin(x / 33 + k * 2); q = a * (.55 + .45 * math.sin(x / 27 + k * 3) * math.sin(x / 90 + k))
        g = C.LinearGradient(0, t, 0, b); g.add_color_stop_rgba(0, *rgb(h, 0)); g.add_color_stop_rgba(.75, *rgb(h, max(q, 0))); g.add_color_stop_rgba(1, *rgb(h, 0)); c.set_source(g); c.rectangle(x, t, 5.4, b - t); c.fill()
# ---- the massif: thirteen miles long, its highest point in the north of a plateau
PEAKS = [(800, 285, 150), (690, 330, 120), (905, 345, 130), (560, 415, 150), (1040, 420, 150), (420, 520, 150), (1190, 520, 160), (270, 600, 150), (1330, 600, 160)]
def ground(x, drop=0, rough=1):
    y = 700.
    for px, py, w in PEAKS: y = min(y, py + ((abs(x - px) / w) ** 1.25) * 74 + drop)
    return y + rough * (6 * math.sin(x / 17.) + 4 * math.sin(x / 7.3 + 1))
def mass(drop, h1, h2, step=8): c.new_path(); poly([(0, H)] + [(x, ground(x, drop)) for x in range(0, W + step, step)] + [(W, H)]); ramp(280 + drop, 760, h1, h2); c.fill()
far = [(0, 640), (90, 560), (170, 600), (260, 520), (340, 575), (430, 640), (430, 720), (0, 720)]; ramp(500, 700, '456c90', '6d8fb0'); poly(far); c.fill(); poly([(1180, 640), (1290, 560), (1360, 590), (1450, 505), (1530, 570), (1600, 545), (1600, 720), (1180, 720)]); c.fill()
glow(800, 330, 420, 'ffd4fb', .30); glow(800, 420, 620, 'ffc46b', .20)
LIT = ['ffdb6d', 'ffdb6d', 'fff0c4', 'ffa217', 'ffd4fb', 'd6f4f5']
def house(x, base, w, h, wall, side, line, lit, kind, dense):
    """One building with its lighter left side, a roof, and windows"""
    y = base - h; c.new_path()
    if kind == 'dome': c.move_to(x, base + 30); c.line_to(x, y); c.curve_to(x, y - w * .75, x + w, y - w * .75, x + w, y); c.line_to(x + w, base + 30)
    elif kind == 'spire': c.move_to(x, base + 30); c.line_to(x, y); c.line_to(x + w * .5, y - w * 1.9); c.line_to(x + w, y); c.line_to(x + w, base + 30)
    elif kind == 'step': c.move_to(x, base + 30); c.line_to(x, y); c.line_to(x + w * .2, y); c.line_to(x + w * .2, y - h * .14); c.line_to(x + w * .8, y - h * .14); c.line_to(x + w * .8, y); c.line_to(x + w, y); c.line_to(x + w, base + 30)
    elif kind == 'slant': c.move_to(x, base + 30); c.line_to(x, y - w * .5); c.line_to(x + w, y); c.line_to(x + w, base + 30)
    elif kind == 'round': c.move_to(x, base + 30); c.line_to(x, y); c.curve_to(x, y - w * .3, x + w, y - w * .3, x + w, y); c.line_to(x + w, base + 30)
    else: c.move_to(x, base + 30); c.line_to(x, y); c.line_to(x + w, y); c.line_to(x + w, base + 30)
    c.close_path(); g = C.LinearGradient(x, 0, x + w, 0); g.add_color_stop_rgba(0, *rgb(side)); g.add_color_stop_rgba(.35, *rgb(wall)); g.add_color_stop_rgba(1, *rgb(mix(wall, '081726', .35))); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgb(line)); c.set_line_width(max(1.1, w / 16)); c.stroke()
    n = max(1, int(w / 6.5)); gap = w / n
    for j in range(int((h - 5) / 8)):
        for i in range(n):
            if r.random() < dense: c.rectangle(x + gap * (i + .28), y + 5 + j * 8, gap * .44, 4.2); c.set_source_rgba(*rgb(r.choice(LIT), r.uniform(.65, 1))); c.fill()
def district(drop, count, tall, wall, side, line, dense, wide=(12, 26), span=(120, 1480), park=0.):
    xs = sorted(r.uniform(*span) for _ in range(count))
    for x in xs:
        near = math.exp(-((x - 800) / 330.) ** 2); w = r.uniform(*wide) * (.8 + .4 * near); h = tall * (.22 + .95 * near ** 1.3) * r.uniform(.45, 1.25) + 10; h = min(h, 40 + abs(x + w / 2 - 800) * .55) if park and abs(x + w / 2 - 800) < 170 else h; b = max(ground(x, drop), ground(x + w, drop))
        house(x, b, w, h, mix(wall, r.choice(['8d55dc', '315588', 'ffd4fb', '26818f']), r.uniform(0, .20)), side, line, LIT, r.choice(['flat', 'flat', 'step', 'dome', 'spire', 'slant', 'round']), dense)
mass(0, 'dfeef2', '7ea3bd'); district(4, 105, 118, '5b7ea2', 'a9c6da', '34577a', .34, (10, 20)); mass(16, 'dfeef2', '7ea3bd')
mass(46, 'cfe3ea', '6d95b2'); district(48, 105, 122, '416790', '8fb2cc', '22456a', .45, (12, 24)); mass(60, 'cfe3ea', '6d95b2')
# ---- the palace on the summit: a violet dome with the four puffs of his crown, and the star
def palace(x, y):
    glow(x, y - 90, 230, 'c58bff', .40)
    for dx, w, h in ((-150, 34, 92), (116, 34, 92), (-104, 40, 128), (64, 40, 128)): house(x + dx, y, w, h, '6a57b8', 'b9a6f0', '1d0b45', LIT, 'dome', .62); c.arc(x + dx + w / 2, y - h - w * .66, 4, 0, 7); c.set_source_rgba(*rgb('ffe58c')); c.fill()
    house(x - 62, y, 124, 96, '5a46ab', 'c9b8f6', '1d0b45', LIT, 'flat', .72)
    c.new_path(); c.move_to(x - 58, y - 96); c.curve_to(x - 104, y - 150, x - 62, y - 206, x, y - 196); c.curve_to(x + 62, y - 206, x + 104, y - 150, x + 58, y - 96); c.close_path(); g = C.RadialGradient(x - 34, y - 172, 6, x, y - 140, 100); g.add_color_stop_rgba(0, *rgb('c79bff')); g.add_color_stop_rgba(.5, *rgb('8d55dc')); g.add_color_stop_rgba(1, *rgb('3b1580')); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgb('1d0b45')); c.set_line_width(4); c.stroke()
    for q in (-1, 1): c.move_to(x + q * 40, y - 98); c.curve_to(x + q * 72, y - 145, x + q * 40, y - 190, x, y - 194); c.set_source_rgba(*rgb('ffdb6d')); c.set_line_width(5); c.stroke()
    c.move_to(x, y - 98); c.line_to(x, y - 194); c.stroke(); c.rectangle(x - 66, y - 104, 132, 11); ramp(y - 104, y - 92, 'ffe58c', 'd8921c'); c.fill()
    c.arc(x, y - 204, 9, 0, 7); c.set_source_rgba(*rgb('d6f4f5')); c.fill(); glow(x, y - 236, 60, 'fff292', .75); q = [(x + (24 if i % 2 == 0 else 6) * math.sin(math.pi * i / 4), y - 236 - (24 if i % 2 == 0 else 6) * math.cos(math.pi * i / 4)) for i in range(8)]; poly(q); c.set_source_rgba(*rgb('ffe58c')); c.fill()
palace(800, ground(800, 46) + 16); mass(66, 'cfe3ea', '6d95b2')
mass(118, 'bcd6e2', '4f7d9e'); district(120, 100, 128, '2d5079', '7298b8', '14334f', .55, (15, 30), park=1); mass(134, 'bcd6e2', '4f7d9e')
# lines between the towers, with cabins
for x0, x1, d in ((330, 640, 60), (960, 1290, 60), (610, 990, 118), (180, 470, 118), (1130, 1450, 118)):
    y0, y1 = ground(x0, d) - 44, ground(x1, d) - 44; sag = 34; c.move_to(x0, y0); c.curve_to(x0 + (x1 - x0) / 3, y0 + (y1 - y0) / 3 + sag, x0 + 2 * (x1 - x0) / 3, y0 + 2 * (y1 - y0) / 3 + sag, x1, y1); c.set_source_rgba(*rgb('d6f4f5', .75)); c.set_line_width(1.6); c.stroke()
    for t in (.18, .42, .66, .86): x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t + sag * 3 * t * (1 - t); c.rectangle(x - 6, y + 3, 12, 8); c.set_source_rgba(*rgb('8d55dc')); c.fill(); c.rectangle(x - 4, y + 5, 8, 3); c.set_source_rgba(*rgb('fff0c4')); c.fill()
# ---- the cut: rock with its steep layers, and the ice that lies against it
cut = [(0, H)] + [(x, ground(x, 205, .6) if 150 < x < 1450 else 1000) for x in range(150, 1451, 6)] + [(W, H)]
def rock(): poly([(120, H)] + [(x, max(ground(x, 200, .5), 480)) for x in range(120, 1481, 6)] + [(1480, H)])
mass(196, '9fc2d4', '39617f', 6)
c.save(); rock(); ramp(480, H, '27425a', '101f30'); c.fill_preserve(); c.set_source_rgba(*rgb('0c203b')); c.set_line_width(7); c.stroke(); rock(); c.clip()
for i in range(-30, 90): c.move_to(i * 34, H); c.curve_to(i * 34 + 80, 820, i * 34 + 120, 700, i * 34 + 220, 440); c.set_source_rgba(*rgb('5f86a6', .05 + .05 * (i % 3))); c.set_line_width(3 + i % 4 * 2); c.stroke()
c.restore()
ice = lambda q: poly([(0, 690), (150, 700), (260, 716), (330, 760), (352, 840), (330, H), (0, H)] if q else [(W, 690), (1450, 700), (1345, 716), (1275, 760), (1250, 840), (1272, H), (W, H)])
for q in (1, 0):
    ice(q); ramp(690, H, ('d6f4f5', .96), ('93cacc', .92), ('3f8fa8', .92)); c.fill_preserve(); c.set_source_rgba(*rgb('0c203b')); c.set_line_width(6); c.stroke()
    c.save(); ice(q); c.clip()
    for k in range(7): y = 726 + 40 * k; c.move_to(0 if q else W, y); c.curve_to(120 if q else W - 120, y + 8, 220 if q else W - 220, y + 14, 360 if q else W - 360, y + 40); c.set_source_rgba(*rgb('ffffff', .35)); c.set_line_width(3); c.stroke()
    c.restore()
def hall(x, y, w, h, n, warm='ffc46b'):
    """A vault in the rock with a street of its own"""
    glow(x + w / 2, y + h * .6, w * .72, warm, .26); c.new_path(); c.move_to(x, y + h); c.line_to(x, y + h * .5); c.curve_to(x, y - h * .16, x + w, y - h * .16, x + w, y + h * .5); c.line_to(x + w, y + h); c.close_path(); path = c.copy_path()
    g = C.RadialGradient(x + w / 2, y + h, 10, x + w / 2, y + h, w * .62); g.add_color_stop_rgba(0, *rgb('fff0c4')); g.add_color_stop_rgba(.45, *rgb(warm)); g.add_color_stop_rgba(1, *rgb(mix(warm, '3b1580', .72))); c.set_source(g); c.fill(); c.save(); c.append_path(path); c.clip()
    for layer, (a, b) in enumerate((('9b6a9a', .62), ('4d3b7a', .46), ('1f2c52', .30))):
        k = 0
        while k < w: q = r.uniform(9, 19); house(x + k, y + h, q, h * b * r.uniform(.55, 1.25), a, mix(a, 'fff0c4', .30), mix(a, '081726', .45), LIT, r.choice(['flat', 'flat', 'dome', 'step', 'round']), .5); k += q + r.uniform(0, 5)
    c.restore(); c.append_path(path); c.set_source_rgba(*rgb('d6f4f5')); c.set_line_width(5); c.stroke(); c.append_path(path); c.set_source_rgba(*rgb('0c203b')); c.set_line_width(2); c.stroke()
    c.rectangle(x - 6, y + h - 1, w + 12, 6); c.set_source_rgba(*rgb('d6f4f5')); c.fill()
def shaft(x, y0, y1):
    c.rectangle(x - 6, y0, 12, y1 - y0); c.set_source_rgba(*rgb('0c203b')); c.fill(); c.rectangle(x - 3.5, y0, 7, y1 - y0); ramp(y0, y1, 'ffd4fb', 'ffdb6d'); c.fill()
    for y in range(int(y0) + 14, int(y1) - 8, 46): c.rectangle(x - 5, y, 10, 13); c.set_source_rgba(*rgb('8d55dc')); c.fill()
def tunnel(p, train):
    c.move_to(*p[0]); c.curve_to(*p[1], *p[2], *p[3]); path = c.copy_path()
    for h, w in (('d6f4f5', 24), ('0c203b', 18), ('1d2f55', 13)): c.append_path(path); c.set_source_rgba(*rgb(h)); c.set_line_width(w); c.stroke(); 
    q = lambda t: tuple((1 - t) ** 3 * p[0][i] + 3 * (1 - t) ** 2 * t * p[1][i] + 3 * (1 - t) * t * t * p[2][i] + t ** 3 * p[3][i] for i in (0, 1))
    for k in range(5): a, b = q(train + k * .035), q(train + k * .035 + .031); c.move_to(*a); c.line_to(*b); c.set_source_rgba(*rgb('ffffff')); c.set_line_width(9); c.stroke(); c.move_to(*a); c.line_to(*b); c.set_dash([4, 3]); c.set_source_rgba(*rgb('ffa217')); c.set_line_width(4); c.stroke(); c.set_dash([])
tunnel([(330, 905), (520, 880), (560, 960), (800, 940)], .22); tunnel([(800, 940), (1040, 925), (1100, 860), (1275, 900)], .45)
for x, a, b in ((800, 540, 940), (560, 640, 860), (1040, 640, 870), (690, 600, 730), (920, 600, 740)): shaft(x, a, b)
hall(600, 620, 170, 92, 0); hall(836, 612, 180, 98, 0, 'ff9be6'); hall(420, 712, 200, 108, 0, 'ffa8c8'); hall(660, 744, 280, 150, 0); hall(975, 716, 220, 112, 0, 'c58bff'); hall(470, 862, 150, 74, 0, '7fd4e0'); hall(1040, 868, 170, 78, 0)
# snow in the air
for _ in range(260): c.arc(r.random() * W, r.random() * 700, r.uniform(.6, 1.7), 0, 7); c.set_source_rgba(*rgb('ffffff', r.uniform(.15, .55))); c.fill()
s.write_to_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'city.png'))
