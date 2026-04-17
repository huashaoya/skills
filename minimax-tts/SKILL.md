---
name: minimax-tts
description: |
  Convert text to speech using Minimax's speech-2.8-hd model. Use whenever the user wants to generate realistic AI voice audio from text, including when they mention "text to speech", "TTS", "AI voice", "generate audio", "Minimax", "speech synthesis", or "convert text to voice". Supports both direct text input and reading from text files. Outputs MP3 audio files saved to disk.
---

# Minimax Text-to-Speech Skill

This skill converts text to speech using the Minimax API with the `speech-2.8-hd` model. It can read text from user input or from a file, and saves the generated audio as an MP3 file.

## Prerequisites

Set the `MINIMAX_API_KEY` environment variable with your Minimax API key:
```
export MINIMAX_API_KEY=your_api_key_here
```

## Input Handling

**If the user provides text directly**, use that text as the input.

**If the user provides a file path**, read the contents of that file first.

The text can include:
- Multiple paragraphs (separated by newlines)
- Pause markers: `<#x#>` where x is pause duration in seconds (0.01-99.99)
- Emotion tags (for supported voices): `(laughs)`, `(cries)`, etc.

## Voice Settings

Default voice: `male-qn-qingse` (warm male voice)

Adjustable parameters in `voice_setting`:
- `speed`: 0.5-2.0 (default 1.0)
- `pitch`: -12 to 12 (default 0)
- `emotion`: happy, sad, angry, fearful, disgusted, surprised, calm, fluent, whisper (default fluent)
- `vol`: 0-10 (default 1)

## Audio Settings

Default audio format: MP3, 32000 Hz sample rate, 128000 bitrate, mono channel

Adjustable parameters in `audio_setting`:
- `sample_rate`: 8000-44100 Hz
- `bitrate`: 32000-256000
- `format`: mp3, pcm, flac, wav
- `channel`: 1 (mono) or 2 (stereo)

## Output

The skill saves the generated audio to a file and returns the file path.

Default output filename: `tts_output.mp3` (in the current working directory)

## API Details

- **Endpoint**: `https://api.minimaxi.com/v1/t2a_v2`
- **Method**: POST
- **Authentication**: Bearer token in Authorization header

## Example Prompts

**Direct text input:**
"用 minimax 把这段话转成语音：今天天气真好啊"

**File input:**
"把这个 txt 文件转成语音：./script.txt"

**With custom voice:**
"生成语音，使用女声，速度快点：你好，欢迎使用"

## Process

**IMPORTANT**: Use Python to send API requests (not curl), because curl has encoding issues with Chinese characters on Windows.

1. **Parse input**: Extract text from user prompt or read from file path
2. **Prepare request**: Build JSON body with model `speech-2.8-hd`, text, voice_setting, audio_setting
3. **Call API**: Use Python `urllib.request` to POST to `https://api.minimaxi.com/v1/t2a_v2`:
   ```python
   import urllib.request, json, binascii, os

   data = {
       "model": "speech-2.8-hd",
       "text": user_text,
       "voice_setting": {"voice_id": "male-qn-qingse", "speed": 1, "pitch": 0, "emotion": "calm"},
       "audio_setting": {"sample_rate": 32000, "bitrate": 128000, "format": "mp3", "channel": 1}
   }

   api_key = os.environ.get("MINIMAX_API_KEY", "")
   req = urllib.request.Request(
       "https://api.minimaxi.com/v1/t2a_v2",
       data=json.dumps(data, ensure_ascii=False).encode("utf-8"),
       headers={
           "Authorization": "Bearer " + api_key,
           "Content-Type": "application/json; charset=utf-8"
       },
       method="POST"
   )
   with urllib.request.urlopen(req) as resp:
       result = json.loads(resp.read())
   ```
4. **Handle response**:
   - Check `result["base_resp"]["status_code"]` == 0
   - Extract hex-encoded audio from `result["data"]["audio"]`
   - Convert hex to binary: `binascii.unhexlify(hex_audio)`
   - Save as MP3 file
5. **Return**: Report the output file path to the user

## Recommended Voice IDs for Chinese

| Voice ID | Description |
|----------|-------------|
| `female-shaonv` | Young female voice |
| `female-tianmei` | Female voice |
| `male-qn-qingse` | Male voice (warm) |

## Error Handling

- If `MINIMAX_API_KEY` is not set, prompt user to configure it
- If API returns error status, report the error message
- If text exceeds 10,000 characters, warn user and truncate if needed
