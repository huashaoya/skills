# image-generation

[![English](./README.md) | [中文版](./README_zh.md)]

AI image generation skill supporting MiniMax and Doubao models.

## Supported Models

| Model | Provider | Resolution | Features |
|-------|----------|------------|----------|
| `image-01` | MiniMax | 1024x1024 | Fast, better Chinese support |
| `doubao-seedream-5-0-260128` | Doubao | 3K+ (4096x2304) | High-res, better English |

## Installation

```bash
cp SKILL.md ~/.claude/skills/image-generation/SKILL.md
```

## Environment Variables

```bash
export MINIMAX_API_KEY=your_key      # MiniMax
export ARK_API_KEY=your_ark_key      # Doubao (optional)
```

## Usage

```
"Generate an image: summer beach with golden sunlight"
"Create a 3K high-res image using Doubao"
"Generate image with 16:9 aspect ratio"
```

## Parameters

| Parameter | Description |
|-----------|-------------|
| prompt | Image description |
| model | "minimax" or "doubao" |
| aspect_ratio | "1:1", "16:9", "9:16", "4:3", "3:4" |
| size | "1K", "2K", "3K" (Doubao only) |
| num_images | 1-9 |

## Model Selection Guide

| Use Case | Recommended |
|----------|-------------|
| Fast generation | MiniMax |
| High-res print | Doubao 3K |
| Chinese prompts | MiniMax |
| English prompts | Either |
| Multiple references | Doubao (14 images) |

## APIs

- [MiniMax Image Generation](https://platform.minimaxi.com/docs/api-reference/image-generation)
- [Doubao Image Generation](https://www.volcengine.com/docs/82379/1099475)

## Files

```
image-generation/
├── README.md       # This file
├── README_zh.md    # 中文版
└── SKILL.md        # Claude Skill definition
```
