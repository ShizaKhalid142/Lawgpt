"""
Session management API routes.
"""
from fastapi import APIRouter, Request
from models.schemas import ClearSessionResponse
from controllers.session_controller import SessionController

# Create router
router = APIRouter(prefix="/api", tags=["Session"])

# Initialize controller
session_controller = SessionController()


@router.post(
    "/clear-session",
    response_model=ClearSessionResponse,
    summary="Clear user session"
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
