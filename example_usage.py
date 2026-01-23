"""
Example usage of LawGPT API

This script demonstrates how to interact with the LawGPT API endpoints.
"""

import requests
import json
from typing import Dict, Any

# API Configuration
BASE_URL = "http://localhost:8000"


def send_message(user_id: str, message: str, model: str = "llama3.2:latest") -> Dict[str, Any]:
    """
    Send a message to the chat endpoint and get a response.
    
    Args:
        user_id: Unique identifier for the user
        message: The message to send
        model: The model to use (default: llama3.2:latest)
    
    Returns:
        Response dictionary with user_id, message, response, and timestamp
    """
    url = f"{BASE_URL}/chat"
    payload = {
        "user_id": user_id,
        "message": message,
        "model": model
    }
    
    response = requests.post(url, json=payload)
    response.raise_for_status()
    return response.json()


def get_history(user_id: str) -> Dict[str, Any]:
    """
    Get conversation history for a user.
    
    Args:
        user_id: Unique identifier for the user
    
    Returns:
        Dictionary with user_id, messages list, and total_messages count
    """
    url = f"{BASE_URL}/history/{user_id}"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


def clear_history(user_id: str) -> Dict[str, Any]:
    """
    Clear conversation history for a user.
    
    Args:
        user_id: Unique identifier for the user
    
    Returns:
        Confirmation message dictionary
    """
    url = f"{BASE_URL}/history/{user_id}"
    response = requests.delete(url)
    response.raise_for_status()
    return response.json()


def main():
    """Example usage of the API"""
    user_id = "example_user_001"
    
    print("=" * 70)
    print("LawGPT API Example Usage")
    print("=" * 70)
    print()
    
    # Example 1: Send a message
    print("1. Sending a message...")
    try:
        result = send_message(
            user_id=user_id,
            message="What are the fundamental rights in Pakistan Constitution?"
        )
        print(f"✓ Message sent successfully!")
        print(f"  Response: {result['response'][:100]}...")
        print()
    except requests.exceptions.RequestException as e:
        print(f"✗ Error: {e}")
        print()
    
    # Example 2: Send a follow-up message
    print("2. Sending a follow-up message...")
    try:
        result = send_message(
            user_id=user_id,
            message="Can you explain more about the right to freedom?"
        )
        print(f"✓ Follow-up sent successfully!")
        print(f"  Response: {result['response'][:100]}...")
        print()
    except requests.exceptions.RequestException as e:
        print(f"✗ Error: {e}")
        print()
    
    # Example 3: Get conversation history
    print("3. Getting conversation history...")
    try:
        history = get_history(user_id)
        print(f"✓ Retrieved {history['total_messages']} messages")
        print("  Conversation:")
        for msg in history['messages']:
            role = msg['role'].upper()
            content = msg['content'][:60]
            print(f"  [{role}] {content}...")
        print()
    except requests.exceptions.RequestException as e:
        print(f"✗ Error: {e}")
        print()
    
    # Example 4: Clear history
    print("4. Clearing conversation history...")
    try:
        result = clear_history(user_id)
        print(f"✓ {result['message']}")
        print()
    except requests.exceptions.RequestException as e:
        print(f"✗ Error: {e}")
        print()
    
    # Example 5: Verify history is cleared
    print("5. Verifying history is cleared...")
    try:
        history = get_history(user_id)
        print(f"✓ History now has {history['total_messages']} messages")
        print()
    except requests.exceptions.RequestException as e:
        print(f"✗ Error: {e}")
        print()
    
    print("=" * 70)
    print("Example completed!")
    print("=" * 70)


if __name__ == "__main__":
    # Check if API is running
    try:
        response = requests.get(f"{BASE_URL}/health")
        response.raise_for_status()
        print("API is running ✓\n")
        main()
    except requests.exceptions.RequestException:
        print("Error: API is not running!")
        print("Please start the API server first:")
        print("  python main.py")
        print("or")
        print("  uvicorn main:app --host 0.0.0.0 --port 8000")
