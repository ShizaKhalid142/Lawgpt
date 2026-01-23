"""
LawGPT FastAPI Application
A REST API that receives messages from users, queries OpenWeb UI API for LLM responses,
and maintains conversation history.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Dict, Optional
import httpx
import os
from datetime import datetime, timezone
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
OPENWEB_UI_BASE_URL = os.getenv("OPENWEB_UI_BASE_URL", "http://localhost:8080")
OPENWEB_UI_API_KEY = os.getenv("OPENWEB_UI_API_KEY", "")

# Initialize FastAPI app
app = FastAPI(
    title="LawGPT API",
    description="A REST API for querying law-related knowledge base using OpenWeb UI",
    version="1.0.0"
)

# Add CORS middleware
# NOTE: In production, restrict allow_origins to specific domains
# and set allow_credentials=False when using wildcard origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for conversation history
# Structure: {user_id: [messages]}
# NOTE: This is suitable for development and small-scale use.
# For production, consider using a persistent storage backend (Redis, PostgreSQL, etc.)
# with proper TTL and cleanup mechanisms to prevent memory leaks.
conversation_history: Dict[str, List[Dict]] = {}


# Pydantic models
class Message(BaseModel):
    """Model for a single message"""
    role: str = Field(..., description="Role of the message sender (user/assistant)")
    content: str = Field(..., description="Content of the message")
    timestamp: Optional[str] = Field(default=None, description="Timestamp of the message")


class ChatRequest(BaseModel):
    """Model for chat request"""
    user_id: str = Field(..., description="Unique identifier for the user")
    message: str = Field(..., description="User's message")
    model: Optional[str] = Field(default="llama3.2:latest", description="Model to use for the query")


class ChatResponse(BaseModel):
    """Model for chat response"""
    user_id: str
    message: str
    response: str
    timestamp: str


class HistoryResponse(BaseModel):
    """Model for history response"""
    user_id: str
    messages: List[Message]
    total_messages: int


# Helper functions
async def query_openweb_ui(messages: List[Dict], model: str = "llama3.2:latest") -> str:
    """
    Query OpenWeb UI API with conversation history
    
    Args:
        messages: List of message dictionaries with role and content
        model: Model name to use for the query
        
    Returns:
        Response string from the LLM
    """
    url = f"{OPENWEB_UI_BASE_URL}/api/chat/completions"
    
    headers = {
        "Content-Type": "application/json",
    }
    
    if OPENWEB_UI_API_KEY:
        headers["Authorization"] = f"Bearer {OPENWEB_UI_API_KEY}"
    
    payload = {
        "model": model,
        "messages": messages,
        "stream": False
    }
    
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
            
            # Extract the assistant's response
            if "choices" in data and len(data["choices"]) > 0:
                choice = data["choices"][0]
                if "message" in choice and "content" in choice["message"]:
                    return choice["message"]["content"]
            raise ValueError("Unexpected response format from OpenWeb UI API")
                
    except httpx.RequestError as e:
        raise HTTPException(
            status_code=503,
            detail=f"Failed to connect to OpenWeb UI API: {str(e)}"
        )
    except httpx.HTTPStatusError as e:
        raise HTTPException(
            status_code=e.response.status_code,
            detail=f"OpenWeb UI API error: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing request: {str(e)}"
        )


def add_to_history(user_id: str, role: str, content: str) -> None:
    """Add a message to user's conversation history"""
    if user_id not in conversation_history:
        conversation_history[user_id] = []
    
    message = {
        "role": role,
        "content": content,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
    conversation_history[user_id].append(message)


def get_user_messages(user_id: str) -> List[Dict]:
    """Get user's conversation history formatted for OpenWeb UI API"""
    if user_id not in conversation_history:
        return []
    
    # Return messages in the format expected by OpenWeb UI (role, content only)
    return [
        {"role": msg["role"], "content": msg["content"]}
        for msg in conversation_history[user_id]
    ]


# API Endpoints
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "name": "LawGPT API",
        "description": "A REST API for querying law-related knowledge base",
        "version": "1.0.0",
        "endpoints": {
            "POST /chat": "Send a message and get a response",
            "GET /history/{user_id}": "Get conversation history for a user",
            "DELETE /history/{user_id}": "Clear conversation history for a user",
            "GET /health": "Health check endpoint"
        }
    }


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a message and receive a response from the LLM
    
    - Maintains conversation history per user
    - Queries OpenWeb UI API with full conversation context
    - Returns the LLM's response
    """
    # Add user message to history
    add_to_history(request.user_id, "user", request.message)
    
    # Get full conversation history for context
    messages = get_user_messages(request.user_id)
    
    # Query OpenWeb UI API
    assistant_response = await query_openweb_ui(messages, request.model)
    
    # Add assistant response to history
    add_to_history(request.user_id, "assistant", assistant_response)
    
    # Return response
    return ChatResponse(
        user_id=request.user_id,
        message=request.message,
        response=assistant_response,
        timestamp=datetime.now(timezone.utc).isoformat()
    )


@app.get("/history/{user_id}", response_model=HistoryResponse)
async def get_history(user_id: str):
    """
    Retrieve conversation history for a specific user
    """
    if user_id not in conversation_history:
        return HistoryResponse(
            user_id=user_id,
            messages=[],
            total_messages=0
        )
    
    messages = [
        Message(**msg) for msg in conversation_history[user_id]
    ]
    
    return HistoryResponse(
        user_id=user_id,
        messages=messages,
        total_messages=len(messages)
    )


@app.delete("/history/{user_id}")
async def clear_history(user_id: str):
    """
    Clear conversation history for a specific user
    """
    if user_id in conversation_history:
        del conversation_history[user_id]
        return {
            "message": f"History cleared for user {user_id}",
            "user_id": user_id
        }
    else:
        raise HTTPException(
            status_code=404,
            detail=f"No history found for user {user_id}"
        )


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "active_users": len(conversation_history)
    }


if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", "8000"))
    
    uvicorn.run(app, host=host, port=port)
