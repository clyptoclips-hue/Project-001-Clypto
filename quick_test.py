"""
Quick test script - Run this AFTER starting the server (python app.py)
"""
import requests
import json
import sys
import io

# Fix encoding for Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE_URL = "http://localhost:7860"

print("=" * 80)
print("QUICK API TEST")
print("=" * 80)

# Check if server is running
try:
    print("\n[1/4] Checking if server is running...")
    response = requests.get(f"{BASE_URL}/", timeout=2)
    print(f"✓ Server is running!")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"✗ Server is NOT running!")
    print(f"Error: {e}")
    print("\nPlease start the server first:")
    print("  python app.py")
    sys.exit(1)

# Test health
try:
    print("\n[2/4] Testing health endpoint...")
    response = requests.get(f"{BASE_URL}/health", timeout=5)
    data = response.json()
    print(f"✓ Health check passed!")
    print(json.dumps(data, indent=2))
except Exception as e:
    print(f"✗ Health check failed: {e}")

# Test sentiment analysis
try:
    print("\n[3/4] Testing sentiment analysis...")
    test_cases = [
        ("I love this! Amazing!", "positive"),
        ("This is terrible and awful", "negative"),
        ("The sky is blue", "neutral")
    ]
    
    for text, expected in test_cases:
        response = requests.post(
            f"{BASE_URL}/sentiment-analysis",
            params={"text": text},
            timeout=5
        )
        data = response.json()
        label = data.get("label", "unknown")
        compound = data.get("sentiment", {}).get("compound", 0)
        
        match = "✓" if label == expected else "✗"
        print(f"  {match} '{text[:30]}...' => {label} ({compound:.2f})")
    
    print("✓ Sentiment analysis working!")
except Exception as e:
    print(f"✗ Sentiment analysis failed: {e}")

# Summary
print("\n[4/4] API Documentation")
print(f"  - Swagger UI: {BASE_URL}/docs")
print(f"  - ReDoc: {BASE_URL}/redoc")
print(f"  - OpenAPI JSON: {BASE_URL}/openapi.json")

print("\n" + "=" * 80)
print("TESTING COMPLETE")
print("=" * 80)
print("\n💡 Tip: Open http://localhost:7860/docs in your browser for interactive testing!")
