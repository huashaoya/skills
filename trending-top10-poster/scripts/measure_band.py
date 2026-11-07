# -*- coding: utf-8 -*-
"""Measure content bounds of a generated scene image and suggest the poster band crop.
Usage: python measure_band.py scene.png [--box 960x400] [--anchor top|center|bottom] [--dark 170]
Output is ASCII-only (PS 5.1 GBK console safe).
"""
import argparse
import numpy as np
from PIL import Image

p = argparse.ArgumentParser()
p.add_argument('image')
p.add_argument('--box', help='target hero box WxH, e.g. 960x400; evaluates crop loss')
p.add_argument('--anchor', default='top', choices=['top', 'center', 'bottom'])
p.add_argument('--dark', type=int, default=170, help='dark pixel threshold g<')
p.add_argument('--min-px', type=int, default=3)
a = p.parse_args()

im = np.array(Image.open(a.image).convert('RGB')).astype(int)
H, W = im.shape[:2]
g = im.mean(axis=2)
sat = im.max(axis=2) - im.min(axis=2)
mask = (g < a.dark) | (sat > 60)
rows = np.where(mask.sum(axis=1) > a.min_px)[0]
cols = np.where(mask.sum(axis=0) > a.min_px)[0]
top, bot = int(rows.min()), int(rows.max())
left, right = int(cols.min()), int(cols.max())
print('image: %dx%d  content rows %d-%d (%d tall)  cols %d-%d' % (W, H, top, bot, bot - top, left, right))

if a.box:
    bw, bh = (int(x) for x in a.box.split('x'))
    scale = bw / W                      # cover scales by width
    shown = bh / scale                  # source height visible in the box
    span = bot - top
    if shown >= span:
        print('box %dx%d: content band %d fits fully (needs height %.0f); pad with fade/mask' % (bw, bh, span, span * scale))
    else:
        cut = span - shown
        if a.anchor == 'top':
            t, b = top, top + shown
        elif a.anchor == 'bottom':
            t, b = bot - shown, bot
        else:
            t, b = top + cut / 2, bot - cut / 2
        print('box %dx%d: will cut %.0f src px (anchor=%s, visible y %.0f-%.0f)' % (bw, bh, cut, a.anchor, t, b))
        print('  advice: box height %.0f at full width = zero loss, or soften edges with CSS mask' % (span * scale))
