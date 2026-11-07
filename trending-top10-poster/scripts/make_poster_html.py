# -*- coding: utf-8 -*-
"""trending.json -> 海报源 HTML（模板 tokens 渲染）。
用法: python make_poster_html.py trending.json --date 2026-11-07 --scene hero.jpg \
        [--descs descs.zh.json] [--out poster-src.html] [--template PATH] [--chips "A,B"]
"""
import argparse, html, io, json, os, re, sys

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PALETTE = ['#6db3ff', '#a9d94e', '#ff7d6b'] + ['#8fa2ff'] * 7
ROW = '''      <div class="row" style="--c:{color}">
        <div class="rank">#{rank}</div>
        <div class="main">
          <div class="repo">{repo}{chip}</div>
          <div class="desc">{desc}</div>
        </div>
        <div class="nums">
          <div class="line"><span class="stars">{stars}\u2605</span><span class="today">+{today}<small>/24h</small></span></div>
          <div class="track"><div class="fill" style="width:{w}%"></div></div>
        </div>
      </div>'''

def num(v):
    m = re.search(r'\d+', str(v).replace(',', ''))
    return int(m.group()) if m else 0

p = argparse.ArgumentParser()
p.add_argument('json')
p.add_argument('--date', required=True)
p.add_argument('--scene', required=True)
p.add_argument('--descs', help='JSON: repo -> 中文一句话简介')
p.add_argument('--out', default='poster-src.html')
p.add_argument('--template', default=os.path.join(SKILL, 'templates', 'poster-template.html'))
p.add_argument('--chips', default='NO WATERMARK,MASCOTS TOP 3')
p.add_argument('--source', default='GitHub Trending')
p.add_argument('--gen-note', default='')
p.add_argument('--hero-h', type=int, default=400, help='hero 画框高度 px，按内容带比例适配；<=0 出无配图降级版')
p.add_argument('--row-pad', type=int, default=6, help='行卡纵向 padding px（hero 高时用来压竖向预算）')
p.add_argument('--row-gap', type=int, default=5, help='行卡间距 px')
a = p.parse_args()

data = json.load(io.open(a.json, encoding='utf-8'))[:10]
assert len(data) == 10, 'need 10 rows, got %d' % len(data)
descs = json.load(io.open(a.descs, encoding='utf-8')) if a.descs else {}

stars = [num(r['stars']) for r in data]
today = [num(r['today']) for r in data]
tmax = max(today) or 1
s = sorted(today)
med = (s[4] + s[5]) / 2 if len(s) % 2 == 0 else s[len(s) // 2]

rows = []
for r, st, td in zip(data, stars, today):
    lang = r.get('lang') or u'\u5176\u4ed6'
    desc = descs.get(r['repo']) or r.get('desc', '')
    chip = '<span class="chip">%s</span>' % html.escape(lang)
    rows.append(ROW.format(
        color=PALETTE[r['rank'] - 1], rank=r['rank'], repo=html.escape(r['repo']),
        chip=chip, desc=html.escape(desc),
        stars=format(st, ','), today=format(td, ','),
        w='%g' % round(td / tmax * 100, 1)))

stats = (u'\u524d 10 \u5408\u8ba1 %s\u2605<span class="sep">\uff5c</span>'
         u'\u4eca\u65e5\u65b0\u589e <span class="plus">+%s\u2605</span>'
         u'<span class="sep">\uff5c</span>\u589e\u661f\u4e2d\u4f4d\u6570 +%s') % (
    format(sum(stars), ','), format(sum(today), ','), format(int(med), ','))

tpl = io.open(a.template, encoding='utf-8').read()
row_pad = 31 if a.hero_h <= 0 else a.row_pad  # 无配图降级时放大行卡，填满版面
out = (tpl.replace('%%TITLE%%', u'GitHub \u70ed\u699c Top 10 \u00b7 ' + a.date)
          .replace('%%STATS%%', stats)
          .replace('%%SCENE_IMG%%', a.scene)
          .replace('%%HERO_H%%', str(max(a.hero_h, 0)))
          .replace('%%ROW_PAD%%', str(row_pad))
          .replace('%%ROW_GAP%%', str(a.row_gap))
          .replace('%%ROWS%%', '\n'.join(rows))
          .replace('%%FOOTER_DATE%%', a.date)
          .replace('%%FOOTER_SRC%%', a.source)
          .replace('%%FOOTER_GEN%%', (u' \u00b7 ' + a.gen_note) if a.gen_note else '')
          .replace('%%FOOTER_CHIPS%%', ''.join(
              '<div class="chip">%s</div>' % html.escape(c.strip()) for c in a.chips.split(',') if c.strip())))
leftover = re.findall(r'%%[A-Z_]+%%', out)
assert not leftover, 'unfilled tokens: %s' % leftover
if a.hero_h <= 0:  # 生图失败降级：去掉 hero 区块
    out, n = re.subn(r'<div class="hero">\s*<img[^>]*>\s*</div>', '', out)
    assert n == 1, 'hero block not matched: %d' % n
io.open(a.out, 'w', encoding='utf-8').write(out)
print('%s -> %s | rows=%d sum=%s today=+%s med=+%s' % (
    a.json, a.out, len(data), format(sum(stars), ','), format(sum(today), ','), format(int(med), ',')))
