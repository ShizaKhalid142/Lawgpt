import uuid
from pathlib import Path
from typing import List, Dict
from fastapi import FastAPI, Request, Response, HTTPException
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from starlette.middleware.sessions import SessionMiddleware
import uvicorn

# Get the project root directory (parent of src)
PROJECT_ROOT = Path(__file__).parent
STATIC_DIR = PROJECT_ROOT / "static"

app = FastAPI()

# Add session middleware with a secret key
app.add_middleware(SessionMiddleware, secret_key="your-secret-key-here-change-in-production")

# Mount static files
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


class MessageRequest(BaseModel):
    message: str


class MessageResponse(BaseModel):
    user_id: str
    response: str


class ConversationHistory(BaseModel):
    user_id: str
    history: List[Dict[str, str]]


def get_or_create_user_id(request: Request, response: Response) -> str:
    """Get existing user ID from session or create a new one"""
    user_id = request.session.get("user_id")
    if not user_id:
        user_id = str(uuid.uuid4())
        request.session["user_id"] = user_id
    return user_id


def get_conversation_history(request: Request) -> List[Dict[str, str]]:
    """Get conversation history from session"""
    return request.session.get("conversation_history", [])


def add_to_conversation_history(request: Request, user_message: str, bot_response: str):
    """Add a new message pair to conversation history, keeping only last 5"""
    history = get_conversation_history(request)
    history.append({
        "user": user_message,
        "bot": bot_response
    })
    # Keep only last 5 conversations
    if len(history) > 5:
        history = history[-5:]
    request.session["conversation_history"] = history


@app.get("/")
async def read_root():
    """Serve the main HTML page"""
    html_path = STATIC_DIR / "index.html"
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    return Response(content=html_content, media_type="text/html")


@app.post("/api/message", response_model=MessageResponse, status_code=201)
async def send_message(message_req: MessageRequest, request: Request, response: Response):
    """Accept a user message and return a dummy response"""
    user_id = get_or_create_user_id(request, response)
    
    # Dummy bot response
    bot_response = f"This is a dummy response from Law Bot regarding: '{message_req.message}'"
    
    # Store in conversation history
    add_to_conversation_history(request, message_req.message, bot_response)
    
    return MessageResponse(user_id=user_id, response=bot_response)


@app.get("/api/history", response_model=ConversationHistory)
async def get_history(request: Request, response: Response):
    """Get conversation history for the current user"""
    user_id = get_or_create_user_id(request, response)
    history = get_conversation_history(request)
    
    return ConversationHistory(user_id=user_id, history=history)


@app.post("/api/clear-session")
async def clear_session(request: Request):
    """Clear the current session and create a new user ID"""
    request.session.clear()
    new_user_id = str(uuid.uuid4())
    request.session["user_id"] = new_user_id
    return {"user_id": new_user_id, "message": "Session cleared"}


def main():
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    main()
