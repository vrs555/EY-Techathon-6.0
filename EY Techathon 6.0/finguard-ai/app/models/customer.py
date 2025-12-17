from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum
from datetime import datetime


class ConversationState(str, Enum):
    START = "start"
    GREETING = "greeting"
    LOAN_AMOUNT = "loan_amount"
    LOAN_PURPOSE = "loan_purpose"
    COLLECT_NAME = "collect_name"
    COLLECT_DOB = "collect_dob"
    COLLECT_PAN = "collect_pan"
    COLLECT_CITY = "collect_city"
    COLLECT_EMPLOYMENT_TYPE = "collect_employment_type"
    COLLECT_COMPANY = "collect_company"
    COLLECT_EXPERIENCE = "collect_experience"
    COLLECT_INCOME = "collect_income"
    ELIGIBILITY_CHECK = "eligibility_check"
    SANCTION_GENERATION = "sanction_generation"
    COMPLETED = "completed"
    REJECTED = "rejected"


class EmploymentType(str, Enum):
    SALARIED = "salaried"
    SELF_EMPLOYED = "self_employed"
    BUSINESS = "business"


class LoanRequirement(BaseModel):
    amount: Optional[float] = None
    purpose: Optional[str] = None
    tenure_months: Optional[int] = None


class CustomerData(BaseModel):
    phone_number: str
    name: Optional[str] = None
    dob: Optional[str] = None
    pan_number: Optional[str] = None
    city: Optional[str] = None
    employment_type: Optional[EmploymentType] = None
    company_name: Optional[str] = None
    work_experience_years: Optional[float] = None
    monthly_income: Optional[float] = None
    loan_requirement: LoanRequirement = Field(default_factory=LoanRequirement)
    current_state: ConversationState = ConversationState.START
    is_eligible: Optional[bool] = None
    rejection_reason: Optional[str] = None
    approved_amount: Optional[float] = None
    interest_rate: Optional[float] = None
    emi_amount: Optional[float] = None
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

    class Config:
        use_enum_values = True