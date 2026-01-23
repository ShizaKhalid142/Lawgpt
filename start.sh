#!/bin/bash
# Startup script for LawGPT API

echo "Starting LawGPT API..."
echo ""

# Check if virtual environment exists
if [ -d "venv" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "Warning: .env file not found. Using default configuration."
    echo "Copy .env.example to .env and configure it for production use."
    echo ""
fi

# Check if dependencies are installed
if ! python -c "import fastapi" 2>/dev/null; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    echo ""
fi

# Start the server
echo "Starting FastAPI server on http://0.0.0.0:8000"
echo "API documentation: http://localhost:8000/docs"
echo ""
python main.py
