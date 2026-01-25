# Routes Architecture Documentation

## Overview

Routes have been extracted from `main.py` into a dedicated `routes/` folder following REST API best practices and resource-based organization.

## Routes Structure

```
routes/
├── __init__.py              # Exports all routers
├── chat_routes.py           # Chat-related endpoints
├── session_routes.py        # Session management endpoints
└── frontend_routes.py       # Frontend page serving
```

## Route Files

### 1. `chat_routes.py`

**Purpose**: Handle all chat-related API endpoints

**Router Configuration**:
- **Prefix**: `/api`
- **Tag**: `Chat`

**Endpoints**:

#### `POST /api/message`
- **Status**: 201 Created
- **Controller**: `ChatController.send_message()`
- **Purpose**: Send user message to LawGPT API
- **Request**: `MessageRequest`
- **Response**: `MessageResponse`

#### `GET /api/history`
- **Status**: 200 OK
- **Controller**: `ChatController.get_history()`
- **Purpose**: Retrieve conversation history
- **Response**: `ConversationHistory`

---

### 2. `session_routes.py`

**Purpose**: Handle session management endpoints

**Router Configuration**:
- **Prefix**: `/api`
- **Tag**: `Session`

**Endpoints**:

#### `POST /api/clear-session`
- **Status**: 200 OK
- **Controller**: `SessionController.clear_session()`
- **Purpose**: Clear user session and create new UUID
- **Response**: `ClearSessionResponse`

---

### 3. `frontend_routes.py`

**Purpose**: Serve frontend HTML pages

**Router Configuration**:
- **Prefix**: None (root level)
- **Tag**: `Frontend`

**Endpoints**:

#### `GET /`
- **Status**: 200 OK
- **Purpose**: Serve main HTML page (Dota 2 themed UI)
- **Response**: HTML content

---

## Main Application (`main.py`)

### Simplified Structure

```python
from routes import chat_router, session_router, frontend_router

app = FastAPI(...)

# Middleware
app.add_middleware(SessionMiddleware, ...)

# Static files
app.mount("/static", StaticFiles(...))

# Include all routers
app.include_router(frontend_router)
app.include_router(chat_router)
app.include_router(session_router)
```

### Responsibilities

✅ **Application initialization**
✅ **Middleware configuration**
✅ **Static file serving**
✅ **Router registration**
✅ **Application startup**

❌ **Route definitions** (moved to routes/)
❌ **Business logic** (in controllers/)
❌ **External API calls** (in services/)

---

## Benefits of Route Separation

### 1. **Clean Main File**
- `main.py` reduced from 115 lines to 43 lines
- Only handles app setup and configuration
- Easy to understand at a glance

### 2. **Resource-Based Organization**
```
/api/message         → chat_routes.py
/api/history         → chat_routes.py
/api/clear-session   → session_routes.py
/                    → frontend_routes.py
```

### 3. **Scalability**
Easy to add new resource routes:
```python
# routes/admin_routes.py
router = APIRouter(prefix="/api/admin", tags=["Admin"])

@router.get("/users")
async def list_users():
    ...
```

Then in `main.py`:
```python
from routes import admin_router
app.include_router(admin_router)
```

### 4. **Modularity**
- Each route file is independent
- Can be tested separately
- Can be versioned independently

### 5. **Team Collaboration**
- Different developers can work on different route files
- Reduced merge conflicts
- Clear ownership of endpoints

### 6. **API Versioning**
Easy to add API versions:
```python
# routes/v1/chat_routes.py
router = APIRouter(prefix="/api/v1", tags=["Chat V1"])

# routes/v2/chat_routes.py
router = APIRouter(prefix="/api/v2", tags=["Chat V2"])
```

---

## Router Configuration

### APIRouter Parameters

```python
router = APIRouter(
    prefix="/api",           # URL prefix for all routes
    tags=["Chat"],          # OpenAPI/Swagger grouping
    dependencies=[...],     # Route-level dependencies
    responses={...}         # Common responses
)
```

### Route Decorators

```python
@router.post(
    "/message",                    # Path (combined with prefix)
    response_model=MessageResponse, # Response validation
    status_code=201,               # Success status code
    summary="Send message",        # OpenAPI summary
    description="...",             # OpenAPI description
    response_description="..."     # OpenAPI response desc
)
```

---

## Request Flow

### Example: User sends a message

```
1. Request: POST /api/message
   ↓
2. main.py (FastAPI app)
   ↓
3. Middleware (SessionMiddleware)
   ↓
4. Router (chat_routes.py)
   ↓
5. Endpoint function (send_message)
   ↓
6. Controller (ChatController)
   ↓
7. Services (SessionService, LawGPTAPIService)
   ↓
8. Response: MessageResponse
```

---

## Directory Structure Comparison

### Before (All in main.py)
```
LawGPT/
├── main.py (190 lines)
│   ├── Routes
│   ├── Controllers
│   ├── Services
│   └── Models
└── ...
```

### After (Modular)
```
LawGPT/
├── main.py (43 lines)           # App setup only
├── routes/                       # Route definitions
│   ├── chat_routes.py
│   ├── session_routes.py
│   └── frontend_routes.py
├── controllers/                  # Business logic
├── services/                     # External interactions
├── models/                       # Data structures
└── config.py                     # Configuration
```

---

## Testing Routes

### Example Test Structure

```python
# tests/test_routes/test_chat_routes.py
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_send_message():
    response = client.post(
        "/api/message",
        json={"message": "What is law?"}
    )
    assert response.status_code == 201
    assert "user_id" in response.json()
    assert "response" in response.json()

def test_get_history():
    response = client.get("/api/history")
    assert response.status_code == 200
    assert "history" in response.json()
```

---

## API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI Schema**: `http://localhost:8000/openapi.json`

Routes are automatically grouped by tags:
- 📂 **Frontend** - Homepage routes
- 📂 **Chat** - Chat API routes
- 📂 **Session** - Session management routes

---

## Adding New Routes

### Step 1: Create Route File

```python
# routes/analytics_routes.py
from fastapi import APIRouter
from controllers.analytics_controller import AnalyticsController

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])
analytics_controller = AnalyticsController()

@router.get("/stats")
async def get_stats():
    return analytics_controller.get_stats()
```

### Step 2: Export in `__init__.py`

```python
# routes/__init__.py
from .analytics_routes import router as analytics_router

__all__ = [..., "analytics_router"]
```

### Step 3: Include in Main App

```python
# main.py
from routes import analytics_router

app.include_router(analytics_router)
```

---

## Best Practices

### ✅ Do's
- One resource per route file
- Use meaningful router prefixes
- Group related endpoints together
- Add comprehensive docstrings
- Use appropriate HTTP methods
- Define response models

### ❌ Don'ts
- Don't put business logic in routes
- Don't mix different resources in one file
- Don't forget to export routers in `__init__.py`
- Don't hardcode values (use config)
- Don't skip error handling

---

## Migration Summary

### Files Changed

1. **Created**: `routes/chat_routes.py` (53 lines)
2. **Created**: `routes/session_routes.py` (33 lines)
3. **Created**: `routes/frontend_routes.py` (26 lines)
4. **Created**: `routes/__init__.py` (13 lines)
5. **Modified**: `main.py` (from 115 to 43 lines)

### Lines of Code
- **Before**: 115 lines in `main.py`
- **After**: 43 lines in `main.py` + 125 lines in `routes/`
- **Net Change**: +53 lines (better organization)

### Benefits
- ✅ 62% reduction in `main.py` size
- ✅ Clear separation of concerns
- ✅ Easier to maintain and test
- ✅ Better scalability
- ✅ Improved readability

---

## Conclusion

The routes refactoring provides:
1. **Cleaner main application** - Focus on setup
2. **Resource-based organization** - Logical grouping
3. **Better scalability** - Easy to extend
4. **Improved maintainability** - Isolated changes
5. **Enhanced testability** - Test routes independently

This architecture is production-ready and follows FastAPI best practices! 🚀
