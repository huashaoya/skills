# minimax-tts

[![English](./README.md) | [中文版](./README_zh.md)]

Text-to-speech skill converting text into natural-sounding voice audio.

## Features

- 🔊 **Voice Generation** - Chinese text-to-speech
- 🎭 **Multiple Voices** - Male and female voices
- ⚙️ **Parameters** - Speed, pitch, volume control
- 😊 **Emotions** - happy, sad, calm, angry, etc.

## Voice Selection

| Voice ID | Description |
|----------|-------------|
| `male-qn-qingse` | Male (warm) |
| `female-shaonv` | Female (young) |
| `female-tianmei` | Female (sweet) |

## Installation

```bash
cp SKILL.md ~/.claude/skills/minimax-tts/SKILL.md
```

## Usage

```
"Convert this text to speech using minimax"
"Generate speech, use female voice, faster speed"
"Generate Jarvis-style voice"
```

## Parameters

| Parameter | Range | Default | Description |
|-----------|-------|---------|-------------|
| speed | 0.5-2.0 | 1.0 | Speech rate |
| pitch | -12~12 | 0 | Pitch adjustment |
| emotion | happy/sad/calm... | fluent | Emotional tone |
| vol | 0-10 | 1 | Volume |

## Output Formats

- Format: MP3, PCM, FLAC, WAV
- Sample Rate: 8000-44100 Hz
- Channel: Mono/Stereo

## API

- [Text-to-Speech](https://platform.minimaxi.com/docs/api-reference/tts)

## Files

```
minimax-tts/
├── README.md       # This file
├── README_zh.md    # 中文版
└── SKILL.md        # Claude Skill definition
```
