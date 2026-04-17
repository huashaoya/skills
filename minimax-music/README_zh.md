# minimax-music

[![English](./README.md) | **中文版**]

AI 音乐生成技能，支持歌词自动生成、歌曲创作、歌手风格模仿。

## 功能

- 🎵 **AI 歌词生成** - 根据主题自动创作歌词
- 🎸 **音乐生成** - 支持多种风格和歌手风格
- 🎤 **歌声选择** - 男声/女声（需参考音频实现男声）
- 🎹 **纯器乐** - 生成无人声背景音乐

## 支持风格

- 民谣（赵雷、毛不易风格）
- 流行情歌（薛之谦风格）
- 轻音乐、背景音乐
- 自定义风格

## 安装

```bash
cp SKILL.md ~/.claude/skills/minimax-music/SKILL.md
```

## 使用

```
"创作一首赵雷风格的民谣歌曲"
"生成一首毛不易风格的歌，关于深夜独处"
"写一首薛之谦风格的情歌"
"生成一首欢快的吉他曲，纯器乐"
```

## 歌声性别

| 方法 | 说明 |
|------|------|
| 默认 | 女声 |
| Prompt | 在 prompt 中加"男声演唱"（尝试影响） |
| Cover | 用 music-cover 模型 + 男声参考音频（保证男声） |

## API

- [音乐生成](https://platform.minimaxi.com/docs/api-reference/music-generation)
- [歌词生成](https://platform.minimaxi.com/docs/api-reference/lyrics-generation)

## 文件

```
minimax-music/
├── README.md       # 英文版
├── README_zh.md    # 本文件
└── SKILL.md        # Claude Skill 定义
```
