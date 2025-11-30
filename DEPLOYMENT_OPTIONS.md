# 🚀 Clyptoclips.ai - Opsi Deployment

## 📋 Overview

Project ini **FLEXIBLE** dan bisa digunakan dalam 3 cara:

1. **🏠 Local Development** - Testing & development di komputer Anda
2. **🌐 Production (Self-Hosted)** - Deploy ke server/VPS sendiri
3. **☁️ Cloud Platform** - Deploy ke Hugging Face Spaces, Railway, dll

---

## 🏠 OPTION 1: Local Development (Komputer Anda)

### ✅ Kapan Menggunakan:
- Testing dan development
- Belajar cara kerja API
- Integrasi dengan n8n lokal
- Tidak perlu akses 24/7

### 📦 Requirements:
```
- Python 3.10 - 3.12
- 4GB RAM minimum
- 5GB storage (untuk models)
- Windows/Mac/Linux
```

### 🚀 Cara Install Local:

#### Step 1: Clone/Download Project
```bash
# Sudah ada di:
C:\Users\USER\Desktop\Clyptoclips.ai\
```

#### Step 2: Install Dependencies
```bash
cd C:\Users\USER\Desktop\Clyptoclips.ai
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

#### Step 3: (Optional) Setup Environment
```bash
# Copy .env.example ke .env jika perlu custom config
copy .env.example .env
# Edit .env sesuai kebutuhan
```

#### Step 4: Run Server
```bash
python app.py
```

#### Step 5: Test
```bash
# Di terminal lain
python quick_test.py
```

**Server akan jalan di:** `http://localhost:7860`

### ⚠️ Limitations Local:
- ❌ Tidak bisa diakses dari internet
- ❌ Server mati saat komputer mati
- ❌ Hanya bisa diakses dari komputer yang sama
- ✅ Gratis, tidak perlu hosting

---

## 🌐 OPTION 2: Production Self-Hosted (Server/VPS Anda)

### ✅ Kapan Menggunakan:
- Butuh akses 24/7
- Butuh kontrol penuh
- Integrasi dengan sistem internal
- Custom infrastructure

### 📦 Requirements:
```
- VPS/Server (DigitalOcean, AWS, Azure, dll)
- 4GB RAM minimum
- 20GB storage
- Ubuntu 20.04+ / Linux
- Docker (recommended)
```

### 🚀 Cara Deploy ke Server:

#### Option A: Docker (Recommended)
```bash
# 1. Upload project ke server
scp -r Clyptoclips.ai/ user@your-server:/home/user/

# 2. SSH ke server
ssh user@your-server

# 3. Navigate & build
cd /home/user/Clyptoclips.ai
docker-compose up -d

# Server jalan di: http://your-server-ip:7860
```

#### Option B: Direct Install
```bash
# 1. Upload project
# 2. SSH ke server
# 3. Install dependencies
sudo apt update
sudo apt install python3.10 python3-pip ffmpeg -y
pip3 install -r requirements.txt
python3 -m spacy download en_core_web_sm

# 4. Run with systemd/supervisor
python3 app.py
```

### 🔒 Production Setup:
```bash
# Setup Nginx reverse proxy
# Setup SSL certificate (Let's Encrypt)
# Setup firewall
# Setup monitoring
```

**Server akan jalan di:** `http://your-domain.com`

### ⚠️ Considerations:
- 💰 Biaya hosting ($5-20/bulan)
- 🔧 Perlu maintenance
- 🔒 Perlu security setup
- ✅ Full control
- ✅ Custom domain

---

## ☁️ OPTION 3: Cloud Platform (Hugging Face, Railway, dll)

### ✅ Kapan Menggunakan:
- Deploy cepat & mudah
- Tidak mau manage server
- Butuh akses public 24/7
- Prototyping cepat

---

### 🤗 A. Hugging Face Spaces

**Best for:** Free tier, ML/AI projects, public API

#### Requirements:
- Akun Hugging Face (gratis)
- Git

#### Step-by-Step Deploy:

**1. Persiapan File**

Tambahkan file `app_hf.py` (sudah ada di project):
```python
# app_hf.py - Hugging Face version
import os
os.environ["GRADIO_SERVER_NAME"] = "0.0.0.0"
os.environ["GRADIO_SERVER_PORT"] = "7860"

from app import app
import uvicorn

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)
```

**2. Create Space di Hugging Face**
```bash
# Login
huggingface-cli login

# Create Space
huggingface-cli repo create --type space --space_sdk docker YOUR_SPACE_NAME
```

**3. Push Code**
```bash
cd C:\Users\USER\Desktop\Clyptoclips.ai
git init
git add .
git commit -m "Initial commit"
git remote add origin https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME
git push -u origin main
```

**4. Configure Space**
- Space SDK: Docker
- Hardware: CPU Basic (gratis) atau GPU (paid)

**URL:** `https://YOUR_USERNAME-YOUR_SPACE_NAME.hf.space`

#### Hugging Face Specs:
```
Free Tier:
- 2 CPU cores
- 16GB RAM
- 50GB storage
- Sleep after inactivity

Paid Tier ($9+/month):
- 4+ CPU cores / GPU
- 32GB+ RAM
- Always on
- Faster processing
```

---

### 🚂 B. Railway.app

**Best for:** Simple deploy, good free tier, auto scaling

#### Requirements:
- Akun Railway (gratis)
- Git/GitHub

#### Step-by-Step Deploy:

**1. Connect GitHub**
- Push project ke GitHub repo
- Connect Railway dengan GitHub

**2. Deploy**
```bash
# Railway akan auto-detect Dockerfile
# Atau bisa deploy via CLI:
railway login
railway init
railway up
```

**3. Configure**
- Set environment variables
- Set custom domain (optional)

**URL:** `https://your-app.up.railway.app`

#### Railway Specs:
```
Free Tier:
- $5 credit/month
- 512MB RAM
- 1GB storage
- Sleep after inactivity

Paid ($5+/month):
- More resources
- Always on
- Custom domains
```

---

### ☁️ C. Google Cloud Run / AWS Lambda

**Best for:** Auto-scaling, pay-per-use

#### Requirements:
- Google Cloud / AWS account
- Docker

#### Quick Deploy:
```bash
# Google Cloud Run
gcloud run deploy clyptoclips \
  --source . \
  --region us-central1 \
  --allow-unauthenticated

# AWS Lambda (requires adapter)
# Gunakan AWS Chalice atau Zappa
```

---

### 🔍 D. Render.com

**Best for:** Simple, free tier available

#### Deploy:
1. Connect GitHub repo
2. Choose "Web Service"
3. Build: `pip install -r requirements.txt`
4. Start: `python app.py`

**URL:** `https://your-app.onrender.com`

---

### 📊 Platform Comparison

| Platform | Free Tier | Pros | Cons |
|----------|-----------|------|------|
| **Hugging Face** | ✅ Good | ML-focused, 16GB RAM | Sleeps on inactivity |
| **Railway** | ✅ Limited | Easy setup, auto-deploy | $5 credit/month only |
| **Render** | ✅ Limited | Simple, reliable | Limited resources |
| **Google Cloud** | ✅ Trial | Scalable, powerful | Complex setup |
| **AWS** | ✅ Trial | Enterprise-grade | Steep learning curve |
| **VPS (DigitalOcean)** | ❌ Paid | Full control | Need maintenance |

---

## 🎯 Recommendation Berdasarkan Use Case

### 🧪 **Development & Testing:**
```
→ Local Development (Option 1)
   python app.py di komputer sendiri
```

### 🎓 **Learning & Prototyping:**
```
→ Hugging Face Spaces (Free tier)
   Deploy gratis, public access
```

### 💼 **Small Business / Personal Project:**
```
→ Railway.app atau Render.com
   Simple, affordable ($5-10/month)
```

### 🏢 **Production / Enterprise:**
```
→ VPS (DigitalOcean, Linode) atau Cloud (AWS, GCP)
   Full control, scalable
```

### 🔒 **Internal/Private Use:**
```
→ Self-hosted on local server
   Full privacy, no cloud
```

---

## 🔧 Project Status - Ready for:

✅ **Local Development** - Tested & working
✅ **Docker Deployment** - Dockerfile ready
✅ **Hugging Face** - Compatible (need app_hf.py)
✅ **Railway/Render** - Compatible
✅ **VPS/Server** - Ready to deploy
✅ **Cloud Platforms** - Docker-ready

---

## 📝 Next Steps

### Untuk Local Development:
```bash
1. python app.py
2. python quick_test.py
3. Buka http://localhost:7860/docs
```

### Untuk Deploy Production:
```bash
1. Pilih platform (Hugging Face, Railway, VPS)
2. Setup environment variables
3. Deploy dengan Docker atau direct
4. Test endpoint
5. Configure domain (optional)
```

---

## 🆘 Need Help?

**Local Issues:**
- Check: QUICK_START.md
- Run: python quick_test.py

**Deployment Issues:**
- Hugging Face: Check Space logs
- Railway: Check deployment logs
- VPS: Check server logs (journalctl)

**Testing:**
- Check: RUN_TESTS.md
- Check: TEST_RESULTS.md

---

## ✅ Checklist

### Local Development:
- [ ] Python 3.10-3.12 installed
- [ ] Dependencies installed
- [ ] Spacy model downloaded
- [ ] Server running (python app.py)
- [ ] Tests passing (quick_test.py)

### Production Deployment:
- [ ] Platform chosen
- [ ] Account created
- [ ] Environment variables set
- [ ] Docker tested locally
- [ ] Deployed successfully
- [ ] Domain configured (optional)
- [ ] SSL certificate setup (if custom domain)
- [ ] Monitoring setup

---

**Current Status:** ✅ Ready for both Local & Production deployment!
