#!/usr/bin/env python3
"""Make the favicons and the link preview (preview.png): the site's mark, the
four possible world-systems as a two-by-two grid, A red, B and C amber, D green
(the diagrams' colours; their lighter versions on the dark icons).

Usage (from the repository root): python3 tools/make-favicon.py   (needs Pillow)
"""
from PIL import Image, ImageDraw

LIGHT = ['#c8402f', '#d39222', '#d39222', '#3a8f55']
DARK = ['#e8604d', '#e9ac3f', '#e9ac3f', '#55b877']


def mark(size, colours, bg=None, pad=0.0, scale=4):
    S = size * scale
    im = Image.new('RGBA', (S, S), bg or (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    p = S * pad
    gap = (S - 2 * p) * 0.1
    cell = (S - 2 * p - gap) / 2
    r = cell * 0.08
    for i, c in enumerate(colours):
        x = p + (i % 2) * (cell + gap)
        y = p + (i // 2) * (cell + gap)
        d.rounded_rectangle([x, y, x + cell, y + cell], radius=r, fill=c)
    return im.resize((size, size), Image.LANCZOS)


for name, cols, bg in [('light', LIGHT, None), ('dark', DARK, None)]:
    mark(32, cols, pad=0.04).save('favicon/favicon-32-%s.png' % name)
    mark(192, cols, pad=0.08).save('favicon/favicon-192-%s.png' % name)
    mark(256, cols, pad=0.04).save('favicon/favicon-%s.ico' % name, sizes=[(16, 16), (32, 32), (48, 48)])
mark(180, LIGHT, bg='#ffffff', pad=0.2).convert('RGB').save('favicon/apple-touch-icon-light.png')
mark(180, DARK, bg='#000000', pad=0.2).convert('RGB').save('favicon/apple-touch-icon-dark.png')

# the link preview: the mark centred on white
prev = Image.new('RGB', (1200, 630), '#ffffff')
m = mark(220, LIGHT)
prev.paste(m, ((1200 - 220) // 2, (630 - 220) // 2), m)
prev.save('preview.png')
print('favicon/*, preview.png')
