"""
Main FastAPI application entry point.
"""
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
import uvicorn

from config import config
from routes import chat_router, session_router, frontend_router

# Initialize FastAPI app
app = FastAPI(
    title="LawGPT API",
    description="A FastAPI application for legal queries with Dota 2 themed UI",
    version="1.0.0"
)

# Add session middleware
app.add_middleware(
    SessionMiddleware,
    secret_key=config.SESSION_SECRET_KEY
)

# Mount static files
app.mount("/static", StaticFiles(directory=str(config.STATIC_DIR)), name="static")

# Include routers
app.include_router(frontend_router)
app.include_router(chat_router)
app.include_router(session_router)


def main():
    """Run the application."""
    uvicorn.run(
        "main:app",
        host=config.HOST,
        port=config.PORT,
        reload=config.RELOAD
    )


if __name__ == "__main__":
    main()
