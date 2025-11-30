# 🔗 n8n Quick Start Guide

Panduan cepat mengintegrasikan API ini dengan n8n automation.

---

## 🚀 5-Minute Setup

### Step 1: Get Your Space URL

```
https://[USERNAME]-[SPACENAME].hf.space
```

Replace `[USERNAME]` dan `[SPACENAME]` dengan milik Anda.

### Step 2: Create HTTP Request Node in n8n

1. **Add new node** → Search "HTTP Request"
2. **Configure:**
   - **Method:** POST
   - **URL:** `https://[YOUR_SPACE_URL]/download-youtube`
   - **Query Parameters:**
     ```
     url = {{ $json.youtube_url }}
     resolution = low
     ```
3. **Execute** and test!

---

## 📡 5 Common Use Cases

### Use Case 1: Download & Transcribe YouTube Video

**Workflow:**
```
[Manual Trigger] 
  ↓ (input: youtube_url)
[HTTP POST /download-youtube]
  ↓
[Get Download URL]
  ↓
[HTTP POST /transcribe]
  ↓
[Extract Transcription]
  ↓
[Save to Database]
```

**HTTP Request Setup (Download):**
```
Method: POST
URL: {{ $json.space_url }}/download-youtube
Query Params:
  - url: {{ $json.youtube_url }}
  - resolution: low
```

**Response Example:**
```json
{
  "status": "success",
  "video_title": "My Video",
  "filename": "video_1700000000.mp4",
  "download_url": "/download/video_1700000000.mp4",
  "duration": "10:25"
}
```

**HTTP Request Setup (Transcribe):**
```
Method: POST
URL: {{ $json.space_url }}/transcribe
Body (Form):
  - file: [downloaded video file]
```

---

### Use Case 2: Batch Scene Detection

**Workflow:**
```
[Get Videos List from Database]
  ↓
[For Each Video]
  ├→ [HTTP POST /detect-scenes]
  ├→ [Extract Scene Boundaries]
  └→ [Save Results]
  ↓
[Complete]
```

**Setup:**
```
For Each Node:
  - Input: {{ $json.videos }}
  
HTTP Request:
  Method: POST
  URL: /detect-scenes
  Body (Form Data):
    - file: {{ $json.video_file }}
    - threshold: 27.0
```

**Response Example:**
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

### Use Case 3: Sentiment Analysis Pipeline

**Workflow:**
```
[Get Video File]
  ↓
[HTTP POST /transcribe]
  ├→ Extract segments
  ↓
[For Each Segment]
  ├→ [HTTP POST /sentiment-analysis]
  ├→ [Store Score]
  ↓
[Calculate Average Sentiment]
  ↓
[Save Summary]
```

**Transcribe Setup:**
```
Method: POST
URL: /transcribe
Body (Form):
  - file: {{ $binary.data }}
```

**Sentiment Setup:**
```
Method: POST
URL: /sentiment-analysis?text={{ encodeURIComponent($json.segment.text) }}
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

### Use Case 4: Auto-Cut Video Clips

**Workflow:**
```
[YouTube URL Input]
  ↓
[HTTP POST /download-youtube]
  ↓
[HTTP POST /detect-scenes]
  ↓
[For Each Scene]
  ├→ [HTTP POST /cut-video]
  ├→ start_time: {{ $json.scene.start_formatted }}
  ├→ end_time: {{ $json.scene.end_formatted }}
  ↓
[Download All Clips]
```

**Scene Detection Setup:**
```
Method: POST
URL: /detect-scenes
Body (Form):
  - file: {{ $binary.data }}
  - threshold: 27.0
```

**Cut Video Setup:**
```
Method: POST
URL: /cut-video
Body (Form):
  - file: {{ $binary.data }}
  - start_time: {{ $json.scene.start_formatted }}
  - end_time: {{ $json.scene.end_formatted }}
```

---

### Use Case 5: Complete Video Analysis

**Workflow:**
```
[Upload Video File]
  ↓
[HTTP POST /analyze-file]
  ↓
[Extract Data]
  ├─ Transcription
  ├─ Scene Detection
  └─ Key Frames
  ↓
[Process Results]
  ├─ For each segment: Sentiment Analysis
  ├─ For each scene: Create clips
  └─ Generate report
  ↓
[Save All Results]
```

**Full Analysis Setup:**
```
Method: POST
URL: /analyze-file
Body (Form):
  - file: {{ $binary.data }}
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

## 🔧 HTTP Request Templates

### Template 1: Download YouTube

```json
{
  "url": "https://[space-url]/download-youtube",
  "method": "POST",
  "qs": {
    "url": "{{ $json.youtube_url }}",
    "resolution": "low"
  }
}
```

### Template 2: Transcribe

```json
{
  "url": "https://[space-url]/transcribe",
  "method": "POST",
  "form": {
    "file": "{{ $binary.data }}"
  }
}
```

### Template 3: Detect Scenes

```json
{
  "url": "https://[space-url]/detect-scenes",
  "method": "POST",
  "form": {
    "file": "{{ $binary.data }}",
    "threshold": "27.0"
  }
}
```

### Template 4: Sentiment Analysis

```json
{
  "url": "https://[space-url]/sentiment-analysis",
  "method": "POST",
  "qs": {
    "text": "{{ encodeURIComponent($json.text) }}"
  }
}
```

### Template 5: Cut Video

```json
{
  "url": "https://[space-url]/cut-video",
  "method": "POST",
  "form": {
    "file": "{{ $binary.data }}",
    "start_time": "{{ $json.start_time }}",
    "end_time": "{{ $json.end_time }}"
  }
}
```

### Template 6: Full Analysis

```json
{
  "url": "https://[space-url]/analyze-file",
  "method": "POST",
  "form": {
    "file": "{{ $binary.data }}"
  }
}
```

---

## 🐛 Troubleshooting

### Issue: 400 Bad Request

**Cause:** Missing required parameters

**Solution:**
- Check that `url` parameter is valid for YouTube operations
- Ensure `file` is uploaded for file operations
- Verify query parameters are properly URL-encoded

### Issue: 404 Not Found

**Cause:** Endpoint doesn't exist

**Solution:**
- Check endpoint spelling: `/download-youtube`, `/transcribe`, `/detect-scenes`, `/sentiment-analysis`, `/cut-video`, `/analyze-file`
- Verify Space URL is correct
- Check that Space is running

### Issue: 500 Internal Server Error

**Cause:** File processing error

**Solution:**
- Check file format (MP4, MOV, AVI supported)
- Check file size (max 500MB)
- Check Space logs for details
- Ensure sufficient disk space

### Issue: Timeout

**Cause:** Processing took too long

**Solution:**
- Use lower resolution for YouTube download
- Try shorter video
- Use `/transcribe` separately instead of `/analyze-file`
- Increase n8n timeout settings

---

## 💡 Best Practices

### Performance

1. **Chain operations efficiently:**
   - Use `/download-youtube` then `/transcribe` (instead of analyzing)
   - Use `/detect-scenes` then `/cut-video` for clips

2. **Batch processing:**
   - Use "For Each" loop for multiple files
   - Limit to 5-10 concurrent requests

3. **Optimize file sizes:**
   - Download at `resolution=low` for speed
   - Process shorter videos (3-10 min ideal)

### Error Handling

1. **Add error branches** to HTTP nodes
2. **Capture error messages** for debugging
3. **Implement retry logic** for flaky operations
4. **Set proper timeouts** (5 min for processing, 2 min for API calls)

### Data Processing

1. **Parse JSON responses** with "Parse JSON" node
2. **Extract specific fields** with "Extract Data" node
3. **Transform data** with "Transform" node
4. **Validate data** before saving

---

## 🔗 Integration Examples

### Example 1: Save Transcription to Database

```
1. Download YouTube video
2. Transcribe audio
3. Extract text from response
4. Save to PostgreSQL/MongoDB
5. Send notification
```

### Example 2: Auto-Generate Clips

```
1. Download video
2. Detect scenes
3. For each scene:
   - Cut video segment
   - Download clip
   - Save metadata
4. Create playlist
```

### Example 3: Sentiment Dashboard

```
1. Upload video
2. Transcribe
3. For each segment:
   - Analyze sentiment
   - Store result
4. Create sentiment chart
5. Display in database
```

### Example 4: Multi-Language Processing

```
1. Download YouTube video
2. Transcribe (auto-detects language)
3. Extract language
4. Process by language
5. Store language metadata
```

---

## 📚 External AI Integration

### Calling Gemini from n8n

If you want to analyze video content with Google Gemini AI, do it in n8n:

1. **Get transcription** from this API
2. **Call Google Gemini** API from n8n
3. **Process results** in n8n
4. **Save analysis** to your database

**Example:**
```
[HTTP POST /transcribe]
  ↓
[HTTP POST to Google Gemini API]
  (send transcription text)
  ↓
[Parse AI Analysis]
  ↓
[Save Combined Results]
```

This way you keep this API lightweight and handle AI analysis in n8n!

---

## 🚀 Next Steps

1. ✅ Test `/health` endpoint
2. ✅ Create HTTP Request node
3. ✅ Test `/download-youtube` endpoint
4. ✅ Build your first workflow
5. ✅ Add error handling
6. ✅ Deploy workflow

---

## 📖 Additional Resources

- **n8n Docs:** https://docs.n8n.io/
- **HTTP Request Node:** https://docs.n8n.io/nodes/n8n-nodes-base.httpRequest/
- **JavaScript Examples:** https://docs.n8n.io/code-examples/
- **API Documentation:** See `API_DOCS.md` and `API_DOCS_FULL.md`

