from typing import Tuple, Optional
from app.agents.base_agent import BaseAgent
from app.models.customer import CustomerData, ConversationState
from app.utils.validators import Validators
from app.utils.formatters import Formatters


class SalesAgent(BaseAgent):
    """Handles greeting, loan pitching, and loan requirement collection."""
    
    def __init__(self):
        super().__init__()
        self.name = "SalesAgent"
    
    async def process(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        current_state = customer.current_state
        
        if current_state == ConversationState.START:
            return await self._handle_greeting(customer, message)
        
        elif current_state == ConversationState.GREETING:
            return await self._handle_loan_interest(customer, message)
        
        elif current_state == ConversationState.LOAN_AMOUNT:
            return await self._handle_loan_amount(customer, message)
        
        elif current_state == ConversationState.LOAN_PURPOSE:
            return await self._handle_loan_purpose(customer, message)
        
        return customer, "I'm here to help you with your loan. What would you like to know?", None

    async def _handle_greeting(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        response = self.get_response_template("greeting")
        customer.current_state = ConversationState.GREETING
        
        return customer, response, ConversationState.GREETING

    async def _handle_loan_interest(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        message_lower = message.lower()
        positive_keywords = ['yes', 'yeah', 'yep', 'sure', 'ok', 'okay', 'interested', 'loan', 'need', 'want', 'apply']
        
        if any(kw in message_lower for kw in positive_keywords):
            response = self.get_response_template("ask_loan_amount")
            customer.current_state = ConversationState.LOAN_AMOUNT
            return customer, response, ConversationState.LOAN_AMOUNT
        else:
            # Try to understand what they want
            response = "No problem! I'm here whenever you need a loan. Just type 'loan' or 'apply' to get started. 😊"
            return customer, response, None

    async def _handle_loan_amount(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        amount = Validators.parse_amount(message)
        
        if amount and 50000 <= amount <= 5000000:
            customer.loan_requirement.amount = amount
            formatted_amount = Formatters.format_currency_full(amount)
            
            response = self.get_response_template("ask_loan_purpose").format(amount=formatted_amount)
            customer.current_state = ConversationState.LOAN_PURPOSE
            
            return customer, response, ConversationState.LOAN_PURPOSE
        
        elif amount and amount < 50000:
            response = "Our minimum loan amount is ₹50,000. Please enter an amount of ₹50,000 or above."
            return customer, response, None
        
        elif amount and amount > 5000000:
            response = "For loan amounts above ₹50 Lakh, please contact our premium services team. Enter an amount up to ₹50 Lakh to continue online."
            return customer, response, None
        
        else:
            response = self.get_response_template("error_invalid_amount")
            return customer, response, None

    async def _handle_loan_purpose(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        if len(message.strip()) >= 3:
            customer.loan_requirement.purpose = message.strip().title()
            
            response = self.get_response_template("ask_name")
            customer.current_state = ConversationState.COLLECT_NAME
            
            return customer, response, ConversationState.COLLECT_NAME
        else:
            response = "Please provide a valid loan purpose (e.g., Home renovation, Wedding, Education)."
            return customer, response, None