# LawGPT

An AI Agent that uses RAG to query knowledgebase containing laws related to Pakistan Constitution.

## Overview

LawGPT is a FastAPI-based REST API application that:
- Receives messages from different users
- Queries OpenWeb UI API to get responses from an LLM
- Maintains conversation history for each user
- Provides endpoints to manage chat interactions

## Features

- 💬 **Chat Endpoint**: Send messages and receive LLM responses
- 📜 **History Management**: Retrieve and clear conversation history per user
- 🔄 **Context Awareness**: Maintains full conversation context for better responses
- 🚀 **Fast & Async**: Built with FastAPI for high performance
- 🔌 **OpenWeb UI Integration**: Seamless integration with OpenWeb UI API

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Samirbinkhalid/LawGPT.git
cd LawGPT
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your OpenWeb UI API configuration
```

## Configuration

Create a `.env` file with the following variables:

```env
# OpenWeb UI API Configuration
OPENWEB_UI_BASE_URL=http://localhost:8080
OPENWEB_UI_API_KEY=your_api_key_here

# FastAPI Configuration
API_HOST=0.0.0.0
API_PORT=8000
```

## Running the Application

### Option 1: Using the startup script (Linux/Mac)

```bash
./start.sh
```

### Option 2: Direct Python execution

Start the FastAPI server:

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Option 3: Using Docker

Build and run with Docker:

```bash
# Build the image
docker build -t lawgpt-api .

# Run the container
docker run -p 8000:8000 --env-file .env lawgpt-api
```

Or use Docker Compose:

```bash
docker-compose up -d
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### 1. Root Endpoint
```
GET /
```
Returns API information and available endpoints.

### 2. Chat
```
POST /chat
```

Send a message and receive a response from the LLM.

**Request Body:**
```json
{
  "user_id": "user123",
  "message": "What are the fundamental rights in Pakistan Constitution?",
  "model": "llama3.2:latest"
}
```

**Response:**
```json
{
  "user_id": "user123",
  "message": "What are the fundamental rights in Pakistan Constitution?",
  "response": "The fundamental rights in Pakistan Constitution...",
  "timestamp": "2024-01-23T18:00:00.000000"
}
```

### 3. Get History
```
GET /history/{user_id}
```

Retrieve conversation history for a specific user.

**Response:**
```json
{
  "user_id": "user123",
  "messages": [
    {
      "role": "user",
      "content": "What are the fundamental rights?",
      "timestamp": "2024-01-23T18:00:00.000000"
    },
    {
      "role": "assistant",
      "content": "The fundamental rights include...",
      "timestamp": "2024-01-23T18:00:01.000000"
    }
  ],
  "total_messages": 2
}
```

### 4. Clear History
```
DELETE /history/{user_id}
```

Clear conversation history for a specific user.

**Response:**
```json
{
  "message": "History cleared for user user123",
  "user_id": "user123"
}
```

### 5. Health Check
```
GET /health
```

Check API health status.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-23T18:00:00.000000",
  "active_users": 5
}
```

## Usage Examples

### Using cURL

**Send a message:**
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user123",
    "message": "What are the fundamental rights in Pakistan?",
    "model": "llama3.2:latest"
  }'
```

**Get history:**
```bash
curl -X GET "http://localhost:8000/history/user123"
```

**Clear history:**
```bash
curl -X DELETE "http://localhost:8000/history/user123"
```

### Using Python

```python
import requests

# Send a message
response = requests.post(
    "http://localhost:8000/chat",
    json={
        "user_id": "user123",
        "message": "What are the fundamental rights in Pakistan?",
        "model": "llama3.2:latest"
    }
)
print(response.json())

# Get history
history = requests.get("http://localhost:8000/history/user123")
print(history.json())
```

## Architecture

The application consists of:

1. **FastAPI Application**: Handles HTTP requests and responses
2. **Message History Storage**: In-memory dictionary storing conversations per user
3. **OpenWeb UI Client**: Async HTTP client for querying the LLM
4. **Pydantic Models**: Data validation and serialization

```
User → FastAPI → OpenWeb UI API → LLM
         ↓
    History Storage
```

## Development

### Running the Example Script

To see the API in action:

```bash
# Make sure the API is running first
python main.py

# In another terminal, run the example
python example_usage.py
```

### Project Structure

```
LawGPT/
├── main.py              # FastAPI application
├── example_usage.py     # Example usage script
├── start.sh            # Startup script (Linux/Mac)
├── requirements.txt     # Python dependencies
├── Dockerfile          # Docker configuration
├── docker-compose.yml  # Docker Compose configuration
├── .env.example         # Example environment configuration
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## License

See the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
