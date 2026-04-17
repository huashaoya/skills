# minimax-music

[![English](./README.md) | [中文版](./README_zh.md)]

AI music generation skill with lyrics creation, artist style mimicry, and voice gender control.

## Features

- 🎵 **AI Lyrics Generation** - Creates original lyrics based on theme
- 🎸 **Music Generation** - Multiple styles and artist styles
- 🎤 **Voice Gender** - Male/female vocals (requires reference audio for male)
- 🎹 **Instrumental** - Generate music without vocals

## Supported Styles

- Folk (Zhao Lei, Mao Buyi style)
- Pop Love Songs (Xue Zhiqian style)
- Ambient/Background Music
- Custom styles

## Installation

```bash
cp SKILL.md ~/.claude/skills/minimax-music/SKILL.md
```

## Usage

```
"Create a Zhao Lei style folk song"
"Write a Mao Buyi style song about late night solitude"
"Compose a Xue Zhiqian style love song"
"Generate an instrumental guitar piece"
```

## Voice Gender

| Method | Description |
|--------|-------------|
| Default | Female vocals |
| Prompt | Add "male vocalist" to prompt (best effort) |
| Cover | Use music-cover model with male reference audio (guaranteed) |

## APIs

- [Music Generation](https://platform.minimaxi.com/docs/api-reference/music-generation)
- [Lyrics Generation](https://platform.minimaxi.com/docs/api-reference/lyrics-generation)

## Files

```
minimax-music/
├── README.md       # This file
├── README_zh.md    # 中文版
└── SKILL.md        # Claude Skill definition
```
