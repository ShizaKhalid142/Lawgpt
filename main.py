import uuid
import os
from pathlib import Path
from typing import List, Dict, Optional
from fastapi import FastAPI, Request, Response, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from starlette.middleware.sessions import SessionMiddleware
import uvicorn
import httpx
from dotenv import load_dotenv
from cached_data import data_store

# Load environment variables
load_dotenv()

# Get the project root directory (parent of src)
PROJECT_ROOT = Path(__file__).parent
STATIC_DIR = PROJECT_ROOT / "static"

# API Configuration
API_URL = os.getenv("API_URL", "https://lawgptbysamir.thedevrelay.com/api/chat/completions")
AUTH_TOKEN = os.getenv("AUTH_TOKEN")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4.1-mini")
COLLECTION_ID = os.getenv("COLLECTION_ID", "f82a5604-fe7a-4bc4-8ef4-9ec735698da0")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "Constitution of Pakistan")

app = FastAPI()

# Add session middleware with a secret key (only for storing user_id)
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


def get_or_create_user_id(request: Request) -> str:
    """Get existing user ID from session or create a new one"""
    user_id = request.session.get("user_id")
    if not user_id:
        user_id = str(uuid.uuid4())
        request.session["user_id"] = user_id
        # Initialize empty conversation history for new user
        data_store[user_id] = []
    return user_id


def get_conversation_history(user_id: str) -> List[Dict[str, str]]:
    """Get conversation history from cached data store"""
    return data_store.get(user_id, [])


def add_to_conversation_history(user_id: str, user_message: str, bot_response: str):
    """Add a new message pair to conversation history, keeping only last 5"""
    if user_id not in data_store:
        data_store[user_id] = []
    
    history = data_store[user_id]
    history.append({
        "user": user_message,
        "bot": bot_response
    })
    # Keep only last 5 conversations
    if len(history) > 5:
        data_store[user_id] = history[-5:]


@app.get("/")
async def read_root():
    """Serve the main HTML page"""
    html_path = STATIC_DIR / "index.html"
    with open(html_path, "r", encoding="utf-8") as f:
        html_content = f.read()
    return Response(content=html_content, media_type="text/html")


@app.post("/api/message", response_model=MessageResponse, status_code=201)
async def send_message(message_req: MessageRequest, request: Request):
    """Accept a user message and send it to the external API for processing"""
    user_id = get_or_create_user_id(request)
    
    # Prepare the request body for the external API
    api_payload = {
        "model": MODEL_NAME,
        "messages": [
            {
                "role": "user",
                "content": message_req.message
            }
        ],
        "files": [
            {
                "type": "collection",
                "id": COLLECTION_ID,
                "name": COLLECTION_NAME
            }
        ],
        "stream": False
    }
    
    # Prepare headers
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {AUTH_TOKEN}"
    }
    
    try:
        # Make the API call to the external service
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(API_URL, json=api_payload, headers=headers)
            response.raise_for_status()
            
            # Parse the response
            response_data = response.json()
            
            # Extract the bot response from the API response
            bot_response = ""
            if "choices" in response_data and len(response_data["choices"]) > 0:
                choice = response_data["choices"][0]
                if "message" in choice and "content" in choice["message"]:
                    bot_response = choice["message"]["content"]
            
            # Fallback if response structure is different
            if not bot_response:
                bot_response = "I apologize, but I couldn't process your request at the moment. Please try again."
            
    except httpx.HTTPStatusError as e:
        # Handle HTTP errors
        bot_response = f"Error communicating with Law Bot service: {e.response.status_code}"
    except httpx.RequestError as e:
        # Handle connection errors
        bot_response = "Error: Unable to connect to Law Bot service. Please try again later."
    except Exception as e:
        # Handle any other errors
        bot_response = f"An unexpected error occurred: {str(e)}"
    
    # Store in conversation history
    add_to_conversation_history(user_id, message_req.message, bot_response)
    
    return MessageResponse(user_id=user_id, response=bot_response)


@app.get("/api/history", response_model=ConversationHistory)
async def get_history(request: Request):
    """Get conversation history for the current user"""
    user_id = get_or_create_user_id(request)
    history = get_conversation_history(user_id)
    
    return ConversationHistory(user_id=user_id, history=history)


@app.post("/api/clear-session")
async def clear_session(request: Request):
    """Clear the current session and create a new user ID"""
    old_user_id = request.session.get("user_id")
    
    # Clear old user's data from store if exists
    if old_user_id and old_user_id in data_store:
        del data_store[old_user_id]
    
    # Clear session and create new user
    request.session.clear()
    new_user_id = str(uuid.uuid4())
    request.session["user_id"] = new_user_id
    data_store[new_user_id] = []
    
    return {"user_id": new_user_id, "message": "Session cleared"}


def main():
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    main()
