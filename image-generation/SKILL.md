---
name: image-generation
description: Generate images using AI models (MiniMax or Doubao/Seedream). Use this skill whenever the user wants to create AI-generated images, including text-to-image generation, image-to-image transformation, style transfers, or any request that involves generating new images from text prompts or reference images. Trigger when user says "generate an image", "create an image", "make an image", "draw", "text to image", "AI image", or any variation requesting image generation. **Default model is MiniMax**. Use Doubao/Seedream when user explicitly asks for "doubao", "seedream", or "字节" model, or when high resolution (3K+) is needed.
---

# Unified Image Generation Skill

This skill generates images using either MiniMax or Doubao/Seedream models.

## API Options

### MiniMax (Default)
- **Endpoint:** `POST https://api.minimaxi.com/v1/image_generation`
- **Authentication:** Bearer token in `Authorization` header
- **Model:** `image-01`
- **Max Resolution:** 1024x1024
- **Language Support:** English preferred, Chinese acceptable

### Doubao/Seedream (Use when specified)
- **Endpoint:** `POST https://ark.cn-beijing.volces.com/api/v3/images/generations`
- **Authentication:** Bearer token in `Authorization` header
- **Model:** `doubao-seedream-5-0-260128`
- **Max Resolution:** 3K+ (3072x3072 or 4096x2304)
- **Language Support:** **English strongly recommended** - Chinese prompts may produce irrelevant results

## Prerequisites

Set API keys as environment variables:
- `MINIMAX_API_KEY` - MiniMax API key (https://platform.minimaxi.com/)
- `ARK_API_KEY` - Volcengine ARK API key (https://console.volcengine.com/ark)

## Usage

### Default (MiniMax)
```
Generate an image of [your prompt]
```

### Specify Model
```
Generate an image using [MiniMax/Doubao]: [prompt]
```

### With Options
```
Generate an image of [prompt], aspect ratio [16:9], model [MiniMax], generate [4] images
```

### Image-to-Image (MiniMax only)
```
Transform this image: [URL], style: [description]
```

## Parameters

| Parameter | Type | Description | Default |
|-----------|------|-------------|---------|
| prompt | string | Text description of the image | **required** |
| model | string | "minimax" or "doubao" | "minimax" |
| aspect_ratio | string | Image aspect ratio: "1:1", "16:9", "9:16", "4:3", "3:4" | "1:1" |
| num_images | integer | Number of images to generate (1-9) | 1 |
| size | string | For Doubao only: "1K", "2K", "3K" | "3K" |
| watermark | boolean | For Doubao: add watermark (true/false) | false |
| seed | integer | Random seed for reproducible results | random |
| image_url | string | Reference image URL for image-to-image (MiniMax only) | none |

## Output

The skill will:
1. Call the selected API
2. Extract the image URL from response
3. Download and save the image(s) to the current working directory
4. Display the image path(s) to the user

**Note for Doubao:** Due to signed URL format, use PowerShell for downloading on Windows:
```bash
powershell -Command "Invoke-WebRequest -Uri 'URL' -OutFile './output.jpg'"
```

## Model Selection Guide

| Use Case | Recommended Model |
|----------|------------------|
| Fast generation | MiniMax |
| High resolution (3K+) | Doubao |
| English prompts | Either |
| Chinese prompts | MiniMax (better) |
| Multiple reference images (up to 14) | Doubao |

## Error Handling

- If no API key is found, prompt the user to provide one
- Handle API rate limits gracefully
- Report any API errors clearly to the user
- **Doubao URL download error:** If you get `AuthorizationQueryParametersError`, use PowerShell to download

## Example Prompts

- "Generate an image of a futuristic city at sunset with flying cars"
- "Create a product photo of a sneaker on white background"
- "Generate an image of Guilin landscape using Doubao for higher resolution"
- "Transform this photo to have a cyberpunk style: [image URL]"

## Notes

- **MiniMax:** Best for general use, faster, better Chinese support
- **Doubao/Seedream:** Best for high resolution (3K+), English prompts strongly recommended
- Longer, more detailed prompts generally produce better results
- For image-to-image with multiple references, use Doubao
