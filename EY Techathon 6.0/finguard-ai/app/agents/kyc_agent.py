from typing import Tuple, Optional
from app.agents.base_agent import BaseAgent
from app.models.customer import CustomerData, ConversationState
from app.utils.validators import Validators


class KYCAgent(BaseAgent):
    """Handles KYC data collection - name, DOB, PAN, city, employment, income."""
    
    def __init__(self):
        super().__init__()
        self.name = "KYCAgent"
    
    async def process(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        current_state = customer.current_state
        
        handlers = {
            ConversationState.COLLECT_NAME: self._handle_name,
            ConversationState.COLLECT_DOB: self._handle_dob,
            ConversationState.COLLECT_PAN: self._handle_pan,
            ConversationState.COLLECT_CITY: self._handle_city,
            ConversationState.COLLECT_EMPLOYMENT_TYPE: self._handle_employment_type,
            ConversationState.COLLECT_COMPANY: self._handle_company,
            ConversationState.COLLECT_EXPERIENCE: self._handle_experience,
            ConversationState.COLLECT_INCOME: self._handle_income,
        }
        
        handler = handlers.get(current_state)
        if handler:
            return await handler(customer, message)
        
        return customer, "Let me help you complete your application.", None

    async def _handle_name(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        is_valid, name = Validators.validate_name(message)
        
        if is_valid and name:
            customer.name = name
            response = self.get_response_template("ask_dob").format(name=name)
            customer.current_state = ConversationState.COLLECT_DOB
            return customer, response, ConversationState.COLLECT_DOB
        else:
            response = "Please enter your full name as it appears on your PAN card."
            return customer, response, None

    async def _handle_dob(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        is_valid, dob = Validators.validate_dob(message)
        
        if is_valid and dob:
            customer.dob = dob
            response = self.get_response_template("ask_pan")
            customer.current_state = ConversationState.COLLECT_PAN
            return customer, response, ConversationState.COLLECT_PAN
        else:
            response = self.get_response_template("error_invalid_date")
            if "age" in str(is_valid).lower():
                response = "Sorry, you must be between 21 and 60 years of age to apply. 📋"
            return customer, response, None

    async def _handle_pan(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        is_valid, pan = Validators.validate_pan(message)
        
        if is_valid and pan:
            customer.pan_number = pan
            response = self.get_response_template("ask_city")
            customer.current_state = ConversationState.COLLECT_CITY
            return customer, response, ConversationState.COLLECT_CITY
        else:
            response = self.get_response_template("error_invalid_pan")
            return customer, response, None

    async def _handle_city(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        city = message.strip().title()
        
        if len(city) >= 2:
            customer.city = city
            response = self.get_response_template("ask_employment_type")
            customer.current_state = ConversationState.COLLECT_EMPLOYMENT_TYPE
            return customer, response, ConversationState.COLLECT_EMPLOYMENT_TYPE
        else:
            response = "Please enter a valid city name."
            return customer, response, None

    async def _handle_employment_type(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        emp_type = Validators.validate_employment_type(message)
        
        if emp_type:
            customer.employment_type = emp_type
            response = self.get_response_template("ask_company")
            customer.current_state = ConversationState.COLLECT_COMPANY
            return customer, response, ConversationState.COLLECT_COMPANY
        else:
            response = "Please select:\n1️⃣ Salaried\n2️⃣ Self-Employed\n3️⃣ Business Owner\n\n_Just type the number or option name._"
            return customer, response, None

    async def _handle_company(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        company = message.strip()
        
        if len(company) >= 2:
            customer.company_name = company.title()
            response = self.get_response_template("ask_experience")
            customer.current_state = ConversationState.COLLECT_EXPERIENCE
            return customer, response, ConversationState.COLLECT_EXPERIENCE
        else:
            response = "Please enter your company/organization name."
            return customer, response, None

    async def _handle_experience(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        experience = Validators.parse_experience(message)
        
        if experience is not None and experience >= 0:
            customer.work_experience_years = experience
            response = self.get_response_template("ask_income")
            customer.current_state = ConversationState.COLLECT_INCOME
            return customer, response, ConversationState.COLLECT_INCOME
        else:
            response = "Please enter your work experience in years (e.g., 3 or 3.5)."
            return customer, response, None

    async def _handle_income(
        self, 
        customer: CustomerData, 
        message: str
    ) -> Tuple[CustomerData, str, Optional[ConversationState]]:
        
        income = Validators.parse_amount(message)
        
        if income and income >= 10000:
            customer.monthly_income = income
            response = self.get_response_template("processing_eligibility")
            customer.current_state = ConversationState.ELIGIBILITY_CHECK
            return customer, response, ConversationState.ELIGIBILITY_CHECK
        else:
            response = self.get_response_template("error_invalid_income")
            return customer, response, None