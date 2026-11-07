# Minimax Claude Skills

[English](../en/README.md) | **中文版**

Claude Code 的 Minimax AI 技能集，支持音乐生成、歌词创作、语音合成和图像生成，另含每日 GitHub 热榜 Top 10 海报流水线。

## 技能列表

| 技能 | 功能 | 文档 |
|------|------|------|
| [minimax-music](../minimax-music/) | AI 音乐生成、歌词创作、歌手风格模仿 | [README](../minimax-music/README.md) |
| [minimax-tts](../minimax-tts/) | 语音合成、多种音色选择 | [README](../minimax-tts/README.md) |
| [image-generation](../image-generation/) | MiniMax/豆包图像生成 | [README](../image-generation/README.md) |
| [trending-top10-poster](../trending-top10-poster/) | 每日 GitHub 热榜 Top 10 中文海报，吉祥物按项目内容动态设计 | [README](../trending-top10-poster/README_zh.md) |

## 安装

将 `SKILL.md` 复制到 Claude skills 目录：

```bash
# 音乐技能
cp minimax-music/SKILL.md ~/.claude/skills/minimax-music/SKILL.md

# 语音技能
cp minimax-tts/SKILL.md ~/.claude/skills/minimax-tts/SKILL.md

# 图像技能
cp image-generation/SKILL.md ~/.claude/skills/image-generation/SKILL.md

# 热榜海报技能（多文件，复制整个目录）
cp -r trending-top10-poster ~/.claude/skills/
```

## 配置

必需的环境变量：

```bash
export MINIMAX_API_KEY=your_api_key_here  # Minimax 平台
export ARK_API_KEY=your_ark_api_key        # 豆包图像(可选)
```

获取 API Key: [Minimax Platform](https://platform.minimaxi.com/)

## 使用示例

### 生成歌曲
```
"创作一首赵雷风格的民谣歌曲"
"生成一首毛不易风格的歌，关于深夜独处"
"写一首薛之谦风格的情歌，男声演唱"
```

### 语音合成
```
"用 minimax 把这段话转成语音"
"生成贾维斯风格的语音"
```

### 生成图像
```
"为歌曲生成一张封面图"
"用豆包生成3K高清图"
```

### 生成热榜海报
```
"生成今天的 GitHub 热榜 Top 10 海报"
"把这份 GitHub 热榜做成海报"
```

## API 文档

- [音乐生成](https://platform.minimaxi.com/docs/api-reference/music-generation)
- [歌词生成](https://platform.minimaxi.com/docs/api-reference/lyrics-generation)
- [语音合成](https://platform.minimaxi.com/docs/api-reference/tts)
- [图像生成](https://platform.minimaxi.com/docs/api-reference/image-generation)

## License

MIT
