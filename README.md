# LawGPT - Dota 2 Edition

A FastAPI application that serves a legal query chatbot with a Dota 2 themed UI.

## Project Structure

```
LawGPT/
├── src/
│   ├── __init__.py
│   └── main.py          # Main FastAPI application
├── test/
│   ├── __init__.py
│   └── test_main.py     # Test suite
├── static/
│   └── index.html       # Dota 2 themed UI
├── pyproject.toml       # Project configuration
├── uv.lock             # Lock file
└── README.md           # This file
```

## Features

- 🎮 **Dota 2 Themed UI**: Beautiful single-page application with Dota 2 aesthetics
- 💬 **Conversation History**: Stores last 5 Q&A pairs per user in session
- 🆔 **Anonymous Users**: Each user gets a unique UUID stored in session
- 🔄 **New Chat**: Clear session and start fresh with a new UUID
- 📡 **REST API**: POST endpoint for sending messages, GET endpoint for history
- ⚡ **Real-time Updates**: Loading animations and smooth UI transitions

## Installation

Install dependencies:

```bash
uv pip install -e .
```

For development (includes pytest):

```bash
uv pip install -e ".[dev]"
```

## Running the Application

From the project root directory:

```bash
python src/main.py
```

Or using the installed script:

```bash
lawgpt
```

The application will be available at: `http://localhost:8000`

## API Endpoints

### GET `/`
Serves the main HTML interface

### POST `/api/message`
Send a message to the bot
- **Request Body**: `{"message": "your question here"}`
- **Response**: `{"user_id": "uuid", "response": "bot response"}`
- **Status Code**: 201

### GET `/api/history`
Get conversation history for current user
- **Response**: `{"user_id": "uuid", "history": [{"user": "...", "bot": "..."}]}`

### POST `/api/clear-session`
Clear current session and get new UUID
- **Response**: `{"user_id": "new-uuid", "message": "Session cleared"}`

## Running Tests

```bash
pytest test/
```

## Session Management

- User sessions are managed using cookies
- Each unique user gets a UUID stored in the session
- Conversation history (last 5 Q&A pairs) is stored per user
- "New Chat" button clears the session and assigns a new UUID

## Development

The application uses:
- **FastAPI**: Web framework
- **Uvicorn**: ASGI server
- **Starlette Sessions**: Session middleware
- **Pydantic**: Data validation

## Future Enhancements

- Integrate with actual legal AI model
- Add user authentication
- Persistent storage (database)
- More conversation history options
- Advanced search functionality
