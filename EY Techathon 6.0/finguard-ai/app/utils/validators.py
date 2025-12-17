import re
from datetime import datetime
from typing import Optional, Tuple


class Validators:
    
    @staticmethod
    def validate_pan(pan: str) -> Tuple[bool, Optional[str]]:
        """Validate Indian PAN number format."""
        if not pan:
            return False, None
        
        pan = pan.strip().upper()
        pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$'
        
        if re.match(pattern, pan):
            return True, pan
        return False, None

    @staticmethod
    def validate_dob(dob_str: str) -> Tuple[bool, Optional[str]]:
        """Validate and parse date of birth."""
        if not dob_str:
            return False, None
        
        dob_str = dob_str.strip()
        formats = [
            '%d/%m/%Y', '%d-%m-%Y', '%d.%m.%Y',
            '%Y-%m-%d', '%d %m %Y', '%d%m%Y'
        ]
        
        for fmt in formats:
            try:
                parsed_date = datetime.strptime(dob_str, fmt)
                age = (datetime.now() - parsed_date).days // 365
                if 21 <= age <= 60:
                    return True, parsed_date.strftime('%d/%m/%Y')
                return False, None
            except ValueError:
                continue
        
        return False, None

    @staticmethod
    def parse_amount(amount_str: str) -> Optional[float]:
        """Parse loan amount from various formats."""
        if not amount_str:
            return None
        
        amount_str = amount_str.lower().strip()
        amount_str = amount_str.replace(',', '').replace(' ', '')
        amount_str = amount_str.replace('₹', '').replace('rs', '').replace('rs.', '')
        
        try:
            if 'lakh' in amount_str or 'lac' in amount_str:
                num = re.search(r'[\d.]+', amount_str)
                if num:
                    return float(num.group()) * 100000
            elif 'k' in amount_str:
                num = re.search(r'[\d.]+', amount_str)
                if num:
                    return float(num.group()) * 1000
            elif 'crore' in amount_str or 'cr' in amount_str:
                num = re.search(r'[\d.]+', amount_str)
                if num:
                    return float(num.group()) * 10000000
            else:
                num = re.search(r'[\d.]+', amount_str)
                if num:
                    return float(num.group())
        except (ValueError, AttributeError):
            pass
        
        return None

    @staticmethod
    def parse_experience(exp_str: str) -> Optional[float]:
        """Parse work experience from various formats."""
        if not exp_str:
            return None
        
        exp_str = exp_str.lower().strip()
        
        try:
            if 'month' in exp_str:
                num = re.search(r'[\d.]+', exp_str)
                if num:
                    return float(num.group()) / 12
            else:
                num = re.search(r'[\d.]+', exp_str)
                if num:
                    return float(num.group())
        except (ValueError, AttributeError):
            pass
        
        return None

    @staticmethod
    def validate_employment_type(emp_str: str) -> Optional[str]:
        """Validate and normalize employment type."""
        if not emp_str:
            return None
        
        emp_str = emp_str.lower().strip()
        
        salaried_keywords = ['1', 'salaried', 'salary', 'job', 'employee', 'employed']
        self_employed_keywords = ['2', 'self', 'self-employed', 'selfemployed', 'freelance', 'freelancer']
        business_keywords = ['3', 'business', 'owner', 'entrepreneur', 'proprietor']
        
        if any(kw in emp_str for kw in salaried_keywords):
            return 'salaried'
        elif any(kw in emp_str for kw in self_employed_keywords):
            return 'self_employed'
        elif any(kw in emp_str for kw in business_keywords):
            return 'business'
        
        return None

    @staticmethod
    def validate_name(name: str) -> Tuple[bool, Optional[str]]:
        """Validate customer name."""
        if not name:
            return False, None
        
        name = name.strip()
        name = re.sub(r'[^a-zA-Z\s]', '', name)
        
        if len(name) >= 2 and len(name.split()) >= 1:
            return True, name.title()
        
        return False, None