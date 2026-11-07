# trending-top10-poster

每日 **GitHub Trending Top 10 中文海报**：抓取榜单 → 写中文一句话简介 → **按前 3 名项目各自的内容现设计吉祥物**配图 → HTML 精排 → 截图成 2160×3200 PNG。

整张海报**只消耗 1 次生图**。

## 产出

- `github-trending-YYYY-MM-DD.html`：单文件 HTML，配图内联为 data URI
- `github-trending-YYYY-MM-DD.png`：2160×3200（1080×1600 @2x）

版式：深色网格画布 + 圆角卡片 + kicker 线，10 行名次（仓库、语言标签、中文简介、总 star、24h 新增、进度条），顶部横带配图，底部图脚标注数据来源与快照说明。

## 配图是怎么来的

配图**不是固定吉祥物**，每天现设计三只：

- 每只的外形、材质、道具都从它代表的项目「实际在做什么」里提炼
- 配色取自该项目官方 logo（官方 logo 只作配色/图形锚点，不画进画面）
- 每只用一个动作演绎项目功能，三只在同一场景里互动

唯一固定的是**机制**：「从项目信息设计吉祥物，让人看图就知道项目做什么」。模板为 `prompts/scene-daily-template.txt`，槽位由 `scripts/fill_prompt.py` 填充。

## 快速开始

```powershell
# 1) 抓取榜单 -> trending.json（github.com 不通时走镜像快照）
python scripts/fetch_trending.py --out-dir .

# 2) 填 4 个槽位（品牌 / 三只吉祥物）生成提示词
python scripts/fill_prompt.py --json slots.json --out scene-prompt.txt

# 3) 用任意支持 2-3 张参考图的生图工具完成唯一一次生成
#    -> 2048x1344 横图（生图工具不在本 skill 内）

# 4) 量内容带并裁出横带
python scripts/measure_band.py hero.png --box 960x400

# 5) 渲染 + 内联 + 截图 + 数字校验
python scripts/make_poster_html.py trending.json --date 2026-11-07 --scene hero-band.png `
    --descs descs.zh.json --out poster-src.html --hero-h 400 --row-pad 6 --row-gap 5 `
    --source "GitHub Trending 快照" --gen-note "AI 配图"
python scripts/build_poster.py poster-src.html github-trending-2026-11-07.html
pwsh scripts/screenshot.ps1 -Html <绝对路径>\github-trending-2026-11-07.html -Out <绝对路径>\github-trending-2026-11-07.png
python scripts/verify_poster.py trending.json poster-src.html
```

`verify_poster.py` 只有在 HTML 里每个数字都与 JSON 逐行对得上时才打印 `PASS`。

## 依赖

| 依赖 | 使用方 | 何时需要 |
|---|---|---|
| Python 3.9+ | 全部脚本 | 始终 |
| Pillow + numpy（`pip install pillow numpy`） | `measure_band.py` | 量/裁横带时 |
| beautifulsoup4（`pip install beautifulsoup4`） | `fetch_trending.py` | 只用脚本抓取时（镜像手填 JSON 不需要） |
| Microsoft Edge | `screenshot.ps1` | 出 PNG（自动探测常见安装位置，可用 `-EdgePath` 指定） |
| PowerShell | `screenshot.ps1` | 出 PNG |
| Windows | — | `screenshot.ps1` 基于 PowerShell + Edge |

## 安装

本 skill 是多文件结构（脚本、模板、提示词模板），需要复制**整个目录**：

```bash
cp -r trending-top10-poster ~/.claude/skills/
```

## 数据来源

`github.com/trending` 可达时直连；否则用带日期的镜像快照（固定 URL 模式写在 `REFERENCE.md`）。图脚始终标注来源，并说明 24h 增星是单一抓取时刻的快照值。

## 硬红线

- 每张海报**恰好 1 次**生图；官方 logo 只作配色/图形参考
- 画布 1080×1600、单文件 HTML、主信息 ≥26px、数字必须与 JSON 逐项核对
- 图脚必须写「增星为快照值」+ 抓取日期
- 既定视觉：深色网格 + 圆角卡片 + kicker

## License

MIT
