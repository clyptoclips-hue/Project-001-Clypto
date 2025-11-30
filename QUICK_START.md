# 🚀 Clyptoclips API - Quick Start Guide

## 1️⃣ Start Server (First Time - akan download models)

```bash
python app.py
```

**Wait for:** `[DEBUG] All models loaded successfully`
**Server ready at:** http://localhost:7860

⏱️ First run: ~60-90 seconds (downloading Whisper model ~139MB)
⏱️ Next runs: ~10-15 seconds (models cached)

---

## 2️⃣ Test API (Pilih salah satu)

### Option A: Browser (Recommended)
```
http://localhost:7860/docs
```
Interactive Swagger UI - test all endpoints with GUI

### Option B: Automated Test
```bash
python quick_test.py
```
Fast automated tests (~1 minute)

### Option C: curl Commands
```bash
# Health check
curl http://localhost:7860/health

# Sentiment analysis
curl -X POST "http://localhost:7860/sentiment-analysis?text=I%20love%20this"
```

---

## 3️⃣ Common Use Cases

### 🎬 Download YouTube Video
```python
import requests

response = requests.post(
    "http://localhost:7860/download-youtube",
    params={
        "url": "https://www.youtube.com/watch?v=VIDEO_ID",
        "resolution": "low"  # or "best"
    }
)

print(response.json())
# Returns: video_path, video_title
```

### 🎤 Transcribe Video
```python
with open("video.mp4", "rb") as f:
    files = {"file": f}
    response = requests.post(
        "http://localhost:7860/transcribe",
        files=files
    )

data = response.json()
print(data["transcription"]["full_text"])
print(data["transcription"]["segments"])
```

### 📊 Analyze Sentiment
```python
response = requests.post(
    "http://localhost:7860/sentiment-analysis",
    params={"text": "Your text here"}
)

data = response.json()
print(f"Sentiment: {data['label']}")  # positive, negative, neutral
print(f"Score: {data['sentiment']['compound']}")
```

### 🎬 Detect Scenes
```python
with open("video.mp4", "rb") as f:
    files = {"file": f}
    response = requests.post(
        "http://localhost:7860/detect-scenes",
        files=files,
        params={"threshold": 27.0}
    )

data = response.json()
for scene in data["scenes"]:
    print(f"{scene['start_formatted']} - {scene['end_formatted']}")
```

### ✂️ Cut Video
```python
with open("video.mp4", "rb") as f:
    files = {"file": f}
    response = requests.post(
        "http://localhost:7860/cut-video",
        files=files,
        params={
            "start_time": "0:10",
            "end_time": "0:30"
        }
    )

data = response.json()
download_url = data["download_url"]
print(f"Download at: http://localhost:7860{download_url}")
```

---

## 4️⃣ Full Analysis Workflow

```python
import requests

# Step 1: Download video
r1 = requests.post(
    "http://localhost:7860/download-youtube",
    params={"url": "YOUR_YOUTUBE_URL", "resolution": "low"}
)
video_path = r1.json()["video_path"]

# Step 2: Analyze with file upload
with open(video_path, "rb") as f:
    r2 = requests.post(
        "http://localhost:7860/analyze-file",
        files={"file": f},
        params={"analysis_type": "full"}
    )

analysis = r2.json()
print("Transcription:", analysis["transcription"]["full_text"])
print("Scenes found:", analysis["scene_detection"]["scenes_found"])
print("Key frames:", len(analysis["key_frames"]))
```

---

## 🛠️ Troubleshooting

### Server won't start?
```bash
# Check if port is in use
netstat -ano | findstr :7860

# Kill process if needed
taskkill /PID <PID> /F
```

### Missing dependencies?
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### Models not loading?
```bash
# Clear Whisper cache
# Delete: C:\Users\USER\.cache\whisper\
```

---

## 📚 API Endpoints Reference

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/` | API info |
| GET | `/health` | Health status |
| GET | `/docs` | Swagger UI |
| POST | `/download-youtube` | Download YouTube video |
| POST | `/transcribe` | Audio → text |
| POST | `/detect-scenes` | Find scene changes |
| POST | `/sentiment-analysis` | Text sentiment |
| POST | `/cut-video` | Cut video segment |
| POST | `/analyze-file` | Full analysis |
| GET | `/download/{filename}` | Download result |

---

## 🎯 Best Practices

1. **Use low resolution** for testing (faster downloads)
2. **Check /health** before processing (ensure models loaded)
3. **Use Swagger UI** for initial testing (http://localhost:7860/docs)
4. **Monitor temp/** folder (clean up old files periodically)
5. **Set timeouts** on requests (transcription can take time)

---

## 📊 Expected Response Times

| Operation | Time | Notes |
|-----------|------|-------|
| Health check | <200ms | Very fast |
| Sentiment | <100ms | Near instant |
| YouTube DL | 10-30s | Network dependent |
| Transcribe | 5-20s | Video length dependent |
| Scene detect | 5-15s | Video length dependent |
| Cut video | 2-10s | Segment length dependent |

---

## 🔗 Integration with n8n

```json
{
  "nodes": [
    {
      "parameters": {
        "url": "http://localhost:7860/sentiment-analysis",
        "queryParameters": {
          "parameters": [
            {
              "name": "text",
              "value": "={{ $json.text }}"
            }
          ]
        }
      },
      "name": "Clyptoclips Sentiment",
      "type": "n8n-nodes-base.httpRequest"
    }
  ]
}
```

---

## ✅ Quick Checklist

- [ ] Server running: `python app.py`
- [ ] Models loaded: Check for `[DEBUG] All models loaded successfully`
- [ ] Test health: Visit http://localhost:7860/health
- [ ] Open docs: Visit http://localhost:7860/docs
- [ ] Run test: `python quick_test.py`
- [ ] Ready to use! 🎉

---

**Need help?** Check:
- Full docs: `API_DOCS.md`
- Test results: `TEST_RESULTS.md`
- Testing guide: `RUN_TESTS.md`
