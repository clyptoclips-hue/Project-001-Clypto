from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import uvicorn
import os
import yt_dlp
import time
import subprocess
import cv2
import numpy as np
import whisper
from scenedetect import detect, AdaptiveDetector
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import spacy
import ffmpeg
import shutil

# --- INIT FASTAPI ---
app = FastAPI(
    title="AI Video Processing API",
    description="API untuk video processing: transcription, scene detection, sentiment analysis, video cutting",
    version="1.0.0"
)

# --- CORS SETUP (untuk n8n) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- INIT MODELS ---
try:
    whisper_model = whisper.load_model("base")
    nlp = spacy.load("en_core_web_sm")
    sentiment_analyzer = SentimentIntensityAnalyzer()
    print("[DEBUG] All models loaded successfully")
except Exception as e:
    print(f"[WARNING] Model loading error: {e}")
    whisper_model = None
    nlp = None
    sentiment_analyzer = None

# --- HELPER FUNCTIONS ---

def time_to_seconds(time_str):
    """Ubah MM:SS atau M:SS jadi detik"""
    try:
        parts = time_str.split(':')
        if len(parts) == 2:
            m, s = int(parts[0]), int(parts[1])
        else:
            s = int(parts[0])
            m = 0
        return m * 60 + s
    except:
        return 0

def seconds_to_time(seconds):
    """Convert seconds ke MM:SS format"""
    mins = int(seconds) // 60
    secs = int(seconds) % 60
    return f"{mins}:{secs:02d}"

def get_video_duration(video_path):
    """Get video duration dalam seconds"""
    try:
        probe = ffmpeg.probe(video_path)
        duration = float(probe['format']['duration'])
        return duration
    except:
        try:
            video = cv2.VideoCapture(video_path)
            fps = video.get(cv2.CAP_PROP_FPS)
            frame_count = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
            duration = frame_count / fps
            video.release()
            return duration
        except:
            return 0

def download_youtube(url, resolution='low'):
    """Download video dari YouTube"""
    os.makedirs("temp", exist_ok=True)
    
    if resolution == 'low':
        # Force video+audio format, prefer mp4
        format_str = 'best[ext=mp4][height<=480]/best[height<=480]/bestvideo[height<=480]+bestaudio/best'
    else:
        format_str = 'best[ext=mp4][height<=1080]/best[height<=1080]/bestvideo[height<=1080]+bestaudio/best'

    ydl_opts = {
        'format': format_str,
        'outtmpl': 'temp/downloaded_%(id)s.%(ext)s',
        'merge_output_format': 'mp4',
        'noplaylist': True,
        'quiet': False,
        'no_warnings': False,
        'socket_timeout': 30,
        'retries': 10,
        'fragment_retries': 10,
        'file_access_retries': 10,
        'skip_unavailable_fragments': True,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            downloaded_file = ydl.prepare_filename(info)
            video_title = info.get('title', 'YouTube Video')
            
            # Check if file exists
            if os.path.exists(downloaded_file):
                print(f"[DEBUG] Downloaded file: {downloaded_file}")
                return downloaded_file, video_title
            else:
                # Try to find the file with any extension
                import glob
                video_id = info.get('id', '')
                pattern = f"temp/downloaded_{video_id}.*"
                files = glob.glob(pattern)
                
                if files:
                    print(f"[DEBUG] Found file: {files[0]}")
                    return files[0], video_title
                else:
                    raise Exception(f"File not found. Expected: {downloaded_file}, Pattern: {pattern}")
                
    except Exception as e:
        raise Exception(f"YouTube download failed: {str(e)}")

def detect_scenes(video_path, threshold=27.0):
    """Deteksi scene changes menggunakan SceneDetect"""
    try:
        scenes = detect(video_path, AdaptiveDetector(threshold=threshold))
        return [(s[0].get_seconds(), s[1].get_seconds()) for s in scenes]
    except Exception as e:
        print(f"[ERROR] Scene detection failed: {e}")
        return []

def transcribe_audio(video_path):
    """Transcribe audio dari video menggunakan Whisper"""
    try:
        if whisper_model is None:
            return {"error": "Whisper model not loaded"}
        
        result = whisper_model.transcribe(video_path, language="en")
        
        segments = []
        for seg in result['segments']:
            segments.append({
                "start": seg['start'],
                "end": seg['end'],
                "text": seg['text'],
                "confidence": seg.get('no_speech_prob', 0)
            })
        
        return {
            "full_text": result['text'],
            "language": result.get('language', 'unknown'),
            "segments": segments
        }
    except Exception as e:
        raise Exception(f"Transcription failed: {str(e)}")

def extract_frames(video_path, num_frames=5):
    """Extract key frames dari video"""
    try:
        video = cv2.VideoCapture(video_path)
        frame_count = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
        
        frames = []
        indices = np.linspace(0, frame_count - 1, num_frames, dtype=int)
        
        for idx in indices:
            video.set(cv2.CAP_PROP_POS_FRAMES, idx)
            ret, frame = video.read()
            if ret:
                frames.append({
                    "index": int(idx),
                    "timestamp": float(idx / video.get(cv2.CAP_PROP_FPS))
                })
        
        video.release()
        return frames
    except Exception as e:
        print(f"[ERROR] Frame extraction failed: {e}")
        return []

def analyze_sentiment(text):
    """Analisis sentiment dari text"""
    try:
        if sentiment_analyzer is None:
            return {"error": "Sentiment analyzer not loaded"}
        
        scores = sentiment_analyzer.polarity_scores(text)
        return {
            "compound": scores['compound'],
            "positive": scores['pos'],
            "negative": scores['neg'],
            "neutral": scores['neu']
        }
    except Exception as e:
        print(f"[ERROR] Sentiment analysis failed: {e}")
        return {}

def cut_video_segment(input_path, start_time, end_time, output_path):
    """Potong video pakai FFmpeg"""
    if os.path.exists(output_path):
        os.remove(output_path)
        
    start_sec = time_to_seconds(start_time)
    end_sec = time_to_seconds(end_time)
    duration = end_sec - start_sec

    try:
        ffmpeg.input(input_path, ss=start_sec, t=duration).output(
            output_path, 
            c_v='libx264',
            c_a='aac',
            strict='experimental'
        ).run(capture_stdout=True, capture_stderr=True)
        return output_path
    except Exception as e:
        print(f"[ERROR] Video cutting failed: {e}")
        raise Exception(f"Video cutting failed: {str(e)}")

# --- API ENDPOINTS ---

@app.get("/")
def read_root():
    """Health check endpoint"""
    return {
        "message": "AI Video Processing API",
        "version": "1.0.0",
        "features": [
            "YouTube download",
            "Audio transcription (Whisper)",
            "Scene detection",
            "Sentiment analysis",
            "Video cutting",
            "Frame extraction"
        ],
        "note": "Gemini AI integration removed - use n8n for AI analysis"
    }

@app.get("/health")
def health_check():
    """Health check dengan status semua dependencies"""
    return {
        "status": "healthy",
        "ffmpeg_available": os.system("ffmpeg -version > /dev/null 2>&1") == 0,
        "whisper_loaded": whisper_model is not None,
        "spacy_loaded": nlp is not None,
        "sentiment_analyzer_loaded": sentiment_analyzer is not None,
        "opencv_available": True
    }

@app.post("/download-youtube")
async def download_youtube_video(url: str, resolution: str = "low"):
    """
    Download video dari YouTube
    
    resolution: 'low' (360p) atau 'best' (1080p)
    """
    try:
        if not url:
            raise HTTPException(status_code=400, detail="URL tidak boleh kosong")
        
        print(f"[DEBUG] Downloading: {url}")
        video_path, video_title = download_youtube(url, resolution)
        
        return {
            "status": "success",
            "video_title": video_title,
            "video_path": video_path,
            "message": "Video berhasil diunduh"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/transcribe")
async def transcribe_video(file: UploadFile = File(...)):
    """Transcribe audio dari video"""
    try:
        os.makedirs("temp", exist_ok=True)
        video_path = f"temp/{file.filename}"
        
        # Stream file to disk instead of loading into memory
        with open(video_path, "wb") as f:
            shutil.copyfileobj(file.file, f)
        
        result = transcribe_audio(video_path)
        
        return {
            "status": "success",
            "filename": file.filename,
            "transcription": result
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/detect-scenes")
async def detect_video_scenes(
    file: UploadFile = File(...),
    threshold: float = 27.0
):
    """Deteksi scene changes dalam video"""
    try:
        os.makedirs("temp", exist_ok=True)
        video_path = f"temp/{file.filename}"
        
        # Stream file to disk instead of loading into memory
        with open(video_path, "wb") as f:
            shutil.copyfileobj(file.file, f)
        
        scenes = detect_scenes(video_path, threshold=threshold)
        
        return {
            "status": "success",
            "filename": file.filename,
            "scenes_found": len(scenes),
            "scenes": [
                {
                    "start": s[0],
                    "end": s[1],
                    "start_formatted": seconds_to_time(s[0]),
                    "end_formatted": seconds_to_time(s[1])
                }
                for s in scenes
            ]
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/sentiment-analysis")
async def analyze_text_sentiment(text: str):
    """Analisis sentiment dari text"""
    try:
        sentiment = analyze_sentiment(text)
        
        if sentiment.get("compound") >= 0.05:
            label = "positive"
        elif sentiment.get("compound") <= -0.05:
            label = "negative"
        else:
            label = "neutral"
        
        return {
            "status": "success",
            "text": text,
            "sentiment": sentiment,
            "label": label
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/cut-video")
async def cut_video(
    file: UploadFile = File(...),
    start_time: str = "0:00",
    end_time: str = "0:30"
):
    """Potong video sesuai timestamp"""
    try:
        os.makedirs("temp", exist_ok=True)
        video_path = f"temp/{file.filename}"
        
        # Stream file to disk instead of loading into memory
        with open(video_path, "wb") as f:
            shutil.copyfileobj(file.file, f)
        
        output_filename = f"clip_{int(time.time())}.mp4"
        output_path = f"temp/{output_filename}"
        
        cut_video_segment(video_path, start_time, end_time, output_path)
        
        if not os.path.exists(output_path):
            raise Exception("Video cutting failed")
        
        return {
            "status": "success",
            "output_file": output_filename,
            "download_url": f"/download/{output_filename}"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze-file")
async def analyze_file(
    file: UploadFile = File(...),
    analysis_type: str = "full"
):
    """
    Analisis video dengan transcription, scenes, dan sentimen
    
    analysis_type: 'full', 'transcription_only', 'scenes_only'
    """
    try:
        os.makedirs("temp", exist_ok=True)
        video_path = f"temp/{file.filename}"
        
        # Stream file to disk instead of loading into memory
        with open(video_path, "wb") as f:
            shutil.copyfileobj(file.file, f)
        
        print(f"[DEBUG] File uploaded: {video_path}")
        
        results = {"status": "success", "filename": file.filename}
        
        # Get video info
        duration = get_video_duration(video_path)
        results["video_info"] = {
            "duration_seconds": duration,
            "duration_formatted": seconds_to_time(duration)
        }
        
        if analysis_type in ["full", "transcription_only"]:
            transcript = transcribe_audio(video_path)
            results["transcription"] = transcript
        
        if analysis_type in ["full", "scenes_only"]:
            scenes = detect_scenes(video_path)
            results["scene_detection"] = {
                "scenes_found": len(scenes),
                "scenes": [
                    {
                        "start": s[0],
                        "end": s[1],
                        "start_formatted": seconds_to_time(s[0]),
                        "end_formatted": seconds_to_time(s[1])
                    }
                    for s in scenes
                ]
            }
        
        if analysis_type == "full":
            frames = extract_frames(video_path, num_frames=5)
            results["key_frames"] = frames
        
        return results
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download/{filename}")
async def download_file(filename: str):
    """Download file yang sudah diproses"""
    file_path = f"temp/{filename}"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(file_path, media_type="video/mp4", filename=filename)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)
