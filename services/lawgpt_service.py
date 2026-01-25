"""
Service for interacting with the external LawGPT API.
"""
import os
import httpx
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class LawGPTAPIService:
    """Handles communication with the external LawGPT API."""
    
    def __init__(self):
        """Initialize API service with configuration from environment."""
        self.api_url = os.getenv(
            "API_URL",
            "https://lawgptbysamir.thedevrelay.com/api/chat/completions"
        )
        self.auth_token = os.getenv("AUTH_TOKEN")
        self.model_name = os.getenv("MODEL_NAME", "gpt-4.1-mini")
        self.collection_id = os.getenv(
            "COLLECTION_ID",
            "f82a5604-fe7a-4bc4-8ef4-9ec735698da0"
        )
        self.collection_name = os.getenv(
            "COLLECTION_NAME",
            "Constitution of Pakistan"
        )
        self.timeout = 60.0
    
    def _prepare_payload(self, user_message: str) -> dict:
        """
        Prepare the API request payload.
        
        Args:
            user_message: Message from the user
            
        Returns:
            dict: API request payload
        """
        return {
            "model": self.model_name,
            "messages": [
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            "files": [
                {
                    "type": "collection",
                    "id": self.collection_id,
                    "name": self.collection_name
                }
            ],
            "stream": False
        }
    
    def _prepare_headers(self) -> dict:
        """
        Prepare API request headers.
        
        Returns:
            dict: Request headers
        """
        return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.auth_token}"
        }
    
    def _extract_response(self, response_data: dict) -> str:
        """
        Extract bot response from API response.
        
        Args:
            response_data: Raw API response
            
        Returns:
            str: Extracted bot response or fallback message
        """
        if "choices" in response_data and len(response_data["choices"]) > 0:
            choice = response_data["choices"][0]
            if "message" in choice and "content" in choice["message"]:
                return choice["message"]["content"]
        
        return "I apologize, but I couldn't process your request at the moment. Please try again."
    
    async def get_chat_completion(self, user_message: str) -> str:
        """
        Send a message to the LawGPT API and get a response.
        
        Args:
            user_message: Message from the user
            
        Returns:
            str: Bot response or error message
        """
        payload = self._prepare_payload(user_message)
        headers = self._prepare_headers()
        
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    self.api_url,
                    json=payload,
                    headers=headers
                )
                response.raise_for_status()
                
                response_data = response.json()
                return self._extract_response(response_data)
                
        except httpx.HTTPStatusError as e:
            return f"Error communicating with Law Bot service: {e.response.status_code}"
        except httpx.RequestError:
            return "Error: Unable to connect to Law Bot service. Please try again later."
        except Exception as e:
            return f"An unexpected error occurred: {str(e)}"
