# trending-top10-poster

Generate a Chinese poster of the daily **GitHub Trending Top 10**: fetch the ranking, write one-line Chinese summaries, design **fresh mascots from each of the top-3 projects' own content**, render the layout in HTML, and screenshot it to a 2160×3200 PNG.

The whole pipeline uses **exactly one image-generation call** per poster.

## What you get

- `github-trending-YYYY-MM-DD.html` — single-file HTML, hero image inlined as a data URI
- `github-trending-YYYY-MM-DD.png` — 2160×3200 (1080×1600 at 2× device scale)

Layout: dark grid canvas, rounded cards, kicker line, 10 ranked rows (repo, language chip, Chinese one-liner, stars, 24h gain, progress bar), a hero illustration strip and a footer with the data source and snapshot note.

## How the hero image works

The hero is **not a fixed mascot canon**. Every day the three mascots are designed from scratch:

- each mascot's species, material and props come from what the project actually does
- colors follow that project's official logo palette (official logos are used only as color/shape anchors and are never drawn into the artwork)
- one action per mascot shows the project's function, and the three interact in one scene

Only the *mechanism* is fixed: "design a mascot from the project information so the picture tells you what the project does". Prompt template: `prompts/scene-daily-template.txt`, slots filled by `scripts/fill_prompt.py`.

## Quick start

```powershell
# 1) fetch ranking -> trending.json (falls back to mirror snapshots when github.com is unreachable)
python scripts/fetch_trending.py --out-dir .

# 2) fill the 4 prompt slots (brands / mascot 1-3) and generate the prompt
python scripts/fill_prompt.py --json slots.json --out scene-prompt.txt

# 3) ONE image generation with any image model that accepts 2-3 reference images
#    -> 2048x1344 horizontal image (not bundled with this skill)

# 4) measure the content band and crop the hero strip
python scripts/measure_band.py hero.png --box 960x400

# 5) render + inline + screenshot + verify
python scripts/make_poster_html.py trending.json --date 2026-11-07 --scene hero-band.png `
    --descs descs.zh.json --out poster-src.html --hero-h 400 --row-pad 6 --row-gap 5 `
    --source "GitHub Trending snapshot" --gen-note "AI artwork"
python scripts/build_poster.py poster-src.html github-trending-2026-11-07.html
pwsh scripts/screenshot.ps1 -Html <abs path>\github-trending-2026-11-07.html -Out <abs path>\github-trending-2026-11-07.png
python scripts/verify_poster.py trending.json poster-src.html
```

`verify_poster.py` prints `PASS` only when every number in the HTML matches the JSON row by row.

## Requirements

| Requirement | Used by | Needed for |
|---|---|---|
| Python 3.9+ | all scripts | always |
| Pillow + numpy (`pip install pillow numpy`) | `measure_band.py` | measuring/cropping the hero strip |
| beautifulsoup4 (`pip install beautifulsoup4`) | `fetch_trending.py` | only when fetching with the script (mirror data needs none) |
| Microsoft Edge | `screenshot.ps1` | rendering the PNG (auto-detects common install paths, override with `-EdgePath`) |
| PowerShell | `screenshot.ps1` | rendering the PNG |
| Windows | — | `screenshot.ps1` is PowerShell + Edge based |

## Installation

This skill is multi-file (scripts, template, prompt template), so copy the **whole folder**:

```bash
cp -r trending-top10-poster ~/.claude/skills/
```

## Where the data comes from

`github.com/trending` when reachable; otherwise dated mirror snapshots (the fixed URL patterns are documented in `REFERENCE.md`). The footer always states the source and that the 24h gain is a snapshot value taken at a single capture time.

## Red lines

- exactly **one** image generation per poster; official logos only as color/shape references
- canvas 1080×1600, single-file HTML, main text ≥26px, every number verified against the JSON
- the footer must say the 24h gain is a snapshot value, plus the capture date
- fixed visual world: dark grid + rounded cards + kicker line

## License

MIT
