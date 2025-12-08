"""
Chatbot integration with Groq API.
Handles conversation with AI model using conversation history.
"""

from groq import Groq
from typing import List, Dict
from config import Config


class ChatbotService:
    """Service for interacting with Groq AI API."""
    
    def __init__(self):
        """Initialize Groq client with API key from config."""
        self.client = Groq(api_key=Config.GROQ_API_KEY)
        self.model = Config.GROQ_MODEL
        
        # System prompt to set chatbot behavior
        self.system_prompt = {
            "role": "system",
            "content": "Eres un asistente virtual amigable y útil. Responde de manera clara, concisa y educada en español."
        }
    
    def get_response(self, conversation_history: List[Dict[str, str]]) -> str:
        """
        Get AI response based on conversation history.
        
        Args:
            conversation_history: List of messages with 'role' and 'content' keys
        
        Returns:
            AI response as string
        """
        try:
            # Prepare messages with system prompt
            messages = [self.system_prompt] + conversation_history
            
            # Call Groq API
            chat_completion = self.client.chat.completions.create(
                messages=messages,
                model=self.model,
                temperature=0.7,
                max_tokens=1024,
            )
            
            # Extract response
            response = chat_completion.choices[0].message.content
            return response
        
        except Exception as e:
            error_msg = f"Error al obtener respuesta: {str(e)}"
            print(f"✗ {error_msg}")
            return f"❌ {error_msg}"
    
    def test_connection(self) -> bool:
        """Test connection to Groq API."""
        try:
            response = self.get_response([
                {"role": "user", "content": "Hola"}
            ])
            return not response.startswith("❌")
        except:
            return False
