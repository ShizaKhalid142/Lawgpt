"""
Main FastAPI application entry point.
"""
from pathlib import Path
from fastapi import FastAPI, Request
from fastapi.responses import Response
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
import uvicorn

from config import config
from models.schemas import (
    MessageRequest,
    MessageResponse,
    ConversationHistory,
    ClearSessionResponse
)
from controllers.chat_controller import ChatController
from controllers.session_controller import SessionController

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

# Initialize controllers
chat_controller = ChatController()
session_controller = SessionController()


@app.get("/", tags=["Frontend"])
async def read_root():
    """Serve the main HTML page."""
    html_path = config.STATIC_DIR / "index.html"
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    return Response(content=html_content, media_type="text/html")


@app.post(
    "/api/message",
    response_model=MessageResponse,
    status_code=201,
    tags=["Chat"]
)
async def send_message(message_req: MessageRequest, request: Request):
    """
    Accept a user message and send it to the external API for processing.
    
    Args:
        message_req: Message request containing user message
        request: FastAPI request object
        
    Returns:
        MessageResponse with user_id and bot response
    """
    return await chat_controller.send_message(message_req, request)


@app.get(
    "/api/history",
    response_model=ConversationHistory,
    tags=["Chat"]
)
async def get_history(request: Request):
    """
    Get conversation history for the current user.
    
    Args:
        request: FastAPI request object
        
    Returns:
        ConversationHistory with user_id and conversation list
    """
    return chat_controller.get_history(request)


@app.post(
    "/api/clear-session",
    response_model=ClearSessionResponse,
    tags=["Session"]
)
async def clear_session(request: Request):
    """
    Clear the current session and create a new user ID.
    
    Args:
        request: FastAPI request object
        
    Returns:
        ClearSessionResponse with new user_id and message
    """
    return session_controller.clear_session(request)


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
