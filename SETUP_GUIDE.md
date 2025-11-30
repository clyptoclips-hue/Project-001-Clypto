# 🚀 Setup Guide - Video Processing API

Panduan lengkap untuk setup dan deploy ke Hugging Face Spaces.

---

## 📋 Prerequisites

- Git installed
- Hugging Face account (free)
- Access to create Spaces

---

## 2 CARA DEPLOY

### CARA 1: LANGSUNG DI HUGGING FACE (Recommended - Tidak perlu local!)

#### Step 1: Buat Space di Hugging Face

1. Go to: https://huggingface.co/spaces
2. Click **"Create new Space"**
3. Isi:
   - **Space name:** [nama-space-anda]
   - **License:** OpenRAIL
   - **Space SDK:** Docker
   - **Space hardware:** CPU Basic (free)
4. Click **"Create Space"**

#### Step 2: Upload Files Langsung

1. Buka Space yang baru dibuat
2. Click **"Files"** tab di atas
3. Click **"Upload file"** atau drag-and-drop
4. Upload semua file yang relevan:
   - app.py
   - requirements.txt
   - Dockerfile
   - README.md, API_DOCS.md
   - N8N_GUIDE.md, SETUP_GUIDE.md, DEPLOYMENT_OPTIONS.md
   - QUICK_START.md
   - .gitignore, .gitattributes
   - n8n_workflow_example.json

#### Step 3: Tunggu Build

Space akan otomatis build setelah semua file terupload (5-10 menit)

✅ **DONE! Tidak perlu install local!**

---

### CARA 2: Clone Local (Jika mau development)

Hanya gunakan ini jika ingin develop/test di local dulu.

#### Step 1: Clone Repository to Local

```bash
git clone https://huggingface.co/spaces/[YOUR_USERNAME]/[YOUR_SPACE_NAME]
cd [YOUR_SPACE_NAME]
```

#### Step 2: Copy All Files

Copy semua file yang relevan ke folder yang sudah di-clone:

```
app.py
requirements.txt
Dockerfile
.gitignore
.gitattributes
README.md
API_DOCS.md
N8N_GUIDE.md
DEPLOYMENT_OPTIONS.md
QUICK_START.md
n8n_workflow_example.json
```

#### Step 3: Verify Local Setup (Optional)

### Check Dependencies

Pastikan semua file ada:

```bash
ls -la

# Harus ada:
# - app.py
# - requirements.txt
# - Dockerfile
# - README.md
```

### Check requirements.txt

Pastikan ada 15 packages:

```bash
cat requirements.txt

# Verifikasi: python should show "15 packages"
```

**DO NOT include:**
- google-generativeai (removed)

**MUST include:**
- fastapi, uvicorn
- yt-dlp, openai-whisper
- scenedetect, spacy, vaderSentiment
- moviepy, ffmpeg-python
- opencv-python-headless
- numpy, Pillow, requests, python-multipart, pydantic

---

## Step 4: Push to Hugging Face

```bash
# Stage all files
git add .

# Commit
git commit -m "Deploy video processing API"

# Push
git push
```

---

## Step 5: Wait for Build

1. Go to Hugging Face Space: `https://huggingface.co/spaces/[USERNAME]/[SPACENAME]`
2. Click **"Logs"** tab
3. Watch the build process (usually 5-10 minutes)
4. Wait for message: **"Build completed successfully"**

### Test Health Endpoint

```bash
# Replace [space-url] with actual URL
curl https://[space-url]/health

# Expected response:
{
    "status": "healthy",
    "ffmpeg_available": true,
    "whisper_loaded": true,
    "spacy_loaded": true,
    ...
}
```

### Test Download Endpoint

```bash
curl -X POST "https://[space-url]/download-youtube?url=https://youtu.be/VIDEO_ID&resolution=low"

# Should return video metadata
```

---

## Step 7: Get Your Space URL

Your API is now available at:

```
https://[USERNAME]-[SPACENAME].hf.space
```

Use this URL in n8n or external applications.

---

## ✅ Configuration Checklist

- ✅ All 15 Python packages specified
- ✅ All system dependencies in Dockerfile
- ✅ NO Google API Keys needed
- ✅ NO environment variables to set
- ✅ NO secrets configuration required
- ✅ CORS enabled for n8n
- ✅ 8 endpoints ready

---

## 🔧 Configuration Files Explained

### app.py
- Main FastAPI application
- 8 endpoints for video processing
- Automatic CORS configuration
- Error handling included

### requirements.txt
- Lists all 15 Python dependencies
- Pinned to compatible versions
- No external API dependencies

### Dockerfile
- Ubuntu 22.04 base image
- Python 3.10
- System libraries: FFmpeg, ImageMagick, OpenCV
- Auto-downloads spacy model
- Runs app on port 7860

### .gitignore
- Protects uploaded video files
- Hides processed files
- Protects cache directories

## 🆘 Troubleshooting

### Issue: Build fails

**Check:**
1. All files copied correctly
2. requirements.txt has 15 packages (not 16)
3. No google-generativeai in requirements
4. Dockerfile is not corrupted
5. Check Space Logs tab for error details

### Issue: /health endpoint returns error

**Solution:**
1. Wait a few more minutes (models downloading)
2. Check Space Logs
3. Look for spacy model download progress
4. Look for Whisper model loading

### Issue: 500 error on processing

**Common causes:**
1. File format not supported (use MP4, MOV, AVI)
2. File size too large (max 500MB)
3. Insufficient disk space (Hugging Face limit)
4. Video codec not compatible

### Issue: Timeout on processing

**Solutions:**
1. Use lower YouTube resolution (`resolution=low`)
2. Process shorter videos (< 5 minutes)
3. Try individual endpoints instead of `/analyze-file`
4. Increase n8n timeout settings

---

## 🔐 Security Notes

- ✅ NO API Keys stored
- ✅ NO secrets configuration needed
- ✅ Input validation enabled
- ✅ Temporary files auto-cleaned
- ✅ CORS properly configured
- ✅ Safe for public access

---

## 📊 Resource Requirements

- **Storage:** ~2GB for models + dependencies
- **RAM:** 2GB minimum (4GB recommended)
- **CPU:** Standard (Hugging Face default)
- **Network:** For YouTube download

## 🔐 Security Notes

- ✅ NO API Keys stored
- ✅ NO secrets configuration needed
- ✅ Input validation enabled
- ✅ Temporary files auto-cleaned
- ✅ CORS properly configured
- ✅ Safe for public access

---

## 📊 Resource Requirements

- **Storage:** ~2GB for models + dependencies
- **RAM:** 2GB minimum (4GB recommended)
- **CPU:** Standard (Hugging Face default)
- **Network:** For YouTube download

---

## ✨ Recommended Setup Path

### Option A: FASTEST (Recommended)
```
1. Create Space on Hugging Face
2. Upload 14 files via web interface  ← EASIEST!
3. Wait for build
4. Done!
```
**Time: ~15 minutes total**
**No local installation needed**

### Option B: DEVELOPER (If you want to test)
```
1. Clone to local
2. Copy files
3. Test locally (optional)
4. Push to Hugging Face
5. Wait for build
6. Done!
```
**Time: ~20-30 minutes**
**Requires local setup**

---

## 🚀 Next Steps

1. ✅ Deploy Space (Option A recommended)
2. ✅ Test `/health` endpoint
3. ✅ Read `N8N_GUIDE.md` for workflows
4. ✅ Read `API_DOCS.md` for endpoint details
5. ✅ Build first n8n automation

---

## 🔗 Documentation

- **Main Doc:** README.md
- **API Reference:** API_DOCS.md
- **n8n Integration:** N8N_GUIDE.md
- **Deployment:** DEPLOYMENT_OPTIONS.md
- **Quick Start:** QUICK_START.md

---

## 💡 Tips

1. **Direct upload method:** Faster, no git needed
2. **Local clone method:** Better if you want to develop
3. **First deployment:** ~15 minutes total
4. **Model downloads:** Happens automatically during build
5. **No restarts needed:** Models persist between requests
6. **Free tier:** Works on Hugging Face free tier
7. **Scalable:** Can upgrade to better hardware if needed

---

## ✨ Success!

Once `/health` returns a 200 response with dependencies loaded, your API is ready!

Start building automations with n8n! 🎉

