# -*- coding: utf-8 -*-
"""数字校验：trending.json 前 10 的合计/今日新增/中位数必须逐项出现在海报源 HTML。
用法: python verify_poster.py trending.json poster-src.html
"""
import argparse, io, json, re, sys


def num(v):
    m = re.search(r'\d+', str(v).replace(',', ''))
    return int(m.group()) if m else 0


p = argparse.ArgumentParser(description='校验海报数字与 trending.json 逐项一致')
p.add_argument('json', help='trending.json')
p.add_argument('src', help='poster-src.html（模板渲染结果，非内联版）')
a = p.parse_args()

data = json.load(io.open(a.json, encoding='utf-8'))[:10]
html = io.open(a.src, encoding='utf-8').read()
fails = []

stars = [num(r['stars']) for r in data]
today = [num(r['today']) for r in data]
s = sorted(today)
med = (s[4] + s[5]) / 2 if len(s) % 2 == 0 else s[len(s) // 2]

for r, st, td in zip(data, stars, today):
    if r['repo'] not in html:
        fails.append('repo missing: %s' % r['repo'])
    if ('%s\u2605' % format(st, ',')) not in html:
        fails.append('stars mismatch: %s %s' % (r['repo'], st))
    if ('+%s' % format(td, ',')) not in html:
        fails.append('today mismatch: %s +%s' % (r['repo'], td))

checks = [
    ('sum stars', format(sum(stars), ',')),
    ('sum today', '+%s' % format(sum(today), ',')),
    ('median today', '+%s' % format(int(med), ',')),
]
for name, val in checks:
    if val not in html:
        fails.append('stats missing: %s %s' % (name, val))

if '\u589e\u661f\u4e3a\u5feb\u7167\u503c' not in html:
    fails.append('footer missing snapshot note')

if fails:
    print('FAIL')
    for f in fails:
        print(' ', f)
    sys.exit(1)
print('PASS | rows=%d sum=%s today=+%s med=+%s all numbers in %s' % (
    len(data), format(sum(stars), ','), format(sum(today), ','), format(int(med), ','), a.src))
