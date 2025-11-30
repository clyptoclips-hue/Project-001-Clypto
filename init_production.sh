#!/bin/bash
# Production Initialization Script
# Run this once on new deployment

set -e

echo "🚀 Clyptoclips Production Setup"
echo "================================"

# Create required directories
echo "📁 Creating directories..."
mkdir -p temp uploads outputs logs
chmod 755 temp uploads outputs logs

# Download spacy model if not present
echo "📦 Checking Spacy model..."
python -m spacy download en_core_web_sm 2>/dev/null || echo "Spacy model already installed"

# Create initial log file
echo "📝 Setting up logging..."
touch logs/api.log

# Show configuration
echo ""
echo "✅ Production setup complete!"
echo ""
echo "📊 Configuration:"
echo "  - Server Port: 8000 (Hugging Face: 7860)"
echo "  - Temp Directory: ./temp"
echo "  - Uploads Directory: ./uploads"
echo "  - Outputs Directory: ./outputs"
echo "  - Logs Directory: ./logs"
echo ""
echo "🚀 To start the server:"
echo "  uvicorn app:app --host 0.0.0.0 --port 8000"
echo ""
echo "📚 API Documentation:"
echo "  http://localhost:8000/docs"
echo ""
