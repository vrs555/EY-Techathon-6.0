from typing import Tuple, Optional
from datetime import datetime
from app.agents.base_agent import BaseAgent
from app.models.customer import CustomerData, ConversationState
from app.prompts.templates import PromptTemplates
from app.utils.formatters import Formatters


class SanctionAgent(BaseAgent):
    """Generates provisional sanction letter."""
    
    def __init__(self):
        super().__init__()
        self.name = "SanctionAgent"
    
    async def process(
        self, 
        customer: CustomerData, 
        message: str = None
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        sanction_letter = self._generate_sanction_letter(customer)
        customer.current_state = ConversationState.COMPLETED
        
        return customer, sanction_letter, ConversationState.COMPLETED

    def _generate_sanction_letter(self, customer: CustomerData) -> str:
        reference_no = Formatters.generate_reference_number()
        current_date = datetime.now().strftime("%d %B %Y")
        
        approved_amount = Formatters.format_currency_full(customer.approved_amount)
        emi_amount = Formatters.format_currency_full(customer.emi_amount)
        
        sanction_letter = PromptTemplates.SANCTION_LETTER.format(
            reference_no=reference_no,
            date=current_date,
            customer_name=customer.name,
            approved_amount=approved_amount,
            interest_rate=customer.interest_rate,
            tenure=customer.loan_requirement.tenure_months,
            emi_amount=emi_amount,
            purpose=customer.loan_requirement.purpose or "Personal",
            city=customer.city,
            employment_type=Formatters.format_employment_type(customer.employment_type),
            company=customer.company_name
        )
        
        return sanction_letter