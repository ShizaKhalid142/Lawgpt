"""
Routes package initialization.
Exports all route routers for easy inclusion in main app.
"""
from .chat_routes import router as chat_router
from .session_routes import router as session_router
from .frontend_routes import router as frontend_router

__all__ = [
    "chat_router",
    "session_router",
    "frontend_router"
]
