"""
Controller for chat-related endpoints.
"""
from fastapi import Request
from models.schemas import MessageRequest, MessageResponse, ConversationHistory
from services.session_service import SessionService
from services.lawgpt_service import LawGPTAPIService


class ChatController:
    """Handles chat-related business logic."""
    
    def __init__(self):
        """Initialize controller with required services."""
        self.session_service = SessionService()
        self.lawgpt_service = LawGPTAPIService()
    
    async def send_message(
        self,
        message_req: MessageRequest,
        request: Request
    ) -> MessageResponse:
        """
        Process a user message and return a bot response.
        
        Args:
            message_req: Message request containing user message
            request: FastAPI request object
            
        Returns:
            MessageResponse with user_id and bot response
        """
        # Get or create user ID
        user_id = self.session_service.get_or_create_user_id(request)
        
        # Get bot response from external API
        bot_response = await self.lawgpt_service.get_chat_completion(
            message_req.message
        )
        
        # Store in conversation history
        self.session_service.add_to_conversation_history(
            user_id,
            message_req.message,
            bot_response
        )
        
        return MessageResponse(user_id=user_id, response=bot_response)
    
    def get_history(self, request: Request) -> ConversationHistory:
        """
        Get conversation history for the current user.
        
        Args:
            request: FastAPI request object
            
        Returns:
            ConversationHistory with user_id and conversation list
        """
        user_id = self.session_service.get_or_create_user_id(request)
        history = self.session_service.get_conversation_history(user_id)
        
        return ConversationHistory(user_id=user_id, history=history)
