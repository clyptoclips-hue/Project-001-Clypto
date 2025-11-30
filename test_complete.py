"""
Complete API Test - Tests all endpoints including file uploads
Requirements: Server must be running (python app.py)
"""
import requests
import json
import sys
import io
import os

# Fix encoding for Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE_URL = "http://localhost:7860"

def print_header(text):
    print("\n" + "=" * 80)
    print(f"  {text}")
    print("=" * 80)

def print_test(name, passed, details=None):
    status = "✓ PASS" if passed else "✗ FAIL"
    print(f"\n{status} - {name}")
    if details:
        print(f"   {details}")

print_header("CLYPTOCLIPS API - COMPLETE TEST SUITE")

# Check server
try:
    print("\n[1/8] Checking server connection...")
    r = requests.get(f"{BASE_URL}/", timeout=2)
    print_test("Server Connection", r.status_code == 200, f"Status: {r.status_code}")
except Exception as e:
    print_test("Server Connection", False, f"Error: {e}")
    print("\n⚠️  Please start the server first: python app.py")
    sys.exit(1)

# Test 1: Health Check
print("\n[2/8] Testing health endpoint...")
try:
    r = requests.get(f"{BASE_URL}/health")
    data = r.json()
    passed = r.status_code == 200 and data.get("status") == "healthy"
    
    details = f"""
    FFmpeg: {'✓' if data.get('ffmpeg_available') else '✗'}
    Whisper: {'✓' if data.get('whisper_loaded') else '✗'}
    Spacy: {'✓' if data.get('spacy_loaded') else '✗'}
    Sentiment: {'✓' if data.get('sentiment_analyzer_loaded') else '✗'}
    OpenCV: {'✓' if data.get('opencv_available') else '✗'}
    """
    print_test("Health Check", passed, details.strip())
except Exception as e:
    print_test("Health Check", False, str(e))

# Test 2: Sentiment Analysis
print("\n[3/8] Testing sentiment analysis...")
try:
    tests = [
        ("I love this product! Amazing and wonderful!", "positive"),
        ("This is terrible. Worst experience ever!", "negative"),
        ("The sky is blue and grass is green.", "neutral")
    ]
    
    all_passed = True
    for text, expected in tests:
        r = requests.post(f"{BASE_URL}/sentiment-analysis", params={"text": text})
        data = r.json()
        label = data.get("label")
        compound = data.get("sentiment", {}).get("compound", 0)
        
        passed = label == expected
        all_passed = all_passed and passed
        
        match = "✓" if passed else "✗"
        print(f"   {match} {expected:8} (score: {compound:+.2f}) - '{text[:40]}'")
    
    print_test("Sentiment Analysis", all_passed)
except Exception as e:
    print_test("Sentiment Analysis", False, str(e))

# Test 3: YouTube Download (optional - slow test)
print("\n[4/8] Testing YouTube download...")
# Set to True to enable this test (takes ~30 seconds)
test_youtube = False

if test_youtube:
    try:
        print("   Downloading test video (Me at the zoo - first YouTube video)...")
        r = requests.post(
            f"{BASE_URL}/download-youtube",
            params={
                "url": "https://www.youtube.com/watch?v=jNQXAC9IVRw",
                "resolution": "low"
            },
            timeout=60
        )
        data = r.json()
        passed = r.status_code == 200 and data.get("status") == "success"
        
        if passed:
            details = f"Downloaded: {data.get('video_title')} -> {data.get('video_path')}"
        else:
            details = data.get("detail", "Unknown error")
        
        print_test("YouTube Download", passed, details)
    except Exception as e:
        print_test("YouTube Download", False, str(e))
else:
    print("   ⊘ Skipped (user choice)")

# Test 4: File upload endpoints (need sample video)
print("\n[5/8] Testing file upload endpoints...")
print("   Looking for test video files...")

# Look for downloaded video or any mp4 file
test_video_paths = [
    "temp/downloaded.mp4",
    "temp/*.mp4",
]

test_video = None
for path in test_video_paths:
    import glob
    files = glob.glob(path)
    if files:
        test_video = files[0]
        break

if test_video and os.path.exists(test_video):
    print(f"   Found test video: {test_video}")
    
    # Test transcription
    print("\n   [5a] Testing transcription endpoint...")
    try:
        with open(test_video, 'rb') as f:
            files = {'file': (os.path.basename(test_video), f, 'video/mp4')}
            r = requests.post(f"{BASE_URL}/transcribe", files=files, timeout=60)
        
        data = r.json()
        passed = r.status_code == 200 and data.get("status") == "success"
        
        if passed:
            trans = data.get("transcription", {})
            text = trans.get("full_text", "")[:100]
            details = f"Transcribed: '{text}...'"
        else:
            details = data.get("detail", "Unknown error")
        
        print_test("   Transcription", passed, details)
    except Exception as e:
        print_test("   Transcription", False, str(e))
    
    # Test scene detection
    print("\n   [5b] Testing scene detection endpoint...")
    try:
        with open(test_video, 'rb') as f:
            files = {'file': (os.path.basename(test_video), f, 'video/mp4')}
            r = requests.post(f"{BASE_URL}/detect-scenes", files=files, timeout=60)
        
        data = r.json()
        passed = r.status_code == 200 and data.get("status") == "success"
        
        if passed:
            scenes = data.get("scenes_found", 0)
            details = f"Found {scenes} scene(s)"
        else:
            details = data.get("detail", "Unknown error")
        
        print_test("   Scene Detection", passed, details)
    except Exception as e:
        print_test("   Scene Detection", False, str(e))
    
    # Test video cutting
    print("\n   [5c] Testing video cutting endpoint...")
    try:
        with open(test_video, 'rb') as f:
            files = {'file': (os.path.basename(test_video), f, 'video/mp4')}
            params = {'start_time': '0:00', 'end_time': '0:05'}
            r = requests.post(f"{BASE_URL}/cut-video", files=files, params=params, timeout=60)
        
        data = r.json()
        passed = r.status_code == 200 and data.get("status") == "success"
        
        if passed:
            output = data.get("output_file", "")
            details = f"Created clip: {output}"
        else:
            details = data.get("detail", "Unknown error")
        
        print_test("   Video Cutting", passed, details)
    except Exception as e:
        print_test("   Video Cutting", False, str(e))
    
else:
    print("   ⊘ No test video found - skipping file upload tests")
    print("   💡 Tip: Download a video first using YouTube download endpoint")

# Test 5: API Documentation
print("\n[6/8] Testing API documentation...")
try:
    r = requests.get(f"{BASE_URL}/docs", timeout=5)
    passed = r.status_code == 200
    print_test("Swagger UI", passed, "Available at /docs")
except Exception as e:
    print_test("Swagger UI", False, str(e))

try:
    r = requests.get(f"{BASE_URL}/openapi.json", timeout=5)
    passed = r.status_code == 200
    print_test("OpenAPI Schema", passed, "Available at /openapi.json")
except Exception as e:
    print_test("OpenAPI Schema", False, str(e))

# Summary
print_header("TEST SUMMARY")

print("\n✅ Core Features Tested:")
print("   • Server connectivity")
print("   • Health monitoring")  
print("   • Sentiment analysis")
print("   • API documentation")

print("\n📝 Optional Features:")
print("   • YouTube download (slow test)")
print("   • File transcription (needs video)")
print("   • Scene detection (needs video)")
print("   • Video cutting (needs video)")

print("\n💡 Next Steps:")
print("   1. Open interactive docs: http://localhost:7860/docs")
print("   2. Test file uploads via Swagger UI")
print("   3. Download a video to test all features:")
print("      POST /download-youtube")
print("   4. Use downloaded video for other endpoints")

print("\n" + "=" * 80)
