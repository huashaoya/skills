---
name: trending-top10-poster
description: 生成每日 GitHub Trending Top 10 中文海报（1080×1600 单文件 HTML + PNG），覆盖抓取解析、统计核对、单次生图配图、动态裁带、HTML 精排截图与数字校验全流程。Use when 用户要求生成或更新 GitHub 热榜 / GitHub Trending / 日榜海报，或要把当日 GitHub 热门项目做成图片、长图、日报配图。
---

# GitHub Trending Top 10 海报

## Quick start

```powershell
python scripts/fetch_trending.py --out-dir .            # 抓取并解析出 trending.json
python scripts/fill_prompt.py --json slots.json --out scene-prompt.txt   # 填当日 4 槽位，无残留 token
python scripts/measure_band.py hero.png --box 960x400   # 量内容带边界与裁切损失
python scripts/make_poster_html.py trending.json --date 2026-11-07 --scene hero.jpg --descs descs.zh.json --out poster-src.html --hero-h 400
python scripts/build_poster.py poster-src.html github-trending-2026-11-07.html
pwsh scripts/screenshot.ps1 -Html <abs>\github-trending-2026-11-07.html -Out <abs>\github-trending-2026-11-07.png
python scripts/verify_poster.py trending.json poster-src.html
```

Python 脚本相对本 skill 目录运行（也接受绝对路径）；`screenshot.ps1` **必须**传绝对路径。所有脚本支持 `-h` 查看参数。中间的生图一步由当前环境的文生图工具完成（本 skill 不绑定实现）。

## 工作流程（按序执行，全流水线只允许 1 次生图）

1. **抓取** `fetch_trending.py` → `trending.json`（含 rank/repo/desc/lang/stars/forks/today）。直连失败见 [REFERENCE.md](REFERENCE.md#抓取失败兜底)。
2. **数据核对** 三项指标（前 10 合计 / 今日新增 / 增星中位数）口径固定，`make_poster_html.py` 运行时会打印这三个值，后续文案只引用它的输出；最终以第 9 步 `verify_poster.py` PASS 为准确认。
3. **中文简介** 每个项目写一句话中文简介（≤24 字、单行不截断），存 `descs.zh.json`（repo→简介）。仓库名、语言标签、顶部 kicker 不翻译；无语言写「其他」。
4. **参考图（只准下载，不准生成）** 下载前 3 名仓库的官方 logo（favicon/social preview/README 资产），存 2–3 张 ≤800px 的参考图。**生成的角色设定图/合成图不得作参考图**。
5. **生图（全程唯一一次）** **按前 3 名内容动态生成吉祥物 IP 与场景提示词**：形象不固定，唯一固定的机制是「从项目信息设计能表现项目内容的吉祥物」——每只吉祥物的外形、道具、动作从所代表项目的用途场景提炼（模板 `prompts/scene-daily-template.txt`，用 `fill_prompt.py` 填槽）。经当前环境的文生图工具出 2048×1344 横向配图（规则见 [REFERENCE.md](REFERENCE.md#生图配方))，成败以产出文件为准。若唯一一次生成失败且重试用尽：**不要二次生成**，改用 `--scene none --hero-h 0` 出无配图降级版（见 [REFERENCE.md](REFERENCE.md#生图彻底失败时的降级路径)）。
6. **动态裁带** `measure_band.py` 量内容边界 → 裁横幅。**背景很亮时不要用它的全高判定**（会把背景当内容、要求 630px 画框），改用饱和度/暗部扫描出主体包围盒、按主体中心对位裁带。画框高度用 `make_poster_html.py --hero-h` 按 `960×裁带高/裁带宽` 换算；加高画框后用 `--row-pad`/`--row-gap` 回收竖向预算，并实测「行区底 → 页脚顶」≥30px。宁可画框改比例也不硬切角色部件。
7. **排版** `make_poster_html.py` 渲染模板 → `poster-src.html`。布局预算与字号红线见 [REFERENCE.md](REFERENCE.md#版式预算)。
8. **出图** `build_poster.py` 内联图片 → `screenshot.ps1` 截 2160×3200 PNG。Edge 路径可用 `-EdgePath` 指定（默认自动探测常见位置）；脚本内部轮询等图落盘，别手动加 `Start-Sleep` 删 profile。HTML 建议传绝对路径（`-Out` 相对路径会被自动转绝对）。
9. **验收** `verify_poster.py` 数字全对 + `read_image` 目检：配图主体部件完整、与前 3 名内容相关、文字无重叠裁切、页脚与行区有间距、榜单数字与 JSON 一致。

## 硬红线

- 预算：GitHub 数据 → 成品海报 = **恰好 1 次生图**；参考图只能是仓库下载的官方素材。
- 画布 1080×1600、单文件 HTML、主信息 ≥26px、数字必须与 `trending.json` 逐项核对。
- 增星是快照值，图脚必须写「增星为快照值」+ 抓取日期。
- 视觉既定世界：深色网格 + 圆角卡片 + kicker，不要改成表格/浅色/其他风格。
