"""
Controller for session management endpoints.
"""
from fastapi import Request
from models.schemas import ClearSessionResponse
from services.session_service import SessionService


class SessionController:
    """Handles session-related business logic."""
    
    def __init__(self):
        """Initialize controller with required services."""
        self.session_service = SessionService()
    
    def clear_session(self, request: Request) -> ClearSessionResponse:
        """
        Clear the current session and create a new user ID.
        
        Args:
            request: FastAPI request object
            
        Returns:
            ClearSessionResponse with new user_id and message
        """
        new_user_id = self.session_service.clear_user_session(request)
        
        return ClearSessionResponse(
            user_id=new_user_id,
            message="Session cleared"
        )
