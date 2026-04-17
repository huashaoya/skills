# image-generation

[![English](./README.md) | **中文版**]

AI 图像生成技能，支持 MiniMax 和豆包/Doubao 模型。

## 支持模型

| 模型 | 提供商 | 分辨率 | 特点 |
|------|--------|--------|------|
| `image-01` | MiniMax | 1024x1024 | 快速、中文支持好 |
| `doubao-seedream-5-0-260128` | 豆包 | 3K+ (4096x2304) | 高清、英语好 |

## 安装

```bash
cp SKILL.md ~/.claude/skills/image-generation/SKILL.md
```

## 环境变量

```bash
export MINIMAX_API_KEY=your_key      # MiniMax
export ARK_API_KEY=your_ark_key      # 豆包(可选)
```

## 使用

```
"生成一张图片：夏日阳光海滩"
"用豆包生成3K高清图"
"生成图像，16:9比例"
```

## 参数说明

| 参数 | 说明 |
|------|------|
| prompt | 图像描述 |
| model | "minimax" 或 "doubao" |
| aspect_ratio | "1:1", "16:9", "9:16", "4:3", "3:4" |
| size | "1K", "2K", "3K" (豆包专用) |
| num_images | 1-9 |

## 模型选择

| 场景 | 推荐 |
|------|------|
| 快速生成 | MiniMax |
| 高清打印 | 豆包 3K |
| 中文描述 | MiniMax |
| 英文描述 | 两者皆可 |
| 多图参考 | 豆包 (14张) |

## API

- [MiniMax 图像生成](https://platform.minimaxi.com/docs/api-reference/image-generation)
- [豆包图像生成](https://www.volcengine.com/docs/82379/1099475)

## 文件

```
image-generation/
├── README.md       # 英文版
├── README_zh.md    # 本文件
└── SKILL.md        # Claude Skill 定义
```
