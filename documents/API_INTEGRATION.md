# LawGPT - API Integration Summary

## Changes Made

### 1. **Created `cached_data.py`**
- Centralized data store for conversation history
- Stores chat history as a dictionary: `{user_id: [conversation_list]}`
- Replaces session-based storage for better scalability

### 2. **Updated `main.py`**
- Removed unused imports (`HTTPException`, `JSONResponse`)
- Added `httpx` for async HTTP requests
- Added `python-dotenv` for environment variable management
- Integrated with external LawGPT API
- Modified `send_message()` endpoint to:
  - Send user messages to external API
  - Parse OpenWebUI-compatible API responses
  - Handle various error scenarios
  - Store conversations in `data_store` instead of sessions

### 3. **Created `.env` file**
- Stores sensitive configuration (API URL, auth token)
- Contains model and collection configuration
- **Note:** This file is gitignored and should not be committed

### 4. **Created `.env.example`**
- Template for environment variables
- Safe to commit to version control
- Documents required configuration

### 5. **Updated `pyproject.toml`**
- Added `httpx>=0.25.0` dependency
- Added `python-dotenv>=1.0.0` dependency
- Removed unused `requests` dependency

### 6. **Updated `.gitignore`**
- Added `.env` to prevent committing sensitive data

## API Integration Details

### Request Format
```json
{
  "model": "gpt-4.1-mini",
  "messages": [
    {
      "role": "user",
      "content": "User's question here"
    }
  ],
  "files": [
    {
      "type": "collection",
      "id": "f82a5604-fe7a-4bc4-8ef4-9ec735698da0",
      "name": "Constitution of Pakistan"
    }
  ],
  "stream": false
}
```

### Response Format (OpenWebUI Compatible)
```json
{
  "choices": [
    {
      "index": 0,
      "message": {
        "role": "assistant",
        "content": "Bot's response here"
      }
    }
  ]
}
```

### Headers
```python
{
  'Content-Type': 'application/json',
  'Authorization': 'Bearer <AUTH_TOKEN>'
}
```

## Endpoints

### POST `/api/message`
- Accepts user message
- Sends to external LawGPT API
- Returns AI-generated response
- Stores in conversation history (last 5 messages)
- Status: 201 Created

### GET `/api/history`
- Returns conversation history for current user
- Limited to last 5 Q&A pairs

### POST `/api/clear-session`
- Clears user session
- Deletes user's conversation history from data_store
- Creates new UUID for user

### GET `/`
- Serves the Dota 2 themed UI

## Error Handling

The application handles:
- HTTP errors (4xx, 5xx responses)
- Connection errors (network issues)
- Malformed API responses
- General exceptions

Each error type returns a user-friendly message while maintaining the conversation flow.

## Installation

```bash
# Install dependencies
uv pip install -e .

# Create .env file from template
cp .env.example .env

# Edit .env with your actual credentials
# Then run the application
python main.py
```

## Security Notes

- ⚠️ Never commit `.env` file to version control
- ⚠️ Rotate AUTH_TOKEN regularly
- ⚠️ Use environment variables in production
- ⚠️ Consider using a secrets manager for production deployments
