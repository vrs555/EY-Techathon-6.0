from datetime import datetime
import random
import string


class Formatters:
    
    @staticmethod
    def format_currency(amount: float) -> str:
        """Format amount in Indian currency style."""
        if amount >= 10000000:
            return f"₹{amount/10000000:.2f} Cr"
        elif amount >= 100000:
            return f"₹{amount/100000:.2f} Lakh"
        else:
            return f"₹{amount:,.0f}"

    @staticmethod
    def format_currency_full(amount: float) -> str:
        """Format amount with full number and commas."""
        return f"₹{amount:,.0f}"

    @staticmethod
    def generate_reference_number() -> str:
        """Generate a unique reference number."""
        timestamp = datetime.now().strftime("%Y%m%d")
        random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
        return f"TC{timestamp}{random_part}"

    @staticmethod
    def format_employment_type(emp_type: str) -> str:
        """Format employment type for display."""
        mapping = {
            'salaried': 'Salaried Professional',
            'self_employed': 'Self-Employed Professional',
            'business': 'Business Owner'
        }
        return mapping.get(emp_type, emp_type.title())

    @staticmethod
    def calculate_emi(principal: float, rate: float, tenure_months: int) -> float:
        """Calculate EMI using standard formula."""
        monthly_rate = rate / 12 / 100
        emi = principal * monthly_rate * ((1 + monthly_rate) ** tenure_months) / \
              (((1 + monthly_rate) ** tenure_months) - 1)
        return round(emi, 0)

    @staticmethod
    def get_optimal_tenure(income: float, loan_amount: float, interest_rate: float) -> int:
        """Calculate optimal tenure based on income (EMI should be < 50% of income)."""
        max_emi = income * 0.5
        
        for tenure in [12, 24, 36, 48, 60, 72, 84]:
            emi = Formatters.calculate_emi(loan_amount, interest_rate, tenure)
            if emi <= max_emi:
                return tenure
        
        return 84