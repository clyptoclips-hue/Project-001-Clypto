<img width="1423" height="832" alt="image" src="https://github.com/user-attachments/assets/b9c70f70-2b44-48ee-9b93-2a2985e3eba0" />
<img width="950" height="557" alt="image" src="https://github.com/user-attachments/assets/cbecc348-6758-4966-8fcc-42ad9f1761d6" />


https://drive.google.com/file/d/1Y6imd9bazN3UWxyk80JLFfNficWrsALB/view?usp=drive_link
---
title: AI Video Processing API
emoji: 🎬
colorFrom: blue
colorTo: cyan
sdk: docker
pinned: false
license: mit
short_description: Video processing API with Whisper, SceneDetect, Sentiment analysis - designed for n8n integration
---

# 🎬 AI Video Processing API

**Lightweight REST API** untuk video processing tanpa Gemini AI dependency.

Perfect untuk integrasi dengan n8n automation - transcription, scene detection, sentiment analysis, dan video cutting.

## ✨ Features

### 📥 Video Input
- **YouTube Download** - Direct YouTube to MP4
- **File Upload** - Local file processing (MP4, MOV, AVI)

### 🔍 Video Analysis
- **Whisper** - Audio transcription (all languages)
- **SceneDetect** - Automatic scene detection
- **Frame Extraction** - Key frames extraction

### 💬 Text Processing
- **Sentiment Analysis** - VADER sentiment scoring
- **Text Processing** - Full transcription + segments

### ✂️ Video Editing
- **Video Cutting** - FFmpeg-based precise trimming
- **Download** - Get processed video files

## 📡 Endpoints (7 total)

```
GET  /                          → API Info
GET  /health                    → Dependency Check
POST /download-youtube          → Download YouTube video
POST /transcribe                → Audio transcription
POST /detect-scenes             → Scene detection
POST /sentiment-analysis        → Text sentiment
POST /cut-video                 → Video trimming
POST /analyze-file              → Full analysis (transcribe + scenes)
GET  /download/{filename}       → Download file
```

## 🔐 Setup

### 1. Push ke Hugging Face

```bash
git clone https://huggingface.co/spaces/[USERNAME]/[SPACENAME]
cp -r /path/to/files/* .
git add . && git commit -m "Video processing API" && git push
```

### 2. Tunggu Build

Build selesai dalam 5-10 menit

### 3. Gunakan di n8n

```
URL: https://[space-url]/transcribe
Method: POST
Body: file=[video file]
```

## 📚 Dependencies

### Python (15 packages)
- ✅ fastapi, uvicorn - Web framework
- ✅ yt-dlp - YouTube download
- ✅ openai-whisper - Transcription
- ✅ scenedetect[opencv] - Scene detection
- ✅ spacy, vaderSentiment - Text processing
- ✅ moviepy, ffmpeg-python - Video editing
- ✅ opencv-python-headless - Image processing
- ✅ numpy, Pillow - Data processing
- ✅ requests, pydantic - Utilities

### System
- ✅ FFmpeg, ImageMagick - Video/image tools
- ✅ Python 3.10, OpenCV - Runtime

## 🔗 n8n Integration

### Quick Setup

1. Create HTTP Request node
2. Method: POST
3. URL: `https://[space-url]/transcribe`
4. Body (Form): `file` = [video file]
5. Execute!

### Example Responses

**Transcription:**
```json
{
  "full_text": "Hello everyone...",
  "language": "en",
  "segments": [
    {"start": 0.0, "end": 2.5, "text": "Hello", "confidence": 0.95}
  ]
}
```

**Scene Detection:**
```json
{
  "scenes_found": 15,
  "scenes": [
    {"start": 0.0, "end": 2.5, "start_formatted": "0:00", "end_formatted": "0:02"}
  ]
}
```

## 📋 Complete Documentation

- **API_DOCS_FULL.md** - All endpoints with examples
- **N8N_GUIDE.md** - n8n integration guide
- **START_HERE.md** - Quick start guide

## 🚀 Why This Design?

✅ **Kept Core Processing**
- Whisper transcription
- Scene detection
- Sentiment analysis
- Video cutting

## 📝 License

MIT License

