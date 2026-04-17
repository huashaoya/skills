---
name: minimax-music
description: |
  Generate music using Minimax's music-2.6 model, with optional AI-generated lyrics and voice gender control. Use this skill whenever the user wants to create AI-generated music, compose songs, generate instrumental tracks, or create music from text descriptions. Supports voice gender selection (male/female). Trigger when user mentions "生成音乐", "创作音乐", "AI音乐", "写歌", "作曲", "music generation", "create music", or requests songs by specific artists (Zhao Lei, Mao Buyi, Xue Zhiqian style, etc.).
---

# Minimax Music Generation Skill

This skill generates music using Minimax's `music-2.6` model with AI-generated lyrics and voice gender control.

## Prerequisites

Set the `MINIMAX_API_KEY` environment variable:
```
export MINIMAX_API_KEY=your_api_key_here
```

## Features

- **AI Lyrics Generation** - Creates original lyrics based on theme
- **Voice Gender Control** - Supports male or female vocals
- **Instrumental Mode** - Generate music without vocals
- **Artist Styles** - Zhao Lei, Mao Buyi, Xue Zhiqian, etc.

## Input Handling

The skill parses:
- **Theme**: Musical style/genre description
- **Voice Gender**: `male` or `female` (default: female, specify "男声" or "女声")
- **Lyrics**: Custom lyrics if provided, otherwise AI-generated
- **Artist Style**: e.g., "赵雷风格", "毛不易风格"

## Voice Gender

By default, music-2.6 uses female vocals. To request **male vocals**:

1. **Prompt Method** (tries to influence gender):
   - Add "男声演唱" / "male vocalist" to prompt
   - Male pronouns in lyrics (他, his)

2. **Cover Method** (guaranteed male vocals):
   - Use `music-cover` model with male vocal reference audio
   - Requires `audio_url` or `audio_base64` parameter

## Process

### Step 1: Parse User Request

Extract from user prompt:
- **theme**: Song theme/description
- **voice_gender**: "male" or "female" (default)
- **artist_style**: e.g., "赵雷", "毛不易", "薛之谦"
- **lyrics**: Custom lyrics if provided
- **is_instrumental**: True if no vocals desired

### Step 2: Generate Lyrics (If Needed)

```python
import urllib.request, json, os

theme = "赵雷风格的民谣，关于城市角落、小酒馆"
style_tags = ""
song_title = ""
lyrics = ""

# If no custom lyrics provided
if not custom_lyrics:
    data = {
        "mode": "write_full_song",
        "prompt": theme
    }

    api_key = os.environ.get("MINIMAX_API_KEY", "")
    req = urllib.request.Request(
        "https://api.minimaxi.com/v1/lyrics_generation",
        data=json.dumps(data, ensure_ascii=False).encode("utf-8"),
        headers={
            "Authorization": "Bearer " + api_key,
            "Content-Type": "application/json; charset=utf-8"
        },
        method="POST"
    )

    with urllib.request.urlopen(req, timeout=120) as resp:
        result = json.loads(resp.read())

    if result["base_resp"]["status_code"] == 0:
        song_title = result["song_title"]
        style_tags = result["style_tags"]
        lyrics = result["lyrics"]
```

### Step 3: Build Music Prompt

Enhance prompt based on voice gender:

```python
# Default: female vocals
vocal_prompt = ""
voice_marker = ""

if voice_gender == "male":
    # Try to influence male vocals via prompt
    vocal_prompt = "，男声深情演唱"
    voice_marker = "[Male]"
elif voice_gender == "female":
    vocal_prompt = "，女声温柔演绎"
    voice_marker = "[Female]"

# Build full prompt
full_prompt = f"{style_tags}，{theme}{vocal_prompt}"
```

For **true male vocals** with cover model:

```python
# Requires reference audio URL with male vocals
cover_data = {
    "model": "music-cover",
    "prompt": full_prompt,
    "lyrics": lyrics,
    "audio_url": "https://example.com/male_vocal_reference.mp3",
    "is_instrumental": False,
    "stream": False,
    "audio_setting": {...}
}
```

### Step 4: Generate Music

```python
import urllib.request, json, binascii, os

is_instrumental = len(lyrics.strip()) == 0 if lyrics else False

data = {
    "model": "music-2.6",
    "prompt": full_prompt,
    "lyrics": lyrics if not is_instrumental else None,
    "is_instrumental": is_instrumental,
    "stream": False,
    "audio_setting": {
        "sample_rate": 44100,
        "bitrate": 256000,
        "format": "mp3"
    }
}

data = {k: v for k, v in data.items() if v is not None}

api_key = os.environ.get("MINIMAX_API_KEY", "")
req = urllib.request.Request(
    "https://api.minimaxi.com/v1/music_generation",
    data=json.dumps(data, ensure_ascii=False).encode("utf-8"),
    headers={
        "Authorization": "Bearer " + api_key,
        "Content-Type": "application/json; charset=utf-8"
    },
    method="POST"
)

with urllib.request.urlopen(req, timeout=180) as resp:
    result = json.loads(resp.read())

if result["base_resp"]["status_code"] == 0:
    audio_hex = result["data"]["audio"]
    audio_binary = binascii.unhexlify(audio_hex)

    output_file = f"{sanitized_title}.mp3"
    with open(output_file, "wb") as f:
        f.write(audio_binary)

    print(f"完成: {output_file}")
    print(f"歌词: {lyrics}")
```

### Step 5: Report Result

Return:
- Output file path
- Song title and lyrics
- Voice gender used
- File size

## API Summary

| API | Endpoint | Purpose |
|-----|----------|---------|
| Lyrics | `POST /v1/lyrics_generation` | Generate song lyrics |
| Music | `POST /v1/music_generation` | Generate audio |

## Example Prompts

**Female vocals (default):**
```
"创作一首关于夏天的民谣歌曲"
```

**Male vocals:**
```
"创作一首赵雷风格的民谣歌曲，男声演唱"
```

**True male vocals (cover method):**
```
"用男声参考音频生成这首歌的男声版本"
"audio_url: https://example.com/male_reference.mp3"
```

**Instrumental:**
```
"生成一首欢快的吉他曲，纯器乐"
```

**Specific artist styles:**
```
"毛不易风格的民谣，关于深夜独处"
"薛之谦风格的情歌，伤感抒情"
```

## Tips

1. **Male vocals**: Prompt method works ~50% of the time. For guaranteed male vocals, use cover model with reference audio.
2. **Artist styles**: Specify artist name in theme for AI to mimic style.
3. **Lyrics quality**: Be specific about emotions and scenes in theme.
4. **Console encoding**: Use `ensure_ascii=False` when printing Chinese.

## Error Handling

| Error Code | Meaning | Solution |
|------------|---------|----------|
| 2061 | Model not supported | Check model name |
| 1008 | Insufficient balance | Top up API key |
| 1026 | Sensitive content | Modify prompt |
