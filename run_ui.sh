#!/bin/bash
# Launch the Git Documentation Agent Web UI

echo "🚀 Starting Git Documentation Agent Web UI..."
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ Error: .env file not found"
    echo "Please create a .env file with your GEMINI_API_KEY"
    echo ""
    echo "Example:"
    echo "  echo 'GEMINI_API_KEY=your_key_here' > .env"
    exit 1
fi

# Check if dependencies are installed
python -c "import gradio" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

echo "✅ Starting web interface..."
echo ""
echo "🌐 The UI will open in your browser at: http://localhost:7860"
echo ""
python app.py

