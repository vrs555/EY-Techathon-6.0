from typing import Tuple, Optional
from app.agents.base_agent import BaseAgent
from app.models.customer import CustomerData, ConversationState
from app.services.credit_service import CreditService
from app.utils.formatters import Formatters


class CreditAgent(BaseAgent):
    """Handles credit assessment and eligibility checks."""
    
    def __init__(self):
        super().__init__()
        self.name = "CreditAgent"
        self.credit_service = CreditService()
    
    async def process(
        self, 
        customer: CustomerData, 
        message: str = None
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        is_eligible, reason, loan_details = self.credit_service.check_eligibility(customer)
        
        if is_eligible and loan_details:
            customer.is_eligible = True
            customer.approved_amount = loan_details['approved_amount']
            customer.interest_rate = loan_details['interest_rate']
            customer.emi_amount = loan_details['emi_amount']
            customer.loan_requirement.tenure_months = loan_details['tenure_months']
            
            response = self._generate_eligibility_success(customer, loan_details)
            customer.current_state = ConversationState.SANCTION_GENERATION
            
            return customer, response, ConversationState.SANCTION_GENERATION
        else:
            customer.is_eligible = False
            customer.rejection_reason = reason
            
            response = self._generate_rejection_message(customer, reason)
            customer.current_state = ConversationState.REJECTED
            
            return customer, response, ConversationState.REJECTED

    def _generate_eligibility_success(self, customer: CustomerData, loan_details: dict) -> str:
        approved = Formatters.format_currency_full(loan_details['approved_amount'])
        emi = Formatters.format_currency_full(loan_details['emi_amount'])
        tenure = loan_details['tenure_months']
        rate = loan_details['interest_rate']
        
        response = f"""🎉 *Great News, {customer.name}!*

Your loan eligibility check is complete!

✅ *You are ELIGIBLE!*

📊 *Quick Summary:*
━━━━━━━━━━━━━━━━━
💰 Approved Amount: *{approved}*
📅 Tenure: *{tenure} months*
📈 Interest Rate: *{rate}% p.a.*
💳 Monthly EMI: *{emi}*
━━━━━━━━━━━━━━━━━

Generating your *Provisional Sanction Letter*... 📄"""
        
        return response

    def _generate_rejection_message(self, customer: CustomerData, reason: str) -> str:
        suggestions = self.credit_service.get_rejection_suggestions(reason)
        
        response = f"""Dear *{customer.name}*,

Thank you for your interest in Tata Capital Personal Loan.

Unfortunately, we are unable to proceed with your application at this time.

❌ *Reason:* {reason}

*Suggestions:*
{suggestions}

Please feel free to reapply after addressing the above points.

_Type 'hi' to start a new application._

_FINGUARD AI - Tata Capital_"""
        
        return response