# -*- coding: utf-8 -*-
"""按当日 4 个槽位填充场景提示词模板，输出最终 prompt（避免手改长中文串出错）。

用法一（推荐，长中文走 JSON 免转义）:
    python fill_prompt.py --json slots.json --out prompt.txt
    # slots.json: {"brands": "ownerA/repoA, ownerB/repoB, ownerC/repoC",
    #              "m1": "...", "m2": "...", "m3": "..."}
用法二（命令行直填）:
    python fill_prompt.py --brands "..." --m1 "..." --m2 "..." --m3 "..." --out prompt.txt
"""
import argparse, io, json, os, re

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

p = argparse.ArgumentParser(description='填充 scene-daily-template 的 4 个槽位，产出最终生图提示词')
p.add_argument('--brands', help='前 3 名 owner/repo，逗号分隔')
p.add_argument('--m1', help='第 1 名吉祥物设定（物种/材质/道具/动作）')
p.add_argument('--m2', help='第 2 名吉祥物设定')
p.add_argument('--m3', help='第 3 名吉祥物设定')
p.add_argument('--json', help='含 brands/m1/m2/m3 的 JSON 文件（长中文推荐）')
p.add_argument('--out', default='scene-prompt.txt')
p.add_argument('--template', default=os.path.join(SKILL, 'prompts', 'scene-daily-template.txt'))
a = p.parse_args()

slots = {}
if a.json:
    slots.update(json.load(io.open(a.json, encoding='utf-8')))
for k in ('brands', 'm1', 'm2', 'm3'):
    v = getattr(a, k, None)
    if v:
        slots[k] = v

missing = [k for k in ('brands', 'm1', 'm2', 'm3') if not slots.get(k)]
assert not missing, 'missing slots: %s' % missing

tpl = io.open(a.template, encoding='utf-8').read()
out = (tpl.replace('%%BRANDS%%', slots['brands'])
          .replace('%%MASCOT1%%', slots['m1'])
          .replace('%%MASCOT2%%', slots['m2'])
          .replace('%%MASCOT3%%', slots['m3']))
leftover = re.findall(r'%%[A-Z0-9_]+%%', out)
assert not leftover, 'unfilled tokens: %s' % leftover
io.open(a.out, 'w', encoding='utf-8').write(out)
print('%s -> %s | chars=%d | m1/m2/m3=%d/%d/%d' % (
    a.template, a.out, len(out), len(slots['m1']), len(slots['m2']), len(slots['m3'])))
