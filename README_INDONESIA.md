# 🎬 Clyptoclips.ai - Video Processing API

API untuk processing video dengan AI: transcription, scene detection, sentiment analysis, dan video cutting.

---

## 🎯 Apa yang Bisa Dilakukan?

✅ Download video dari YouTube
✅ Transcribe audio ke text (Whisper AI)
✅ Deteksi scene changes
✅ Analisis sentiment text
✅ Potong video sesuai timestamp
✅ Extract key frames
✅ Integrasi dengan n8n

---

## 🚀 3 CARA MENGGUNAKAN

### 1️⃣ **LOCAL** - Di Komputer Anda (Testing/Development)

**Kapan?** Testing, development, tidak perlu akses 24/7

**Requirements:**
- Python 3.10-3.12
- 4GB RAM
- Windows/Mac/Linux

**Install & Run:**
```bash
# 1. Navigate ke folder
cd C:\Users\USER\Desktop\Clyptoclips.ai

# 2. Install dependencies
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# 3. Run server
python app.py

# 4. Test (di terminal lain)
python quick_test.py
```

**Akses:** http://localhost:7860

**Dokumentasi:** Baca `QUICK_START.md`

---

### 2️⃣ **CLOUD PLATFORM** - Deploy Online (Production 24/7)

#### 🤗 A. Hugging Face Spaces (Recommended - FREE!)

**Kapan?** Public API, gratis, mudah deploy

**Cara Deploy:**
1. Buat akun di https://huggingface.co
2. Create New Space → SDK: Docker
3. Upload semua file dari folder ini
4. Tunggu build (~5-10 menit)
5. Done! Akses via: `https://[username]-[space].hf.space`

**Dokumentasi:** Baca `SETUP_GUIDE.md` (detail lengkap)

**Specs:**
- Free: 16GB RAM, 2 CPU cores
- Paid: GPU, lebih cepat, always-on

---

#### 🚂 B. Railway.app (Simple Deploy)

**Kapan?** Simple, auto-scaling, $5 credit gratis

**Cara Deploy:**
1. Push ke GitHub
2. Import di railway.app
3. Auto-detect Dockerfile
4. Deploy!

**URL:** `https://[app].up.railway.app`

---

#### ☁️ C. Render.com / Fly.io (Free Tier Available)

Similar dengan Railway, simple deploy

---

### 3️⃣ **SELF-HOSTED** - Server/VPS Anda (Full Control)

**Kapan?** Butuh kontrol penuh, internal use, custom infra

**Requirements:**
- VPS (DigitalOcean, AWS, Azure, dll)
- 4GB RAM, 20GB storage
- Ubuntu/Linux

**Deploy dengan Docker:**
```bash
# 1. Upload project ke server
scp -r Clyptoclips.ai/ user@server:/home/user/

# 2. SSH & deploy
ssh user@server
cd /home/user/Clyptoclips.ai
docker-compose up -d
```

**Akses:** http://your-server-ip:7860

---

## 📚 Dokumentasi Lengkap

| File | Untuk Apa |
|------|-----------|
| **QUICK_START.md** | 🚀 Panduan cepat - START HERE! |
| **DEPLOYMENT_OPTIONS.md** | 🌐 Detail semua opsi deployment |
| **SETUP_GUIDE.md** | 🤗 Deploy ke Hugging Face (detail) |
| **API_DOCS.md** | 📖 Dokumentasi API lengkap |
| **RUN_TESTS.md** | 🧪 Cara testing |
| **N8N_GUIDE.md** | 🔗 Integrasi dengan n8n |

---

## 🧪 Testing

```bash
# Fast test (~1 menit)
python quick_test.py

# Complete test (~5 menit)
python test_complete.py

# Full workflow test
python test_full_workflow.py
```

---

## 📊 Comparison

| Opsi | Biaya | Akses | Maintenance | Best For |
|------|-------|-------|-------------|----------|
| **Local** | Gratis | Localhost | Tidak ada | Development |
| **Hugging Face** | Gratis/Paid | Public 24/7 | Tidak ada | Prototype/Public API |
| **Railway/Render** | $5-10/bulan | Public 24/7 | Tidak ada | Production |
| **VPS** | $5-20/bulan | Public 24/7 | Perlu setup | Enterprise |

---

## 🎯 Recommendation

### Untuk Anda (Sekarang):
```
1. Testing Local:
   → python app.py
   → Baca: QUICK_START.md

2. Deploy Public:
   → Hugging Face Spaces (GRATIS!)
   → Baca: SETUP_GUIDE.md
```

---

## 📁 Struktur Project

```
Clyptoclips.ai/                    (24 files, clean & organized)
├── 🔧 Core: app.py, requirements.txt, Docker files
├── 📚 Docs: QUICK_START.md, API_DOCS.md, guides
├── 🧪 Tests: quick_test.py, test scripts
└── 🚀 Deploy: Docker, deployment guides
```

**Detail:** Lihat `FINAL_STRUCTURE.md`

---

## ✅ Status

✅ **Tested** - All features working
✅ **Local** - Ready to run on your computer
✅ **Production** - Ready to deploy online
✅ **Docker** - Container ready
✅ **Documentation** - Complete guides

---

## 🆘 Butuh Bantuan?

**Local Installation:**
→ Baca: `QUICK_START.md`

**Deploy ke Hugging Face:**
→ Baca: `SETUP_GUIDE.md`

**Deploy ke Platform Lain:**
→ Baca: `DEPLOYMENT_OPTIONS.md`

**API Documentation:**
→ Baca: `API_DOCS.md`

**Testing:**
→ Baca: `RUN_TESTS.md`

---

## 🎉 Quick Commands

```bash
# LOCAL
python app.py              # Start server
python quick_test.py       # Test API

# DEPLOYMENT
docker-compose up          # Docker local
git push origin main       # Push to cloud

# TESTING
http://localhost:7860/docs # Swagger UI
```

---

## 📞 Support

- **Documentation:** Semua ada di folder ini
- **Issues:** Check TEST_RESULTS.md
- **Structure:** Check FINAL_STRUCTURE.md

---

**🚀 Project ini SIAP untuk:**
- ✅ Development local di komputer Anda
- ✅ Deploy ke Hugging Face Spaces (gratis!)
- ✅ Deploy ke cloud platform (Railway, Render, dll)
- ✅ Deploy ke server/VPS Anda sendiri

**Pilih yang sesuai kebutuhan Anda!**

---

**Last Updated:** 2025-11-24
**Version:** 1.0.0
**Status:** Production Ready
