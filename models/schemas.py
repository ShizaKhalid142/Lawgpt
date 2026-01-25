"""
Pydantic models for request/response validation.
"""
from typing import List, Dict
from pydantic import BaseModel


class MessageRequest(BaseModel):
    """Request model for sending a message."""
    message: str


class MessageResponse(BaseModel):
    """Response model for message endpoint."""
    user_id: str
    response: str


class ConversationHistory(BaseModel):
    """Response model for conversation history."""
    user_id: str
    history: List[Dict[str, str]]


class ClearSessionResponse(BaseModel):
    """Response model for clearing session."""
    user_id: str
    message: str
