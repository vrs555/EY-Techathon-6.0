import google.generativeai as genai
from app.config import settings
from app.prompts.templates import PromptTemplates
import json


class GeminiService:
    
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
    async def generate_response(self, prompt: str, system_instruction: str = None) -> str:
        """Generate response using Gemini."""
        try:
            full_prompt = ""
            if system_instruction:
                full_prompt = f"{system_instruction}\n\n{prompt}"
            else:
                full_prompt = f"{PromptTemplates.SYSTEM_PROMPT}\n\n{prompt}"
            
            response = self.model.generate_content(full_prompt)
            return response.text.strip()
        except Exception as e:
            print(f"Gemini API error: {e}")
            return None

    async def extract_json_response(self, prompt: str) -> dict:
        """Generate and parse JSON response from Gemini."""
        try:
            response = await self.generate_response(prompt)
            if response:
                response = response.replace('```json', '').replace('```', '').strip()
                return json.loads(response)
        except json.JSONDecodeError as e:
            print(f"JSON parse error: {e}")
        except Exception as e:
            print(f"Gemini extraction error: {e}")
        return {}

    async def enhance_message(self, base_message: str, context: dict = None) -> str:
        """Enhance a base message with natural language."""
        prompt = f"""Enhance this message to be more natural and conversational for WhatsApp.
Keep it brief (max 3 sentences). Maintain professional BFSI tone.

Original: {base_message}
Context: {context or 'General conversation'}

Output only the enhanced message, nothing else."""
        
        enhanced = await self.generate_response(prompt)
        return enhanced if enhanced else base_message

    async def analyze_intent(self, message: str) -> dict:
        """Analyze user message intent."""
        prompt = f"""Analyze this message and determine the user's intent.

Message: "{message}"

Classify into one of these intents:
- greeting: Hi, hello, start, etc.
- loan_inquiry: Asking about loans
- providing_info: Providing requested information
- question: Asking a question
- confirmation: Yes, okay, sure, etc.
- rejection: No, cancel, stop, etc.
- restart: Want to start over
- unclear: Cannot determine

Respond in JSON: {{"intent": "intent_name", "confidence": 0.0-1.0}}"""
        
        result = await self.extract_json_response(prompt)
        return result if result else {"intent": "unclear", "confidence": 0.5}