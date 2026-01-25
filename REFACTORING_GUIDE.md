# Code Refactoring Documentation

## Architecture Overview

The application has been refactored from a monolithic `main.py` file into a clean, modular architecture following the MVC (Model-View-Controller) pattern with an additional Services layer.

## New Project Structure

```
LawGPT/
├── main.py                      # Application entry point & route definitions
├── config.py                    # Centralized configuration
├── cached_data.py              # In-memory data store
├── models/
│   ├── __init__.py
│   └── schemas.py              # Pydantic models for request/response
├── services/
│   ├── __init__.py
│   ├── session_service.py      # Session & history management
│   └── lawgpt_service.py       # External API communication
├── controllers/
│   ├── __init__.py
│   ├── chat_controller.py      # Chat business logic
│   └── session_controller.py   # Session business logic
└── static/
    └── index.html              # Frontend UI
```

## Layer Responsibilities

### 1. Models Layer (`models/`)

**Purpose**: Define data structures for request/response validation

**Files**:
- `schemas.py`: Contains all Pydantic models

**Classes**:
- `MessageRequest`: Validates incoming chat messages
- `MessageResponse`: Structures chat response
- `ConversationHistory`: Structures history response
- `ClearSessionResponse`: Structures session clear response

**Why**: 
- Centralizes data validation
- Type safety across the application
- Easy to modify data structures
- Self-documenting API contracts

---

### 2. Services Layer (`services/`)

**Purpose**: Handle business logic and external interactions

**Files**:

#### `session_service.py`
- **Class**: `SessionService`
- **Responsibilities**:
  - User session management
  - UUID generation
  - Conversation history CRUD operations
  - Data store interactions

**Methods**:
- `get_or_create_user_id()`: Creates/retrieves user UUID
- `get_conversation_history()`: Fetches user's chat history
- `add_to_conversation_history()`: Stores Q&A pairs (max 5)
- `clear_user_session()`: Clears session and creates new UUID

#### `lawgpt_service.py`
- **Class**: `LawGPTAPIService`
- **Responsibilities**:
  - External API communication
  - Request/response formatting
  - Error handling for API calls
  - Configuration management

**Methods**:
- `get_chat_completion()`: Main method to get AI response
- `_prepare_payload()`: Formats API request
- `_prepare_headers()`: Sets authentication headers
- `_extract_response()`: Parses API response

**Why**:
- Separates business logic from HTTP layer
- Reusable across different endpoints
- Easy to test independently
- Single Responsibility Principle

---

### 3. Controllers Layer (`controllers/`)

**Purpose**: Orchestrate services to fulfill requests

**Files**:

#### `chat_controller.py`
- **Class**: `ChatController`
- **Dependencies**: `SessionService`, `LawGPTAPIService`
- **Endpoints Served**: 
  - `POST /api/message`
  - `GET /api/history`

**Methods**:
- `send_message()`: Orchestrates message sending flow
- `get_history()`: Retrieves conversation history

**Flow**:
1. Get/create user ID (SessionService)
2. Call external API (LawGPTAPIService)
3. Store conversation (SessionService)
4. Return response

#### `session_controller.py`
- **Class**: `SessionController`
- **Dependencies**: `SessionService`
- **Endpoints Served**: 
  - `POST /api/clear-session`

**Methods**:
- `clear_session()`: Clears user session

**Why**:
- Thin layer between routes and services
- Coordinates multiple services
- Keeps route handlers clean
- Easy to add middleware logic

---

### 4. Configuration (`config.py`)

**Purpose**: Centralize all application configuration

**Class**: `Config`

**Configuration Groups**:
- **Paths**: `PROJECT_ROOT`, `STATIC_DIR`
- **Server**: `HOST`, `PORT`, `RELOAD`
- **Session**: `SESSION_SECRET_KEY`
- **API**: `API_URL`, `AUTH_TOKEN`, `MODEL_NAME`, etc.
- **App Settings**: `MAX_CONVERSATION_HISTORY`

**Why**:
- Single source of truth for config
- Easy to modify settings
- Environment-based configuration
- Separates config from code

---

### 5. Main Application (`main.py`)

**Purpose**: Application entry point and route definitions

**Responsibilities**:
- FastAPI app initialization
- Middleware setup
- Route definitions (thin wrappers)
- Static file serving
- Application startup

**Routes**:
- `GET /`: Serve HTML frontend
- `POST /api/message`: Send message to chatbot
- `GET /api/history`: Get conversation history
- `POST /api/clear-session`: Clear user session

**Why**:
- Clean, readable route definitions
- Easy to understand API structure
- Minimal business logic
- Clear separation of concerns

---

## Benefits of This Architecture

### 1. **Maintainability**
- Each file has a single, clear purpose
- Easy to locate and modify code
- Changes are isolated to specific layers

### 2. **Testability**
- Services can be tested independently
- Mock dependencies easily
- Unit test each layer separately

### 3. **Scalability**
- Easy to add new endpoints
- Add new services without affecting existing code
- Can split into microservices later

### 4. **Readability**
- Clear file organization
- Self-documenting structure
- Logical code flow

### 5. **Reusability**
- Services can be used by multiple controllers
- Models shared across endpoints
- DRY (Don't Repeat Yourself) principle

---

## Data Flow Example

### User Sends Message:

```
1. Frontend → POST /api/message
2. main.py → chat_controller.send_message()
3. ChatController:
   a. SessionService.get_or_create_user_id() → Gets UUID
   b. LawGPTAPIService.get_chat_completion() → Calls external API
   c. SessionService.add_to_conversation_history() → Stores Q&A
4. Response → Frontend
```

### User Clears Session:

```
1. Frontend → POST /api/clear-session
2. main.py → session_controller.clear_session()
3. SessionController:
   a. SessionService.clear_user_session() → Clears session & data
4. Response → Frontend with new UUID
```

---

## Migration Guide

### Old Code (main.py - 190 lines)
```python
# Everything in one file:
# - Models
# - Business logic
# - API calls
# - Session management
# - Route handlers
```

### New Code (Modular)
```python
# Separated into:
# - models/schemas.py (50 lines)
# - services/session_service.py (90 lines)
# - services/lawgpt_service.py (120 lines)
# - controllers/chat_controller.py (60 lines)
# - controllers/session_controller.py (35 lines)
# - config.py (50 lines)
# - main.py (120 lines) - Clean & readable
```

---

## Testing Strategy

### Unit Tests
- Test each service method independently
- Mock external dependencies
- Test model validation

### Integration Tests
- Test controller orchestration
- Test with real services
- Test API endpoints

### Example Test Structure
```python
tests/
├── test_models.py
├── test_session_service.py
├── test_lawgpt_service.py
├── test_chat_controller.py
├── test_session_controller.py
└── test_api.py
```

---

## Future Enhancements

### Easy to Add:
1. **Database Layer**: Add `repositories/` for DB access
2. **Caching**: Add Redis service in `services/`
3. **Authentication**: Add `auth_service.py`
4. **Logging**: Add centralized logger in `utils/`
5. **Rate Limiting**: Add middleware
6. **WebSocket Support**: Add in controllers
7. **Background Tasks**: Add task queue service

---

## Key Takeaways

✅ **Before**: One 190-line file with mixed concerns
✅ **After**: Modular architecture with clear separation

✅ **Before**: Hard to test, hard to maintain
✅ **After**: Easy to test, easy to extend

✅ **Before**: Tightly coupled code
✅ **After**: Loosely coupled, dependency injection ready

✅ **Result**: Production-ready, scalable architecture
