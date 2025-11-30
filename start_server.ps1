# 🚀 Start Server - FastAPI Video Processing API
# Script untuk menjalankan server secara lokal

Write-Host "
╔════════════════════════════════════════════════════════════════╗
║                 CLYPTOCLIPS VIDEO PROCESSING API               ║
║                      Starting Server...                        ║
╚════════════════════════════════════════════════════════════════╝
" -ForegroundColor Magenta

# ========================================
# STEP 1: Check Python
# ========================================

Write-Host "📋 Checking Python installation..." -ForegroundColor Yellow

try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} 
catch {
    Write-Host "❌ Python tidak ditemukan! Install Python 3.10+ terlebih dahulu" -ForegroundColor Red
    exit 1
}

# ========================================
# STEP 2: Check Dependencies
# ========================================

Write-Host "`n📦 Checking dependencies..." -ForegroundColor Yellow

$requiredPackages = @(
    "fastapi",
    "uvicorn",
    "yt-dlp",
    "openai-whisper",
    "opencv-python-headless",
    "moviepy",
    "spacy",
    "vaderSentiment",
    "scenedetect"
)

$missingPackages = @()

foreach ($package in $requiredPackages) {
    try {
        $result = python -c "import $($package.Replace('-', '_'))" 2>&1
        Write-Host "✅ $package" -ForegroundColor Green
    }
    catch {
        Write-Host "❌ $package MISSING" -ForegroundColor Red
        $missingPackages += $package
    }
}

if ($missingPackages.Count -gt 0) {
    Write-Host "`n⚠️  Missing packages detected. Installing..." -ForegroundColor Yellow
    pip install -r requirements.txt
}
else {
    Write-Host "`n✅ All dependencies installed!" -ForegroundColor Green
}

# ========================================
# STEP 3: Create Required Directories
# ========================================

Write-Host "`n📁 Creating required directories..." -ForegroundColor Yellow

$dirs = @("temp", "uploads", "outputs")
foreach ($dir in $dirs) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
        Write-Host "✅ Created $dir/" -ForegroundColor Green
    }
    else {
        Write-Host "✅ $dir/ exists" -ForegroundColor Gray
    }
}

# ========================================
# STEP 4: Start Server
# ========================================

Write-Host "`n🚀 Starting FastAPI server..." -ForegroundColor Cyan
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "Server akan berjalan di:" -ForegroundColor Yellow
Write-Host "  🌐 http://localhost:8000" -ForegroundColor Green
Write-Host "  📚 Docs: http://localhost:8000/docs" -ForegroundColor Green
Write-Host "  🔍 ReDoc: http://localhost:8000/redoc" -ForegroundColor Green
Write-Host "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━" -ForegroundColor Cyan
Write-Host "`n⏹️  Press CTRL+C untuk menghentikan server`n" -ForegroundColor Yellow

uvicorn app:app --host 0.0.0.0 --port 8000 --reload

