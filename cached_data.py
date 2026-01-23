"""
Centralized data store for conversation history.
This module stores chat history for all users in memory.
"""
from typing import Dict, List

# Dictionary to store conversation history for each user
# Key: user_id (UUID string)
# Value: List of conversation dictionaries [{"user": "...", "bot": "..."}]
data_store: Dict[str, List[Dict[str, str]]] = {}
