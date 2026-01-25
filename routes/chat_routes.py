"""
Chat-related API routes.
"""
from fastapi import APIRouter, Request
from models.schemas import MessageRequest, MessageResponse, ConversationHistory
from controllers.chat_controller import ChatController

# Create router
router = APIRouter(prefix="/api", tags=["Chat"])

# Initialize controller
chat_controller = ChatController()


@router.post(
    "/message",
    response_model=MessageResponse,
    status_code=201,
    summary="Send a message to the chatbot"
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


@router.get(
    "/history",
    response_model=ConversationHistory,
    summary="Get conversation history"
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
