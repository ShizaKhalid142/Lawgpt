# LawGPT - Dota 2 Edition

A FastAPI application that serves a legal query chatbot with a Dota 2 themed UI.

## Project Structure

```
LawGPT/
├── main.py                    # Application entry point
├── config.py                  # Centralized configuration
├── cached_data.py            # In-memory data store
├── controllers/              # Business logic orchestration
│   ├── chat_controller.py
│   └── session_controller.py
├── services/                 # External API & business services
│   ├── lawgpt_service.py
│   └── session_service.py
├── models/                   # Data models and schemas
│   └── schemas.py
├── routes/                   # API route definitions
│   ├── chat_routes.py
│   ├── session_routes.py
│   └── frontend_routes.py
├── static/                   # Static assets
│   └── index.html           # Dota 2 themed UI
├── documents/                # Project documentation
│   ├── API_INTEGRATION.md
│   ├── UI_ENHANCEMENTS.md
│   ├── REFACTORING_GUIDE.md
│   └── ROUTES_DOCUMENTATION.md
├── test/                     # Test suite
│   └── test_main.py
├── pyproject.toml           # Project configuration
├── uv.lock                  # Lock file
└── README.md                # This file
```

## Features

- 🎮 **Dota 2 Themed UI**: Beautiful single-page application with Dota 2 aesthetics and neon light animations
- 💬 **Conversation History**: Stores last 5 Q&A pairs per user in cached data store
- 🤖 **LawGPT Integration**: Connects to external LawGPT API for legal query responses
- 📝 **Markdown Support**: Full markdown rendering with syntax highlighting for code blocks
- 🆔 **Anonymous Users**: Each user gets a unique UUID stored in session
- 🔄 **New Chat**: Clear session and start fresh with a new UUID
- 📡 **REST API**: Clean RESTful API with proper status codes and response models
- ⚡ **Real-time Updates**: Loading animations and smooth UI transitions
- 🏗️ **MVC Architecture**: Modular structure with separated concerns (Models, Controllers, Services, Routes)

## Installation

### Prerequisites

- Python 3.8+
- UV package manager (or pip)

### Environment Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd LawGPT
```

2. Create `.env` file (copy from `.env.example`):
```bash
LAWGPT_API_KEY=your_api_key_here
LAWGPT_API_URL=https://lawgptbysamir.thedevrelay.com/api/chat/completions
SESSION_SECRET_KEY=your-secret-key-here
```

3. Install dependencies:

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
python main.py
```

Or using the installed script:

```bash
lawgpt
```

The application will be available at: `http://localhost:8000`

### API Documentation

Once running, visit:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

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
- Conversation history (last 5 Q&A pairs) is stored in cached data store per user ID
- "New Chat" button clears the session and assigns a new UUID

## Architecture

The application follows **MVC (Model-View-Controller)** architecture with clean separation of concerns:

- **Models** (`models/`): Pydantic schemas for request/response validation
- **Controllers** (`controllers/`): Business logic orchestration
- **Services** (`services/`): External API integration and data management
- **Routes** (`routes/`): API endpoint definitions
- **Config** (`config.py`): Centralized configuration management

## Documentation

Comprehensive documentation is available in the `documents/` folder:

- **[API Integration Guide](documents/API_INTEGRATION.md)** - External LawGPT API integration details, request/response formats, and error handling
- **[UI Enhancements](documents/UI_ENHANCEMENTS.md)** - Markdown rendering, syntax highlighting, and neon light animations documentation
- **[Refactoring Guide](documents/REFACTORING_GUIDE.md)** - Complete MVC architecture explanation, design patterns, and code organization
- **[Routes Documentation](documents/ROUTES_DOCUMENTATION.md)** - Detailed routes structure, endpoint specifications, and best practices

## Development

The application uses:
- **FastAPI**: Modern web framework for building APIs
- **Uvicorn**: Lightning-fast ASGI server
- **Starlette Sessions**: Session middleware for user management
- **Pydantic**: Data validation and settings management
- **HTTPX**: Async HTTP client for external API calls
- **Python-dotenv**: Environment variable management

## Future Enhancements

- Add user authentication and authorization
- Implement persistent storage with database (PostgreSQL/MongoDB)
- Add rate limiting and API usage tracking
- Implement caching strategies for frequent queries
- Add more conversation management features
- Implement conversation export functionality
- Add admin dashboard for monitoring
- Enhance error reporting and logging

## License

See [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please read the documentation in the `documents/` folder to understand the architecture before contributing.
