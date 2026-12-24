#!/usr/bin/env python3
"""Puts the four emblems side by side, on the two grounds of the family.
usage: pip install cairocffi numpy pillow fonttools, then portrait.py LibreBodoni-Regular.ttf EMPEROR SPLENDIDA HUMBOLDT CANARY   (clones)"""
import sys
import cairocffi as cairo, numpy as np
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from PIL import Image

W, H, S, EM, SIDE = 1440, 440, 4, 52, 290
GROUND = {'light': ((0xf2, 0xf5, 0xf4), (0xff, 0xfc, 0xf5), (0x10, 0x24, 0x37)), 'dark': ((0x14, 0x2f, 0x45), (0x08, 0x17, 0x26), (0xf8, 0xf6, 0xef))}


def letters(font, name, middle, base):
    """Coverage of a name in Libre Bodoni, set around `middle`"""
    f = TTFont(font); g = f.getGlyphSet(); cmap = f.getBestCmap(); u = f['head'].unitsPerEm
    glyphs = [g[cmap[ord(c)]] for c in name]; at = middle - sum(q.width for q in glyphs) * EM / u / 2
    s = cairo.ImageSurface(cairo.FORMAT_A8, W * S, H * S); c = cairo.Context(s); c.scale(S)
    for q in glyphs:
        pen = DecomposingRecordingPen(g); q.draw(pen); c.save(); c.translate(at, base); c.scale(EM / u, -EM / u); now = (0, 0)
        for op, p in pen.value:
            if op == 'moveTo': c.move_to(*p[0]); now = p[0]
            elif op == 'lineTo': c.line_to(*p[0]); now = p[0]
            elif op == 'qCurveTo':
                p = list(p)
                for i in range(len(p) - 1):
                    e = p[-1] if i == len(p) - 2 else ((p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2); m = p[i]
                    c.curve_to(now[0] + 2 / 3 * (m[0] - now[0]), now[1] + 2 / 3 * (m[1] - now[1]), e[0] + 2 / 3 * (m[0] - e[0]), e[1] + 2 / 3 * (m[1] - e[1]), *e); now = e
            elif op == 'curveTo': c.curve_to(*p[0], *p[1], *p[2]); now = p[2]
            else: c.close_path()
        c.restore(); c.fill(); at += q.width * EM / u
    s.flush(); return np.frombuffer(s.get_data(), np.uint8).reshape(H * S, -1)[:, :W * S].reshape(H, S, W, S).mean((1, 3))[..., None] / 255


if __name__ == '__main__':
    if len(sys.argv) != 6: sys.exit(__doc__)
    names = ['Emperor', 'Splendida', 'Humboldt', 'Canary']
    y, x = np.mgrid[0:H, 0:W]; r = ((3 * x + 2 * y) / (3 * W + 2 * H))[..., None]
    for ground, (a, b, ink) in GROUND.items():
        im = np.array(a) * (1 - r) + np.array(b) * r
        for i, (name, folder) in enumerate(zip(names, sys.argv[2:])):
            middle = W * (2 * i + 1) / 8
            p = np.array(Image.open(f'{folder}/design/mascot.png').convert('RGBA').convert('RGBa').resize((SIDE, SIDE), Image.LANCZOS)).astype(float)
            l = round(middle - SIDE / 2); part = im[36:36 + SIDE, l:l + SIDE]; part[:] = part * (1 - p[..., 3:] / 255) + p[..., :3]
            m = letters(sys.argv[1], name, middle, 392); im = im * (1 - m) + np.array(ink) * m
        Image.fromarray(im.clip(0, 255).round().astype(np.uint8), 'RGB').save(f'{ground}.png')
