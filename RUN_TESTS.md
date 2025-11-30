# 🧪 Testing Guide - Clyptoclips API

## Cara 1: Automated Testing (Recommended)

### Windows PowerShell
```powershell
.\start_and_test.ps1
```

Script ini akan:
1. Start server di background
2. Tunggu server ready (loading models)
3. Run automated tests
4. Stop server setelah selesai

---

## Cara 2: Manual Testing

### Step 1: Start Server
```bash
python app.py
```

Tunggu hingga muncul:
```
[DEBUG] All models loaded successfully
INFO:     Uvicorn running on http://0.0.0.0:7860
```

### Step 2: Run Tests (di terminal baru)
```bash
python test_api.py
```

---

## Cara 3: Test Manual dengan curl

### 1. Test Root Endpoint
```bash
curl http://localhost:7860/
```

### 2. Test Health Check
```bash
curl http://localhost:7860/health
```

### 3. Test Sentiment Analysis
```bash
curl -X POST "http://localhost:7860/sentiment-analysis?text=I%20love%20this%20product"
```

### 4. Test YouTube Download
```bash
curl -X POST "http://localhost:7860/download-youtube?url=https://www.youtube.com/watch?v=jNQXAC9IVRw&resolution=low"
```

---

## Cara 4: Test dengan Browser

1. Start server: `python app.py`
2. Buka browser: http://localhost:7860/docs
3. Ini akan membuka Swagger UI (interactive API documentation)
4. Klik endpoint yang ingin di-test
5. Klik "Try it out"
6. Masukkan parameters
7. Klik "Execute"

---

## 📋 Test Checklist

- [ ] ✅ Root endpoint (`/`) - Info API
- [ ] ✅ Health check (`/health`) - Status dependencies
- [ ] ✅ Sentiment analysis (`/sentiment-analysis`) - Analyze text sentiment
- [ ] ⏳ YouTube download (`/download-youtube`) - Download video (slow)
- [ ] ⏳ Transcription (`/transcribe`) - Speech to text (needs video file)
- [ ] ⏳ Scene detection (`/detect-scenes`) - Detect scene changes (needs video file)
- [ ] ⏳ Video cutting (`/cut-video`) - Cut video segments (needs video file)
- [ ] ⏳ Full analysis (`/analyze-file`) - Complete video analysis (needs video file)

---

## 🎯 Quick Test Commands

### Test Sentiment (Positive)
```bash
curl -X POST "http://localhost:7860/sentiment-analysis?text=Amazing%20and%20wonderful"
```

### Test Sentiment (Negative)
```bash
curl -X POST "http://localhost:7860/sentiment-analysis?text=Terrible%20and%20horrible"
```

### Test Sentiment (Neutral)
```bash
curl -X POST "http://localhost:7860/sentiment-analysis?text=The%20sky%20is%20blue"
```

---

## ⚠️ Notes

- **First run**: Server akan download Whisper model (~139MB) - tunggu sampai selesai
- **YouTube download**: Membutuhkan waktu tergantung ukuran video
- **File upload tests**: Membutuhkan video file - bisa upload via Swagger UI
- **Port**: Default 7860, bisa diubah di `.env` atau `app.py`

---

## 🐛 Troubleshooting

### Server tidak start?
```bash
# Check port
netstat -ano | findstr :7860

# Kill process if needed
taskkill /PID <PID> /F
```

### Model tidak load?
```bash
# Re-download spacy model
python -m spacy download en_core_web_sm

# Clear Whisper cache
# Delete folder: C:\Users\USER\.cache\whisper
```

### Import errors?
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```
