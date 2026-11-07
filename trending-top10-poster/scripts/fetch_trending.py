# -*- coding: utf-8 -*-
"""抓取 GitHub Trending 页面并解析为 trending.json。
用法: python fetch_trending.py [--url URL] [--out-dir DIR]
输出: <out-dir>/trending-raw.html、<out-dir>/trending.json
"""
import argparse, io, json, os, re
import urllib.request
from bs4 import BeautifulSoup

p = argparse.ArgumentParser()
p.add_argument('--url', default='https://github.com/trending')
p.add_argument('--out-dir', default='.')
a = p.parse_args()

req = urllib.request.Request(a.url, headers={
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36',
    'Accept-Language': 'en-US,en;q=0.9'})
html = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'replace')
raw = os.path.join(a.out_dir, 'trending-raw.html')
io.open(raw, 'w', encoding='utf-8').write(html)

soup = BeautifulSoup(html, 'html.parser')
out = []
for i, r in enumerate(soup.select('article.Box-row'), 1):
    link = r.select_one('h2 a')
    full = re.sub(r'\s+', '', link.get_text()) if link else ''
    href = link.get('href').strip('/') if link else ''
    desc_el = r.select_one('p')
    desc = desc_el.get_text(' ', strip=True) if desc_el else ''
    lang_el = r.select_one('[itemprop="programmingLanguage"]')
    lang = lang_el.get_text(strip=True) if lang_el else ''
    total = forks = today = ''
    for a2 in r.select('a.Link--muted'):
        href2, txt = a2.get('href', ''), a2.get_text(' ', strip=True)
        if href2.endswith('/stargazers'):
            total = re.sub(r'[^0-9,]', '', txt)
        elif href2.endswith('/forks'):
            forks = re.sub(r'[^0-9,]', '', txt)
    t = r.select_one('span.d-inline-block.float-sm-right')
    if t:
        today = re.sub(r'[^0-9,]', '', t.get_text(strip=True))
    out.append(dict(rank=i, repo=href, url='https://github.com/' + href, desc=desc,
                    lang=lang, stars=total, forks=forks, today=today))

dst = os.path.join(a.out_dir, 'trending.json')
json.dump(out, io.open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for d in out:
    print(d['rank'], d['repo'], '|', d['lang'], '|', d['stars'], '|+', d['today'])
print('total rows', len(out), '->', dst)
