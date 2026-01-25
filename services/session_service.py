"""
Service for managing user sessions and conversation history.
"""
import uuid
from typing import List, Dict, Optional
from fastapi import Request
from cached_data import data_store


class SessionService:
    """Handles user session management and conversation history."""
    
    @staticmethod
    def get_or_create_user_id(request: Request) -> str:
        """
        Get existing user ID from session or create a new one.
        
        Args:
            request: FastAPI request object
            
        Returns:
            str: User UUID
        """
        user_id = request.session.get("user_id")
        if not user_id:
            user_id = str(uuid.uuid4())
            request.session["user_id"] = user_id
            # Initialize empty conversation history for new user
            data_store[user_id] = []
        return user_id
    
    @staticmethod
    def get_conversation_history(user_id: str) -> List[Dict[str, str]]:
        """
        Get conversation history from cached data store.
        
        Args:
            user_id: User UUID
            
        Returns:
            List of conversation dictionaries
        """
        return data_store.get(user_id, [])
    
    @staticmethod
    def add_to_conversation_history(
        user_id: str,
        user_message: str,
        bot_response: str
    ) -> None:
        """
        Add a new message pair to conversation history, keeping only last 5.
        
        Args:
            user_id: User UUID
            user_message: Message from user
            bot_response: Response from bot
        """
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
    
    @staticmethod
    def clear_user_session(request: Request) -> str:
        """
        Clear the current session and create a new user ID.
        
        Args:
            request: FastAPI request object
            
        Returns:
            str: New user UUID
        """
        old_user_id = request.session.get("user_id")
        
        # Clear old user's data from store if exists
        if old_user_id and old_user_id in data_store:
            del data_store[old_user_id]
        
        # Clear session and create new user
        request.session.clear()
        new_user_id = str(uuid.uuid4())
        request.session["user_id"] = new_user_id
        data_store[new_user_id] = []
        
        return new_user_id
