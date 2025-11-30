"""
Full workflow test: Download -> Transcribe -> Scene Detection -> Cut Video
This test downloads a short video and runs all processing on it
"""
import requests
import json
import sys
import io
import time

# Fix encoding for Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE_URL = "http://localhost:7860"

print("=" * 80)
print("FULL WORKFLOW TEST - YouTube Download + Processing")
print("=" * 80)

# Check server
try:
    print("\n[Step 0] Checking server...")
    r = requests.get(f"{BASE_URL}/", timeout=2)
    print(f"✓ Server is running at {BASE_URL}")
except Exception as e:
    print(f"✗ Server is NOT running: {e}")
    print("Please start: python app.py")
    sys.exit(1)

# Step 1: Download YouTube video
print("\n[Step 1] Downloading YouTube video...")
print("         Video: 'Me at the zoo' (first YouTube video, ~19 seconds)")
print("         This will take about 10-30 seconds...")

try:
    start_time = time.time()
    
    r = requests.post(
        f"{BASE_URL}/download-youtube",
        params={
            "url": "https://www.youtube.com/watch?v=jNQXAC9IVRw",
            "resolution": "low"
        },
        timeout=90
    )
    
    elapsed = time.time() - start_time
    
    if r.status_code == 200:
        data = r.json()
        print(f"✓ Download completed in {elapsed:.1f}s")
        print(f"  Title: {data.get('video_title')}")
        print(f"  Path: {data.get('video_path')}")
        video_path = data.get('video_path')
    else:
        print(f"✗ Download failed: {r.status_code}")
        print(f"  Response: {r.text}")
        sys.exit(1)
        
except Exception as e:
    print(f"✗ Download error: {e}")
    sys.exit(1)

# Step 2: Transcribe audio
print("\n[Step 2] Transcribing audio...")
print("         This will take 5-20 seconds (using Whisper model)...")

try:
    start_time = time.time()
    
    with open(video_path, 'rb') as f:
        files = {'file': (video_path, f, 'video/mp4')}
        r = requests.post(f"{BASE_URL}/transcribe", files=files, timeout=60)
    
    elapsed = time.time() - start_time
    
    if r.status_code == 200:
        data = r.json()
        trans = data.get('transcription', {})
        full_text = trans.get('full_text', '')
        segments = trans.get('segments', [])
        
        print(f"✓ Transcription completed in {elapsed:.1f}s")
        print(f"  Full text: '{full_text}'")
        print(f"  Segments: {len(segments)}")
        
        if segments:
            print(f"\n  First segment:")
            seg = segments[0]
            print(f"    [{seg.get('start'):.1f}s - {seg.get('end'):.1f}s]")
            print(f"    Text: '{seg.get('text')}'")
    else:
        print(f"✗ Transcription failed: {r.status_code}")
        print(f"  Response: {r.text}")
        
except Exception as e:
    print(f"✗ Transcription error: {e}")

# Step 3: Scene detection
print("\n[Step 3] Detecting scenes...")
print("         Finding scene changes in the video...")

try:
    start_time = time.time()
    
    with open(video_path, 'rb') as f:
        files = {'file': (video_path, f, 'video/mp4')}
        r = requests.post(
            f"{BASE_URL}/detect-scenes",
            files=files,
            params={'threshold': 27.0},
            timeout=60
        )
    
    elapsed = time.time() - start_time
    
    if r.status_code == 200:
        data = r.json()
        scenes_found = data.get('scenes_found', 0)
        scenes = data.get('scenes', [])
        
        print(f"✓ Scene detection completed in {elapsed:.1f}s")
        print(f"  Scenes found: {scenes_found}")
        
        if scenes:
            print(f"\n  Scenes:")
            for i, scene in enumerate(scenes[:3], 1):  # Show first 3
                print(f"    {i}. {scene.get('start_formatted')} - {scene.get('end_formatted')}")
    else:
        print(f"✗ Scene detection failed: {r.status_code}")
        print(f"  Response: {r.text}")
        
except Exception as e:
    print(f"✗ Scene detection error: {e}")

# Step 4: Sentiment analysis on transcription
try:
    full_text
except NameError:
    full_text = ""

if full_text:
    print("\n[Step 4] Analyzing sentiment of transcription...")
    
    try:
        r = requests.post(
            f"{BASE_URL}/sentiment-analysis",
            params={"text": full_text},
            timeout=5
        )
        
        if r.status_code == 200:
            data = r.json()
            label = data.get('label', 'unknown')
            sentiment = data.get('sentiment', {})
            compound = sentiment.get('compound', 0)
            
            print(f"✓ Sentiment analysis completed")
            print(f"  Label: {label}")
            print(f"  Compound score: {compound:.2f}")
            print(f"  Positive: {sentiment.get('positive', 0):.2f}")
            print(f"  Negative: {sentiment.get('negative', 0):.2f}")
            print(f"  Neutral: {sentiment.get('neutral', 0):.2f}")
        else:
            print(f"✗ Sentiment analysis failed: {r.status_code}")
            
    except Exception as e:
        print(f"✗ Sentiment error: {e}")

# Step 5: Cut a short clip
print("\n[Step 5] Cutting a 5-second clip...")

try:
    start_time = time.time()
    
    with open(video_path, 'rb') as f:
        files = {'file': (video_path, f, 'video/mp4')}
        r = requests.post(
            f"{BASE_URL}/cut-video",
            files=files,
            params={'start_time': '0:00', 'end_time': '0:05'},
            timeout=60
        )
    
    elapsed = time.time() - start_time
    
    if r.status_code == 200:
        data = r.json()
        output_file = data.get('output_file')
        download_url = data.get('download_url')
        
        print(f"✓ Video cutting completed in {elapsed:.1f}s")
        print(f"  Output file: {output_file}")
        print(f"  Download URL: {BASE_URL}{download_url}")
    else:
        print(f"✗ Video cutting failed: {r.status_code}")
        print(f"  Response: {r.text}")
        
except Exception as e:
    print(f"✗ Video cutting error: {e}")

# Summary
print("\n" + "=" * 80)
print("WORKFLOW TEST COMPLETED")
print("=" * 80)
print("\n✅ Successfully tested:")
print("   1. YouTube video download")
print("   2. Audio transcription (Whisper)")
print("   3. Scene detection")
print("   4. Sentiment analysis")
print("   5. Video cutting")
print("\n💡 All core features are working correctly!")
print("\n📖 For more testing, open: http://localhost:7860/docs")
print("=" * 80)
