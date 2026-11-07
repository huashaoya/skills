# Minimax Claude Skills

[中文版](./docs/zh-cn/README.md) | [English](./docs/en/README.md)

Claude Code skills for Minimax AI - music generation, lyrics creation, text-to-speech, image generation, and a daily GitHub Trending Top 10 poster pipeline.

## Skills

| Skill | Description | Docs |
|-------|-------------|------|
| [minimax-music](./minimax-music/) | AI music & lyrics generation, artist style mimicry | [README](./minimax-music/README.md) |
| [minimax-tts](./minimax-tts/) | Text-to-speech with multiple voices | [README](./minimax-tts/README.md) |
| [image-generation](./image-generation/) | MiniMax & Doubao image generation | [README](./image-generation/README.md) |
| [trending-top10-poster](./trending-top10-poster/) | Daily GitHub Trending Top 10 Chinese poster with dynamically designed mascots | [README](./trending-top10-poster/README.md) |

## Installation

Copy `SKILL.md` to your Claude skills directory:

```bash
# Music skill
cp minimax-music/SKILL.md ~/.claude/skills/minimax-music/SKILL.md

# TTS skill
cp minimax-tts/SKILL.md ~/.claude/skills/minimax-tts/SKILL.md

# Image skill
cp image-generation/SKILL.md ~/.claude/skills/image-generation/SKILL.md

# Trending poster skill (multi-file: copy the whole folder)
cp -r trending-top10-poster ~/.claude/skills/
```

## Configuration

Required environment variables:

```bash
export MINIMAX_API_KEY=your_api_key_here  # Minimax Platform
export ARK_API_KEY=your_ark_api_key        # Doubao (optional)
```

Get API Key: [Minimax Platform](https://platform.minimaxi.com/)

## Quick Examples

### Generate Music
```
"Create a Zhao Lei style folk song"
"Write a Mao Buyi style song about late night solitude"
"Compose a Xue Zhiqian style love song"
```

### Text-to-Speech
```
"Convert this text to speech using minimax"
"Generate Jarvis-style voice"
```

### Generate Images
```
"Generate a cover image for the song"
"Create a 3K high-res image using Doubao"
```

### Generate a Trending poster
```
"Generate today's GitHub Trending Top 10 poster"
"Turn this GitHub Trending ranking into a poster"
```

## API Docs

- [Music Generation](https://platform.minimaxi.com/docs/api-reference/music-generation)
- [Lyrics Generation](https://platform.minimaxi.com/docs/api-reference/lyrics-generation)
- [Text-to-Speech](https://platform.minimaxi.com/docs/api-reference/tts)
- [Image Generation](https://platform.minimaxi.com/docs/api-reference/image-generation)

## License

MIT
