from typing import Tuple, Optional
from app.config import settings
from app.models.customer import CustomerData, EmploymentType
from app.utils.formatters import Formatters


class CreditService:
    
    def __init__(self):
        self.min_income = settings.MIN_INCOME
        self.max_multiplier_salaried = settings.MAX_LOAN_MULTIPLIER_SALARIED
        self.max_multiplier_self_employed = settings.MAX_LOAN_MULTIPLIER_SELF_EMPLOYED
        self.min_exp_salaried = settings.MIN_WORK_EXPERIENCE_SALARIED
        self.min_exp_self_employed = settings.MIN_WORK_EXPERIENCE_SELF_EMPLOYED
        self.base_interest_rate = settings.BASE_INTEREST_RATE

    def check_eligibility(self, customer: CustomerData) -> Tuple[bool, str, Optional[dict]]:
        """
        Check loan eligibility based on rules.
        Returns: (is_eligible, reason, loan_details if eligible)
        """
        income = customer.monthly_income or 0
        experience = customer.work_experience_years or 0
        requested_amount = customer.loan_requirement.amount or 0
        emp_type = customer.employment_type
        
        # Rule 1: Minimum income check
        if income < self.min_income:
            return (
                False,
                f"Monthly income (₹{income:,.0f}) is below our minimum requirement of ₹{self.min_income:,}.",
                None
            )
        
        # Rule 2: Employment stability check
        if emp_type in ['salaried', EmploymentType.SALARIED]:
            min_exp = self.min_exp_salaried
            max_multiplier = self.max_multiplier_salaried
        else:
            min_exp = self.min_exp_self_employed
            max_multiplier = self.max_multiplier_self_employed
        
        if experience < min_exp:
            return (
                False,
                f"Work experience ({experience} years) is below the minimum required ({min_exp} years for {emp_type}).",
                None
            )
        
        # Rule 3: Calculate maximum eligible amount
        max_eligible_amount = income * max_multiplier
        
        # Rule 4: Loan amount vs income ratio
        if requested_amount > max_eligible_amount:
            approved_amount = max_eligible_amount
        else:
            approved_amount = requested_amount
        
        # Rule 5: Minimum loan amount
        if approved_amount < 50000:
            return (
                False,
                "The eligible loan amount is below our minimum loan amount of ₹50,000.",
                None
            )
        
        # Calculate interest rate (based on profile)
        interest_rate = self._calculate_interest_rate(customer)
        
        # Calculate optimal tenure and EMI
        tenure = Formatters.get_optimal_tenure(income, approved_amount, interest_rate)
        emi = Formatters.calculate_emi(approved_amount, interest_rate, tenure)
        
        # Final affordability check (EMI should be less than 50% of income)
        if emi > income * 0.5:
            # Reduce loan amount to make it affordable
            while emi > income * 0.5 and approved_amount > 50000:
                approved_amount -= 25000
                emi = Formatters.calculate_emi(approved_amount, interest_rate, tenure)
        
        if approved_amount < 50000:
            return (
                False,
                "Unable to offer a loan amount that fits your income profile.",
                None
            )
        
        loan_details = {
            'approved_amount': approved_amount,
            'interest_rate': interest_rate,
            'tenure_months': tenure,
            'emi_amount': emi,
            'max_eligible': max_eligible_amount
        }
        
        return (True, "Congratulations! You are eligible for a personal loan.", loan_details)

    def _calculate_interest_rate(self, customer: CustomerData) -> float:
        """Calculate interest rate based on customer profile."""
        base_rate = self.base_interest_rate
        
        income = customer.monthly_income or 0
        experience = customer.work_experience_years or 0
        emp_type = customer.employment_type
        
        # Income-based adjustment
        if income >= 100000:
            base_rate -= 1.0
        elif income >= 75000:
            base_rate -= 0.5
        elif income >= 50000:
            base_rate -= 0.25
        
        # Experience-based adjustment
        if experience >= 5:
            base_rate -= 0.5
        elif experience >= 3:
            base_rate -= 0.25
        
        # Employment type adjustment
        if emp_type in ['salaried', EmploymentType.SALARIED]:
            base_rate -= 0.25
        
        # Ensure minimum rate
        return max(base_rate, 9.0)

    def get_rejection_suggestions(self, reason: str) -> str:
        """Get suggestions based on rejection reason."""
        suggestions = []
        
        if "income" in reason.lower():
            suggestions.append("• Consider adding a co-applicant with additional income")
            suggestions.append("• Apply after a salary increment")
            suggestions.append("• Explore secured loan options")
        
        if "experience" in reason.lower():
            suggestions.append("• Build more work experience in your current role")
            suggestions.append("• Maintain consistent employment record")
        
        if "amount" in reason.lower():
            suggestions.append("• Consider applying for a lower loan amount")
            suggestions.append("• Explore our other loan products")
        
        if not suggestions:
            suggestions.append("• Review your credit history")
            suggestions.append("• Contact our support for personalized guidance")
        
        return "\n".join(suggestions)