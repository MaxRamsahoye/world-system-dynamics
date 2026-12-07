#!/usr/bin/env python3
"""Make the favicons and the link preview (preview.png): the site's mark, a
Doomsday Clock close to midnight. A dial in the ink, the hands a few minutes
to twelve, and the time left (the sliver between the minute hand and
midnight) in crimson. The loading screen draws the same clock, its minute
hand ticking from a quarter to to here (MINUTE below, kept in step with it).

Usage (from the repository root): python3 tools/make-favicon.py   (needs Pillow)
"""
import math
from PIL import Image, ImageDraw

MINUTE = -18          # degrees from twelve: three minutes to midnight
HOUR = -1.5           # the hour hand, as at 11:57
LIGHT = {'ink': '#000000', 'red': '#dc143c'}
DARK = {'ink': '#ffffff', 'red': '#ff4d6a'}


def mark(size, cols, bg=None, pad=0.0, scale=8):
    S = size * scale
    im = Image.new('RGBA', (S, S), bg or (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    small = size <= 48
    c = S / 2
    R = S / 2 - S * pad                 # outer edge of the dial
    ring = R * (0.13 if small else 0.075)
    inner = R - ring

    def pt(deg, r):
        a = math.radians(deg - 90)
        return (c + r * math.cos(a), c + r * math.sin(a))

    # the time left: the sliver from the minute hand to midnight
    wr = inner * (0.98 if small else 0.9)
    d.pieslice([c - wr, c - wr, c + wr, c + wr], MINUTE - 90, -90, fill=cols['red'])

    # the dial
    d.ellipse([c - R, c - R, c + R, c + R], outline=cols['ink'], width=round(ring))

    # the hours, as dots (only the quarters on the small icons)
    if not small:
        for h in range(12):
            r = R * (0.05 if h % 3 == 0 else 0.03)
            x, y = pt(h * 30, inner - R * 0.13)
            if h == 0:
                continue                # midnight: the sliver meets it
            d.ellipse([x - r, y - r, x + r, y + r], fill=cols['ink'])

    # the hands
    def hand(deg, length, width):
        x, y = pt(deg, length)
        d.line([(c, c), (x, y)], fill=cols['ink'], width=round(width))
        r = width / 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=cols['ink'])

    if not small:                       # too small to tell apart: the minute hand alone
        hand(HOUR, inner * 0.58, R * 0.1)
    hand(MINUTE, inner * (0.98 if small else 0.9), R * (0.1 if small else 0.065))
    hr = R * (0.12 if small else 0.08)
    d.ellipse([c - hr, c - hr, c + hr, c + hr], fill=cols['ink'])
    return im.resize((size, size), Image.LANCZOS)


for name, cols in [('light', LIGHT), ('dark', DARK)]:
    mark(32, cols, pad=0.02).save('favicon/favicon-32-%s.png' % name)
    mark(192, cols, pad=0.06).save('favicon/favicon-192-%s.png' % name)
    ico = [mark(s, cols, pad=0.02) for s in (16, 32, 48)]
    ico[2].save('favicon/favicon-%s.ico' % name, sizes=[(16, 16), (32, 32), (48, 48)],
                append_images=ico[:2])
mark(180, LIGHT, bg='#ffffff', pad=0.18).convert('RGB').save('favicon/apple-touch-icon-light.png')
mark(180, DARK, bg='#000000', pad=0.18).convert('RGB').save('favicon/apple-touch-icon-dark.png')

# the link preview: the mark centred on white
prev = Image.new('RGB', (1200, 630), '#ffffff')
m = mark(260, LIGHT)
prev.paste(m, ((1200 - 260) // 2, (630 - 260) // 2), m)
prev.save('preview.png')
print('favicon/*, preview.png')
