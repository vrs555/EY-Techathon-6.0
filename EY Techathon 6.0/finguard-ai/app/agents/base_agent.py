from abc import ABC, abstractmethod
from typing import Tuple, Optional
from app.models.customer import CustomerData, ConversationState
from app.services.gemini_service import GeminiService


class BaseAgent(ABC):
    """Base class for all agents."""
    
    def __init__(self):
        self.gemini = GeminiService()
        self.name = "BaseAgent"
    
    @abstractmethod
    async def process(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        """
        Process the message and return updated customer, response, and next state.
        """
        pass
    
    def get_response_template(self, key: str) -> str:
        """Get a response template by key."""
        from app.prompts.templates import PromptTemplates
        templates = PromptTemplates.CONVERSATION_RESPONSES.get(key, [])
        if templates:
            return templates[0]
        return ""