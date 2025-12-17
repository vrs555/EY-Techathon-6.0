from typing import Tuple
from app.agents.base_agent import BaseAgent
from app.agents.sales_agent import SalesAgent
from app.agents.kyc_agent import KYCAgent
from app.agents.credit_agent import CreditAgent
from app.agents.sanction_agent import SanctionAgent
from app.models.customer import CustomerData, ConversationState
from app.models.session import SessionManager


class MasterAgent(BaseAgent):
    """Master orchestration agent that routes to appropriate worker agents."""
    
    def __init__(self):
        super().__init__()
        self.name = "MasterAgent"
        self.sales_agent = SalesAgent()
        self.kyc_agent = KYCAgent()
        self.credit_agent = CreditAgent()
        self.sanction_agent = SanctionAgent()
        
        # State to agent mapping
        self.state_agent_map = {
            ConversationState.START: self.sales_agent,
            ConversationState.GREETING: self.sales_agent,
            ConversationState.LOAN_AMOUNT: self.sales_agent,
            ConversationState.LOAN_PURPOSE: self.sales_agent,
            ConversationState.COLLECT_NAME: self.kyc_agent,
            ConversationState.COLLECT_DOB: self.kyc_agent,
            ConversationState.COLLECT_PAN: self.kyc_agent,
            ConversationState.COLLECT_CITY: self.kyc_agent,
            ConversationState.COLLECT_EMPLOYMENT_TYPE: self.kyc_agent,
            ConversationState.COLLECT_COMPANY: self.kyc_agent,
            ConversationState.COLLECT_EXPERIENCE: self.kyc_agent,
            ConversationState.COLLECT_INCOME: self.kyc_agent,
            ConversationState.ELIGIBILITY_CHECK: self.credit_agent,
            ConversationState.SANCTION_GENERATION: self.sanction_agent,
        }
    
    async def process(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str]:
        """
        Main orchestration method that routes to appropriate agent.
        """
        # Check for restart command
        if self._is_restart_command(message):
            customer = await self._restart_conversation(customer)
            return await self._delegate_to_agent(customer, message)
        
        # Check if conversation is completed or rejected
        if customer.current_state in [ConversationState.COMPLETED, ConversationState.REJECTED]:
            if self._is_restart_command(message) or self._is_greeting(message):
                customer = await self._restart_conversation(customer)
                return await self._delegate_to_agent(customer, message)
            else:
                response = self.get_response_template("restart_prompt")
                return customer, response
        
        # Handle eligibility check (automatic, no user input needed)
        if customer.current_state == ConversationState.ELIGIBILITY_CHECK:
            customer, response, next_state = await self.credit_agent.process(customer)
            
            # If eligible, automatically generate sanction letter
            if next_state == ConversationState.SANCTION_GENERATION:
                await SessionManager.save_session(customer)
                sanction_customer, sanction_response, _ = await self.sanction_agent.process(customer)
                
                # Combine responses
                full_response = response + "\n\n" + sanction_response
                
                # Add thank you message
                thank_you = self.get_response_template("thank_you")
                full_response += "\n\n" + thank_you
                
                await SessionManager.save_session(sanction_customer)
                return sanction_customer, full_response
            
            await SessionManager.save_session(customer)
            return customer, response
        
        # Normal flow - delegate to appropriate agent
        return await self._delegate_to_agent(customer, message)

    async def _delegate_to_agent(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str]:
        """Delegate processing to the appropriate agent based on state."""
        
        current_state = customer.current_state
        agent = self.state_agent_map.get(current_state, self.sales_agent)
        
        customer, response, next_state = await agent.process(customer, message)
        
        # Save session after each interaction
        await SessionManager.save_session(customer)
        
        # Handle automatic transitions (eligibility check)
        if customer.current_state == ConversationState.ELIGIBILITY_CHECK:
            # Recursively process eligibility
            return await self.process(customer, "")
        
        return customer, response

    async def _restart_conversation(self, customer: CustomerData) -> CustomerData:
        """Reset customer data for a new conversation."""
        phone = customer.phone_number
        await SessionManager.delete_session(phone)
        return await SessionManager.create_new_session(phone)

    def _is_restart_command(self, message: str) -> bool:
        """Check if message is a restart command."""
        restart_keywords = ['restart', 'reset', 'start over', 'new', 'begin again', 'fresh start']
        return any(kw in message.lower() for kw in restart_keywords)

    def _is_greeting(self, message: str) -> bool:
        """Check if message is a greeting."""
        greetings = ['hi', 'hello', 'hey', 'start', 'begin', 'hola', 'namaste']
        return any(message.lower().strip() == g for g in greetings)