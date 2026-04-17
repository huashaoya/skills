# minimax-tts

[![English](./README.md) | **中文版**]

语音合成技能，将文字转换为自然语音。

## 功能

- 🔊 **语音生成** - 中文语音合成
- 🎭 **多种音色** - 男声、女声、年轻声音
- ⚙️ **参数调节** - 语速、音调、音量
- 😊 **情感表达** - happy, sad, calm, angry 等

## 音色选择

| Voice ID | 描述 |
|----------|------|
| `male-qn-qingse` | 男声（温暖） |
| `female-shaonv` | 女声（年轻） |
| `female-tianmei` | 女声（甜美） |

## 安装

```bash
cp SKILL.md ~/.claude/skills/minimax-tts/SKILL.md
```

## 使用

```
"用 minimax 把这段话转成语音"
"生成语音，使用女声，速度快点"
"生成贾维斯风格的语音"
```

## 参数说明

| 参数 | 范围 | 默认值 | 说明 |
|------|------|--------|------|
| speed | 0.5-2.0 | 1.0 | 语速 |
| pitch | -12~12 | 0 | 音调 |
| emotion | happy/sad/calm... | fluent | 情感 |
| vol | 0-10 | 1 | 音量 |

## 输出格式

- 格式: MP3, PCM, FLAC, WAV
- 采样率: 8000-44100 Hz
- 声道: 单声道/立体声

## API

- [语音合成](https://platform.minimaxi.com/docs/api-reference/tts)

## 文件

```
minimax-tts/
├── README.md       # 英文版
├── README_zh.md    # 本文件
└── SKILL.md        # Claude Skill 定义
```
