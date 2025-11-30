# 📚 API Documentation - Video Processing API

Dokumentasi lengkap untuk mengintegrasikan API dengan n8n atau aplikasi lain.

## 🔗 Base URL

```
https://[username]-[space-name].hf.space
```

---

## 📡 8 API Endpoints

### 1️⃣ Health Check

**GET** `/health`

Cek status API dan semua dependencies

**Response:**
```json
{
    "status": "healthy",
    "ffmpeg_available": true,
    "whisper_loaded": true,
    "spacy_loaded": true,
    "sentiment_analyzer_loaded": true,
    "opencv_available": true
}
```

---

### 2️⃣ Download YouTube Video

**POST** `/download-youtube?url=<URL>&resolution=<low|best>`

Download video dari YouTube URL

**Parameters:**
- `url` (string, required): YouTube URL
- `resolution` (string, optional): `low` (360p) atau `best` (1080p), default: `low`

**Example Request:**
```bash
curl -X POST "https://[space-url]/download-youtube?url=https://www.youtube.com/watch?v=dQw4w9WgXcQ&resolution=low"
```

**Response:**
```json
{
    "status": "success",
    "video_title": "Video Title",
    "filename": "video_1700000000.mp4",
    "download_url": "/download/video_1700000000.mp4",
    "duration": "10:25"
}
```

---

### 3️⃣ Transcribe Audio

**POST** `/transcribe`

Transcribe audio dari video menggunakan Whisper

**Parameters:**
- `file` (file, required): Video file (MP4, MOV, AVI)

**Example (cURL):**
```bash
curl -X POST "https://[space-url]/transcribe" \
  -F "file=@/path/to/video.mp4"
```

**Response:**
```json
{
    "status": "success",
    "filename": "video.mp4",
    "transcription": {
        "full_text": "Complete transcript...",
        "language": "en",
        "segments": [
            {
                "start": 0.0,
                "end": 2.5,
                "text": "Hello world",
                "confidence": 0.95
            }
        ]
    }
}
```

---

### 4️⃣ Detect Scenes

**POST** `/detect-scenes?threshold=27.0`

Deteksi scene boundaries dalam video

**Parameters:**
- `file` (file, required): Video file
- `threshold` (float, optional): Detection threshold, default: 27.0

**Example (cURL):**
```bash
curl -X POST "https://[space-url]/detect-scenes?threshold=27.0" \
  -F "file=@/path/to/video.mp4"
```

**Response:**
```json
{
    "status": "success",
    "filename": "video.mp4",
    "scenes_found": 15,
    "scenes": [
        {
            "start": 0.0,
            "start_formatted": "0:00",
            "end": 2.5,
            "end_formatted": "0:02"
        }
    ]
}
```

---

### 5️⃣ Sentiment Analysis

**POST** `/sentiment-analysis?text=<TEXT>`

Analisis sentiment dari text menggunakan VADER

**Parameters:**
- `text` (string, required): Text untuk dianalisis

**Example (cURL):**
```bash
curl -X POST "https://[space-url]/sentiment-analysis?text=This%20is%20amazing!"
```

**Response:**
```json
{
    "status": "success",
    "text": "This is amazing!",
    "sentiment": {
        "compound": 0.65,
        "positive": 0.65,
        "negative": 0.0,
        "neutral": 0.35
    },
    "label": "positive"
}
```

---

### 6️⃣ Cut Video

**POST** `/cut-video`

Potong video berdasarkan timestamp

**Parameters:**
- `file` (file, required): Video file
- `start_time` (string, optional): Start time (MM:SS), default: 0:00
- `end_time` (string, optional): End time (MM:SS), default: 0:30

**Example (cURL):**
```bash
curl -X POST "https://[space-url]/cut-video" \
  -F "file=@/path/to/video.mp4" \
  -F "start_time=0:15" \
  -F "end_time=0:45"
```

**Response:**
```json
{
    "status": "success",
    "output_file": "clip_1700000000.mp4",
    "message": "Video berhasil dipotong",
    "download_url": "/download/clip_1700000000.mp4"
}
```

---

### 7️⃣ Analyze File (Full Analysis)

**POST** `/analyze-file`

Analisis video lokal dengan transcription, scene detection, dan frame extraction

**Parameters:**
- `file` (file, required): Video file (MP4, MOV, AVI)

**Example (cURL):**
```bash
curl -X POST "https://[space-url]/analyze-file" \
  -F "file=@/path/to/video.mp4"
```

**Response:**
```json
{
    "status": "success",
    "filename": "video.mp4",
    "video_info": {
        "duration_seconds": 120.5,
        "duration_formatted": "2:00"
    },
    "scene_detection": {
        "scenes_found": 15,
        "scenes": [...]
    },
    "transcription": {
        "full_text": "...",
        "language": "en",
        "segments": [...]
    },
    "key_frames": [...]
}
```

---

### 8️⃣ Download File

**GET** `/download/{filename}`

Download processed video file

**Example:**
```
https://[space-url]/download/clip_1700000000.mp4
```

---

## 🔗 Integrasi n8n

### Setup n8n Workflow

1. **Create new workflow** di n8n
2. **Add HTTP Request node**
3. **Konfigurasi:**
   - **URL:** `https://[space-url]/download-youtube`
   - **Method:** POST
   - **Query Parameters:**
     ```
     url = [YouTube URL dari variable]
     resolution = low
     ```
4. **Send Request**
5. **Process response** dengan Extract Data node

### Example Flow:

```
[Input YouTube URL] 
    ↓
[HTTP Request POST /download-youtube]
    ↓
[Parse JSON Response]
    ↓
[HTTP Request POST /transcribe]
    ↓
[Process transcription]
```

---

## 💡 Tips & Tricks

### Optimization

- Gunakan `resolution=low` untuk YouTube download lebih cepat
- Video optimal duration: 3-10 menit untuk akurasi terbaik
- Processing time: 30 seconds - 3 minutes tergantung operasi

### Error Handling

```
- 400: URL/File kosong
- 404: File tidak ditemukan  
- 500: File processing error
```

### Streaming Large Files

- Recommended chunk size: 10-100MB
- Max file size: 500MB (Hugging Face limit)

---

## 🚀 Demo

Test API dengan curl:

```bash
# Health check
curl https://[space-url]/health

# Download YouTube video
curl -X POST "https://[space-url]/download-youtube?url=YOUR_YOUTUBE_URL&resolution=low"

# Transcribe
curl -X POST "https://[space-url]/transcribe" -F "file=@video.mp4"

# Detect scenes
curl -X POST "https://[space-url]/detect-scenes" -F "file=@video.mp4"
```

---

## 📝 Response Format

Semua response dalam format JSON dengan struktur:

```json
{
    "status": "success|error",
    "message": "...",
    "data": { ... }
}
```

---

## 🔗 Links

- Hugging Face Spaces: https://huggingface.co/spaces
- n8n Documentation: https://docs.n8n.io/
- FastAPI Docs: https://fastapi.tiangolo.com/
- Whisper: https://github.com/openai/whisper
- SceneDetect: https://www.scenedetect.com/

