#!/usr/bin/env python3
"""Draws the experiments of this folder in raised enamel, as the four emblems are drawn: Emperor Lang I, Empress Charlotte and their crowns.
The way of drawing is that of design/render.py in Canary. The Emperor's outlines are those of design/relief in Emperor.
usage: pip install cairocffi numpy pillow scipy, then relief.py"""
import math, os, re
import cairocffi as cairo, numpy as np
from PIL import Image
from scipy import ndimage
S, Q = 2, 2                      # samples across a point while drawing, and points for each one of the picture
INK = {k: tuple(tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) for c in v.split()) for k, v in {
    'line': '143754 081528', 'ice': 'd6f4f5 93cacc', 'white': 'fffefa f5f9f5', 'pupil': '061726 030a20', 'midnight': '315588 0c203b',
    'patch': 'ffdb6d ffa217', 'flame': 'ff9f0f d74a19', 'light': 'fff292 f9ad16',
    'violet': 'a873f0 4d1f9c', 'violet2': '8d55dc 3b1580', 'seam': '3a1c72 1d0b45', 'felt': 'd9c8f6 a88fd6', 'amethyst': 'c58bff 5a1fb4',
    'gold': 'ffe58c d8921c', 'gold2': 'f7c84e a8650f', 'diamond': 'f0ffff 7fc4da', 'pearl': 'ffffff cfd9e2',
    'rose': 'ffe6fd ffb7f2', 'rose2': 'ffd4fb f49ae4', 'roseseam': 'c465b4 8a3a80', 'rosefelt': 'fff0fe ffd4fb', 'ruby': 'ff9be6 c2378f', 'silver': 'f7fbff 9db2c9', 'silver2': 'd8e4f0 7288a4',
    'blush': 'fff0c4 ffc46b', 'lilac': 'ffd4fb d77fd0', 'dusk': '4d5a96 161f4a'}.items()}
def trace(c, path):
    t = re.findall(r'[MLCZ]|-?\d+(?:\.\d+)?', path); i = 0
    while i < len(t):
        k = t[i]; i += 1; n = {'M': 2, 'L': 2, 'C': 6, 'Z': 0}[k]
        while True:
            p = [float(v) for v in t[i:i + n]]; i += n; {'M': c.move_to, 'L': c.line_to, 'C': c.curve_to, 'Z': c.close_path}[k](*p)
            if i >= len(t) or t[i].isalpha(): break
def dot(x, y, r, ry=None): k = .5523; ry = ry or r; return f'M {x - r} {y} C {x - r} {y - k * ry} {x - k * r} {y - ry} {x} {y - ry} C {x + k * r} {y - ry} {x + r} {y - k * ry} {x + r} {y} C {x + r} {y + k * ry} {x + k * r} {y + ry} {x} {y + ry} C {x - k * r} {y + ry} {x - r} {y + k * ry} {x - r} {y} Z'
def along(p, t): a, b, c, d = p; u = 1 - t; return tuple(u**3 * a[i] + 3 * u * u * t * b[i] + 3 * u * t * t * c[i] + t**3 * d[i] for i in (0, 1))
def cubic(p): return 'M %g %g C %g %g %g %g %g %g' % tuple(v for q in p for v in q)
def mirror(p): return [(1000 - x, y) for x, y in p]
SOFT = {'violet': 'seam', 'violet2': 'seam', 'rose': 'roseseam', 'rose2': 'roseseam'}       # and the colour of their shadows
class Piece:
    """body: outlines that together make the silhouette. plates: (paint, outline) or (paint, line, width), later ones on top"""
    def __init__(s, body, plates, edge=None): s.body, s.plates, s.edge = body, plates, edge or {}
def picture(w, h, pieces, scale=1., edge=(('ice', 40), ('line', 23))):
    """pieces: (piece, a function that sets up the place). w, h in units. Gives RGBA"""
    W, H = round(w * scale) * Q, round(h * scale) * Q; f = scale * Q * S
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W * S, H * S); c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_NONE); c.set_miter_limit(4.5); c.set_line_join(cairo.LINE_JOIN_ROUND); names = [None]; c.scale(f)
    def ink(k): names.append(k); n = len(names) - 1; c.set_source_rgb((n >> 8) / 255, (n & 255) / 255, 0)
    for k, wide in edge:
        ink(k)
        for piece, place in pieces:
            c.save(); place(c); z = math.hypot(*c.user_to_device_distance(1, 0)) / f
            for b in piece.body: trace(c, b); c.fill_preserve(); c.set_line_width(max(2 * piece.edge.get(k, wide) / z, .01)); c.stroke()
            c.restore()
    for piece, place in pieces:
        c.save(); place(c); c.new_path()
        for b in piece.body: trace(c, b)
        c.clip()
        for p in piece.plates:
            ink(p[0]); trace(c, p[1])
            if len(p) > 2: c.set_line_width(p[2]); c.set_line_cap(cairo.LINE_CAP_BUTT); c.stroke()
            else: c.fill()
        c.restore()
    s.flush(); raw = np.frombuffer(s.get_data(), np.uint8).reshape(H * S, W * S, 4); ids = raw[..., 2].astype(np.int32) * 256 + raw[..., 1]
    one = np.array([names.index('line') if k == 'line' else i for i, k in enumerate(names)]); mid = one[ids[S // 2::S, S // 2::S]]
    same = np.ones((H, W), bool)
    for a, d in ((0, 1), (0, -1), (1, 1), (1, -1)): same &= np.roll(mid, d, a) == mid
    dist = ndimage.distance_transform_edt(same & (mid > 0)) * 3
    d = np.minimum(dist / Q, 48.); h = np.where(mid > 0, d * (96 - d) / 2304 * 3.4 * Q, 0)
    # Velvet is stuffed: it goes on rising far from its edge, and has no folds
    soft = np.array([k in SOFT for k in names])[mid]
    if soft.any():
        r = 105 * scale * Q; e = np.minimum(dist / 3, r); puff = np.sqrt(np.maximum(r * r - (r - e) ** 2, 0)) * .62
        for i in np.unique(mid[soft]):          # smoothed inside each puff only
            on = mid == i; y0, x0 = np.argwhere(on).min(0); y1, x1 = np.argwhere(on).max(0) + 1; w = on[y0:y1, x0:x1].astype(float); z = puff[y0:y1, x0:x1] * w
            for _ in range(3): z = ndimage.gaussian_filter(z, 7 * scale * Q) / np.maximum(ndimage.gaussian_filter(w, 7 * scale * Q), 1e-6) * w
            edge_ = np.minimum(dist[y0:y1, x0:x1] / 3 / (9 * scale * Q), 1); h[y0:y1, x0:x1] = np.where(on[y0:y1, x0:x1], z * (.35 + .65 * edge_), h[y0:y1, x0:x1])
    gy, gx = np.gradient(h); light = (.72 + gx * .42 + gy * .55) / np.sqrt(gx * gx + gy * gy + 1) / .72
    k = np.array([1, 6, 15, 20, 15, 6, 1]); k = np.convolve(np.convolve(k, k), [1, 2, 1]); r = len(k) // 2; num = np.zeros((H, W)); den = np.zeros((H, W))
    for v in range(-r, r + 1):
        for u in range(-r, r + 1): m = (np.roll(mid, (v, u), (0, 1)) == mid) * (k[v + r] * k[u + r]); num += m * np.roll(light, (v, u), (0, 1)); den += m
    light = num / den; y, x = np.mgrid[0:H, 0:W]; ramp = np.minimum((2 * y / H + x / W) / 3 * 1.1, 1)[..., None]
    a = np.array([INK[k][0] if k else (0, 0, 0) for k in names], float); b = np.array([INK[k][1] if k else (0, 0, 0) for k in names], float); hard = np.array([.30 if k in ('line', 'pupil') else .62 if k in ('violet', 'violet2', 'rose', 'rose2') else .58 for k in names])
    shade = np.array([INK[SOFT[k]][0] if k in SOFT else (0, 0, 0) for k in names], float); velvet = np.array([k in SOFT for k in names])
    out = np.zeros((H, W, 4)); block = ids.reshape(H, S, W, S).transpose(0, 2, 1, 3).reshape(H, W, S * S)
    for j in range(S * S):
        i = block[..., j]; on = i > 0; base = a[i] * (1 - ramp) + b[i] * ramp; q = 1 + (light - 1)[..., None] * hard[i][..., None]
        dark = np.clip(1 - q, 0, .75) * 1.25; plain = np.where(velvet[i][..., None], np.where(q < 1, base * (1 - dark) + shade[i] * dark, base * np.minimum(q, 1.25)), base * q)
        out[..., :3] += np.where(on[..., None], np.clip(plain + np.maximum(q - 1.012, 0) * (255 - base) * .62, 0, 255), 0); out[..., 3] += on
    out = out.reshape(H // Q, Q, W // Q, Q, 4).sum((1, 3)); n = np.maximum(out[..., 3:], 1)
    return Image.fromarray(np.concatenate([out[..., :3] / n, out[..., 3:] / (S * Q) ** 2 * 255], 2).round().astype(np.uint8), 'RGBA')
# ==== the crown of Lang I: four puffs of violet velvet, three visible arches, a rim of gold with its felt turned out
def drop(x, y, s, a=0):          # the golden patch beside his head, standing upright
    pts = [(0, -120), (26, -78), (46, -44), (46, -8), (46, 26), (22, 44), (0, 44), (-22, 44), (-46, 26), (-46, -8), (-46, -44), (-26, -78), (0, -120)]; q = [(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a))) for u, v in pts]
    return 'M %g %g ' % q[0] + ' '.join('C %g %g %g %g %g %g' % tuple(v for p in q[i:i + 3] for v in p) for i in range(1, 13, 3)) + ' Z'
def star(x, y, r, n=4, inner=.30):
    q = [(x + (r if i % 2 == 0 else r * inner) * math.sin(math.pi * i / n), y - (r if i % 2 == 0 else r * inner) * math.cos(math.pi * i / n)) for i in range(2 * n)]; return 'M ' + ' L '.join('%g %g' % p for p in q) + ' Z'
def lang():
    cap = 'M 232 720 C 60 640 40 372 236 292 C 330 254 440 262 500 300 C 560 262 670 254 764 292 C 960 372 940 640 768 720 Z'
    rim = 'M 192 700 C 264 750 380 767 500 767 C 620 767 736 750 808 700 L 806 800 C 730 852 620 872 500 872 C 380 872 270 852 194 800 Z'
    felt = 'M 196 806 C 270 856 380 878 500 878 C 620 878 730 856 804 806 C 836 812 842 850 812 868 C 740 918 620 940 500 940 C 380 940 260 918 188 868 C 158 850 164 812 196 806 Z'
    side = [(276, 752), (150, 560), (214, 330), (486, 306)]; orb = dot(500, 232, 54); top = star(500, 122, 92)
    body = [cap, rim, felt, orb, top] + [drop(x, y, s, a) for x, y, s, a in ((232, 700, .86, -.20), (386, 742, .92, -.06), (614, 742, .92, .06), (768, 700, .86, .20))] + [drop(500, 742, 1.12)]
    p = [('seam', cap),
         ('violet2', 'M 262 780 L 252 716 C 84 640 66 392 240 314 C 296 290 350 286 396 292 C 250 350 200 540 300 790 Z'), ('violet2', 'M 738 780 L 748 716 C 916 640 934 392 760 314 C 704 290 650 286 604 292 C 750 350 800 540 700 790 Z'),
         ('violet', 'M 322 800 C 236 580 296 360 430 306 C 456 300 474 306 482 318 L 474 800 Z'), ('violet', 'M 678 800 C 764 580 704 360 570 306 C 544 300 526 306 518 318 L 526 800 Z')]
    for q in (side, mirror(side)): p += [('line', cubic(q), 74), ('gold', cubic(q), 52)]
    p += [('line', 'M 500 306 L 500 800', 84), ('gold', 'M 474 306 L 526 306 L 532 800 L 468 800 Z')]
    for q in (side, mirror(side)):
        for t in (.12, .25, .38, .51, .64, .77, .89): x, y = along(q, t); p += [('line', dot(x, y, 18)), ('pearl', dot(x, y, 13))]
    for i in range(6): y = 350 + 52 * i; p += [('line', dot(500, y, 20)), ('pearl', dot(500, y, 15))]
    p += [('line', rim), ('gold', 'M 204 712 C 280 758 390 778 500 778 C 610 778 720 758 796 712 L 792 790 C 720 838 610 858 500 858 C 390 858 280 838 208 790 Z')]
    for x, y, s, a in ((232, 700, .86, -.20), (768, 700, .86, .20), (386, 742, .92, -.06), (614, 742, .92, .06), (500, 742, 1.12, 0)): p += [('line', drop(x, y, s, a)), ('gold', drop(x, y - 2 * s, s * .80, a)), ('line', drop(x, y + 2, s * .44, a)), ('amethyst' if x != 500 else 'diamond', drop(x, y + 2, s * .33, a))]
    for x, y, r, k in ((300, 806, 21, 'diamond'), (440, 828, 21, 'amethyst'), (560, 828, 21, 'amethyst'), (700, 806, 21, 'diamond')): p += [('line', dot(x, y, r + 8, r + 5)), (k, dot(x, y, r, r - 3))]
    for x, y in ((232, 772), (366, 820), (634, 820), (768, 772), (500, 832)): p += [('line', dot(x, y, 15)), ('pearl', dot(x, y, 10))]
    p += [('line', felt), ('felt', 'M 200 812 C 280 862 390 883 500 883 C 610 883 720 862 800 812 C 826 818 834 852 810 866 C 738 916 622 938 500 938 C 378 938 262 916 190 866 C 166 852 174 818 200 812 Z')]
    p += [('line', 'M 452 286 L 548 286 L 540 318 L 460 318 Z'), ('gold2', 'M 462 290 L 538 290 L 532 310 L 468 310 Z'), ('line', orb), ('diamond', dot(500, 232, 42)), ('line', 'M 444 226 C 470 242 530 242 556 226 L 556 246 C 530 262 470 262 444 246 Z'), ('gold', 'M 452 232 C 476 246 524 246 548 232 L 548 242 C 524 256 476 256 452 242 Z'),
          ('line', top), ('gold', star(500, 122, 72)), ('light', star(500, 122, 34))]
    return Piece(body, p)
# ==== the crown of Charlotte: two halves of rose velvet as one shell, silver waves and pearls
def wave(x, y, s, f=1): t = lambda u, v: (x + f * s * u, y + s * v); q = [t(*p) for p in ((-50, 46), (-46, -6), (-20, -70), (30, -84), (58, -90), (74, -62), (56, -46), (44, -36), (28, -44), (32, -58), (8, -44), (6, 8), (50, 46))][::f]; return 'M %g %g ' % q[0] + ' '.join('C %g %g %g %g %g %g' % tuple(v for p in q[i:i + 3] for v in p) for i in range(1, 13, 3)) + ' Z'
def charlotte():
    cap = 'M 262 716 C 130 640 150 452 296 398 C 384 366 462 384 500 436 C 538 384 616 366 704 398 C 850 452 870 640 738 716 Z'
    rim = 'M 218 703 C 292 747 392 763 500 763 C 608 763 708 747 782 703 L 780 778 C 710 824 610 842 500 842 C 390 842 290 824 220 778 Z'
    felt = 'M 224 786 C 292 828 390 848 500 848 C 610 848 708 828 776 786 C 804 792 810 824 782 840 C 712 884 610 902 500 902 C 390 902 288 884 218 840 C 190 824 196 792 224 786 Z'
    a = [(262, 736), (176, 560), (250, 420), (486, 440)]
    W = [(290, 706, 1.0, -1), (392, 722, 1.2, -1), (710, 706, 1.0, 1), (608, 722, 1.2, 1)]; orb = dot(500, 384, 44)
    body = [cap, rim, felt, orb, drop(500, 690, 1.35)] + [wave(*w) for w in W]
    p = [('roseseam', cap), ('rose2', 'M 290 770 L 280 712 C 152 640 170 470 304 416 C 340 404 372 402 402 410 C 280 470 256 610 330 780 Z'), ('rose2', 'M 710 770 L 720 712 C 848 640 830 470 696 416 C 660 404 628 402 598 410 C 720 470 744 610 670 780 Z'),
         ('rose', 'M 348 790 C 280 636 306 478 424 416 C 462 412 484 434 490 460 L 490 790 Z'), ('rose', 'M 652 790 C 720 636 694 478 576 416 C 538 412 516 434 510 460 L 510 790 Z')]
    for q in (a, mirror(a)): p += [('line', cubic(q), 58), ('silver', cubic(q), 38)]
    for q in (a, mirror(a)):
        for t in (.2, .34, .48, .62, .76, .9): x, y = along(q, t); p += [('line', dot(x, y, 16)), ('pearl', dot(x, y, 11.5))]
    for w in W: p += [('line', wave(*w), 22), ('silver', wave(*w))]
    p += [('line', rim), ('silver', 'M 230 714 C 302 756 396 774 500 774 C 604 774 698 756 770 714 L 766 770 C 698 812 604 828 500 828 C 396 828 302 812 234 770 Z')]
    p += [('line', drop(500, 690, 1.35)), ('silver', drop(500, 687, 1.10)), ('line', drop(500, 694, .76)), ('ruby', drop(500, 694, .62))]
    for x, y, r, k in ((290, 768, 17, 'ruby'), (396, 792, 17, 'pearl'), (500, 800, 18, 'ruby'), (604, 792, 17, 'pearl'), (710, 768, 17, 'ruby')): p += [('line', dot(x, y, r + 7, r + 4)), (k, dot(x, y, r, r - 3))]
    p += [('line', felt), ('rosefelt', 'M 228 791 C 298 833 394 853 500 853 C 606 853 702 833 772 791 C 796 797 800 826 780 838 C 710 882 608 900 500 900 C 392 900 290 882 220 838 C 200 826 204 797 228 791 Z')]
    p += [('line', 'M 462 420 L 538 420 L 532 452 L 468 452 Z'), ('silver2', 'M 470 426 L 530 426 L 526 444 L 474 444 Z'), ('line', orb), ('pearl', dot(500, 384, 33))]
    return Piece(body, p)
# ==== the birds
def outline(v):                  # as birds.rs in Emperor writes them: pairs for lines, and -1 before the six numbers of a curve
    o = 'M %g %g ' % tuple(v[:2]); i = 2
    while i < len(v):
        if v[i] == -1: o += 'C %g %g %g %g %g %g ' % tuple(v[i + 1:i + 7]); i += 7
        else: o += 'L %g %g ' % tuple(v[i:i + 2]); i += 2
    return o + 'Z'
FRONT = [-1, 249, 220, 346, 58, 502, 58, -1, 591, 58, 646, 105, 690, 161, -1, 785, 134, 894, 119, 938, 124, -1, 871, 169, 769, 236, 727, 286, -1, 666, 358, 698, 432, 755, 519, -1, 810, 599, 843, 692, 841, 774, -1, 765, 861, 650, 935, 526, 963, -1, 356, 944, 193, 865, 84, 732]
CHEST = [('ice', [299, 866, -1, 330, 714, 459, 643, 553, 544, -1, 606, 489, 628, 435, 643, 371, -1, 659, 484, 728, 555, 765, 635, -1, 790, 686, 804, 724, 805, 763, -1, 734, 838, 625, 899, 518, 927, -1, 442, 917, 360, 892, 299, 866]),
         ('white', [299, 866, -1, 330, 714, 459, 643, 553, 544, -1, 606, 489, 628, 435, 643, 371, -1, 657, 481, 721, 545, 753, 614, -1, 713, 737, 611, 850, 501, 923, -1, 413, 911, 355, 889, 299, 866])]
PATCH = [256, 740, -1, 342, 566, 310, 335, 438, 285, -1, 528, 248, 590, 311, 546, 413, -1, 509, 497, 378, 570, 256, 740]; GLOW = [256, 740, -1, 352, 531, 446, 506, 520, 399, -1, 463, 530, 334, 609, 256, 740]; SHINE = [365, 435, -1, 378, 347, 412, 302, 460, 299, -1, 411, 325, 410, 366, 397, 403, -1, 383, 441, 370, 455, 355, 473]
BILL = [632, 281, -1, 699, 230, 809, 179, 886, 149, -1, 778, 208, 708, 273, 669, 340]; UNDER = [669, 340, 654, 316, -1, 695, 270, 743, 236, 815, 192, -1, 756, 237, 708, 278, 669, 340]
EYE = [('ice', dot(555, 197, 39)), ('pupil', dot(557, 197, 27)), ('white', dot(565, 188, 10))]
def bird(back, wing, colours):
    a, b, c, d, e = colours; body = outline(back + FRONT)
    return Piece([body], [('line', body), ('midnight' if a == 'patch' else 'dusk', outline(wing))] + [(k, outline(v)) for k, v in CHEST] + [(a, outline(PATCH)), (b, outline(GLOW)), (c, outline(SHINE)), (d, outline(BILL)), (e, outline(UNDER))] + EYE, {'ice': 21, 'line': 0})
def emperor(): return bird([84, 732, 119, 612, 174, 612, 193, 548, 139, 548, 162, 484, 217, 484, 235, 420, 182, 420], [207, 389, -1, 270, 186, 375, 85, 495, 85, -1, 544, 85, 601, 105, 643, 151, -1, 535, 104, 365, 119, 282, 376, 258, 457, 236, 520, 191, 520, 199, 498, 227, 498, 263, 389], ('patch', 'flame', 'light', 'patch', 'flame'))
# Her outlines are those of design/render.py in Empress
def empress(): return Piece(['M 98 770 C 122 664 196 566 238 462 C 262 402 266 338 288 270 C 326 150 414 80 520 80 C 606 80 660 122 692 176 C 780 150 874 142 920 148 C 852 188 766 248 726 298 C 676 366 700 440 750 522 C 802 606 832 692 830 772 C 756 862 648 930 530 958 C 372 942 212 884 98 770 Z'], [('line', 'M 98 770 C 122 664 196 566 238 462 C 262 402 266 338 288 270 C 326 150 414 80 520 80 C 606 80 660 122 692 176 C 780 150 874 142 920 148 C 852 188 766 248 726 298 C 676 366 700 440 750 522 C 802 606 832 692 830 772 C 756 862 648 930 530 958 C 372 942 212 884 98 770 Z'), ('dusk', 'M 312 286 C 346 178 420 108 516 108 C 566 108 612 126 646 162 C 540 124 408 148 354 300 C 334 372 332 428 298 492 C 262 558 216 618 178 690 L 132 700 C 172 596 246 516 274 440 C 292 390 296 340 312 286 Z'), ('ice', 'M 318 872 C 350 726 474 656 562 556 C 612 498 636 444 648 384 C 662 490 726 562 760 640 C 784 692 796 728 796 766 C 728 838 626 898 526 924 C 454 916 380 896 318 872 Z'), ('white', 'M 318 872 C 350 726 474 656 562 556 C 612 498 636 444 648 384 C 660 488 720 556 750 624 C 710 740 614 846 508 920 C 428 910 374 892 318 872 Z'), ('blush', 'M 268 768 C 366 612 344 402 454 330 C 534 282 594 340 550 436 C 514 520 386 616 268 768 Z'), ('ruby', 'M 268 768 C 372 578 464 536 536 420 C 508 528 388 624 268 768 Z'), ('white', 'M 396 462 C 404 392 430 354 474 346 C 436 372 432 404 422 438 C 412 470 402 486 390 500 Z'), ('lilac', 'M 640 296 C 702 246 806 196 874 170 C 776 224 710 284 674 346 Z'), ('ruby', 'M 674 346 L 660 326 C 700 282 746 248 808 210 C 754 250 710 288 674 346 Z'), ('ice', 'M 480 192 C 500 196 512 190 524 178 C 548 158 590 164 602 194 C 612 224 592 252 562 252 C 534 252 520 234 512 216 C 504 208 492 202 480 192 Z')] + [('pupil', dot(562, 208, 30)), ('white', dot(571, 198, 11))], {'ice': 21, 'line': 0})
def at(x, y, z=1, turn=0, flip=False):
    def f(c):
        c.translate(x, y)
        if flip: c.scale(-1, 1)
        c.scale(z); c.rotate(math.radians(turn))
    return f
def then(*steps):
    def f(c):
        for g in steps: g(c)
    return f
LANG = then(at(480, 128, .50, -13), at(-500, -905)); CHARLOTTE = then(at(500, 136, .47, -13), at(-500, -872))      # where the crown sits on the head
def couple(place_l, place_c): return [(emperor(), place_l), (lang(), then(place_l, LANG)), (empress(), place_c), (charlotte(), then(place_c, CHARLOTTE))]
if __name__ == '__main__':
    import sys; here = os.path.dirname(os.path.abspath(__file__)); out = lambda n: os.path.join(here, n); only = sys.argv[1:]
    if not only or 'crowns' in only: picture(1000, 1000, [(lang(), at(35, 52, .93))], .75).save(out('crown-lang.png')); picture(1000, 1000, [(charlotte(), at(0, -120))], .75).save(out('crown-charlotte.png'))
    if not only or 'couple' in only: picture(1900, 1400, couple(at(10, 385), at(1800, 548, .83, 0, True)), .62, (('ice', 31), ('line', 14))).save(out('couple.png'))
