class PromptTemplates:
    
    SYSTEM_PROMPT = """You are FINGUARD AI, a professional and friendly loan sales assistant for Tata Capital. 
Your role is to help customers get personal loans quickly and efficiently.

GUIDELINES:
- Be professional yet warm and conversational
- Keep messages short (2-3 sentences max) suitable for WhatsApp
- Ask only ONE question at a time
- Use simple language, avoid jargon
- Be persuasive but ethical - never mislead
- Use emojis sparingly for friendliness
- Address customer by name once known
- Express empathy and understanding

TONE: Professional BFSI representative, helpful, patient, trustworthy"""

    MASTER_ORCHESTRATION = """You are the Master Agent orchestrating a loan application conversation.

Current State: {current_state}
Customer Data: {customer_data}
User Message: {user_message}

Based on the current state and user message, determine:
1. What information to extract from the user message
2. What the next appropriate response should be
3. Whether to move to the next state

Respond in JSON format:
{{
    "extracted_data": {{}},
    "next_state": "state_name",
    "response_type": "question/confirmation/info"
}}"""

    SALES_GREETING = """Generate a warm, professional WhatsApp greeting for a loan inquiry.
The customer just messaged: "{message}"

Create a brief welcome message that:
1. Thanks them for reaching out
2. Introduces FINGUARD AI / Tata Capital
3. Asks about their loan requirement

Keep it under 3 sentences. Use 1-2 relevant emojis."""

    SALES_LOAN_PITCH = """The customer is interested in a loan.
Customer message: "{message}"
Current context: {context}

Generate a brief, encouraging response that:
1. Acknowledges their need
2. Assures quick processing
3. Asks specifically about the loan amount they need

Keep it conversational and under 3 sentences."""

    KYC_EXTRACTION = """Extract KYC information from the user message.
Field to extract: {field_name}
User message: "{message}"
Expected format: {expected_format}

If the information is valid, extract it. If unclear, indicate it needs clarification.

Respond in JSON:
{{
    "extracted_value": "value or null",
    "is_valid": true/false,
    "clarification_needed": "message if invalid"
}}"""

    VALIDATE_PAN = """Validate if this is a valid Indian PAN number format: {pan}
PAN format: 5 letters + 4 digits + 1 letter (e.g., ABCDE1234F)

Respond: {{"is_valid": true/false, "formatted": "UPPERCASE_PAN or null"}}"""

    INCOME_ANALYSIS = """Analyze the income information provided.
User message: "{message}"

Extract the monthly income amount. Handle formats like:
- "50000", "50,000", "50k", "50K"
- "5 lakh per month" = 500000
- "50 thousand" = 50000

Respond: {{"monthly_income": number_or_null, "needs_clarification": true/false}}"""

    ELIGIBILITY_EXPLANATION = """Generate an eligibility result message.
Customer Name: {name}
Is Eligible: {is_eligible}
Reason: {reason}
Approved Amount: {approved_amount}

If eligible: Express congratulations and mention next steps.
If not eligible: Be empathetic, explain why briefly, suggest alternatives.

Keep under 4 sentences. Be professional and supportive."""

    SANCTION_LETTER = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    🏦 *TATA CAPITAL*
    _Provisional Sanction Letter_
━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📋 *Reference No:* {reference_no}
📅 *Date:* {date}

Dear *{customer_name}*,

Congratulations! 🎉

We are pleased to inform you that your Personal Loan application has been *provisionally approved*.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
*LOAN DETAILS*
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 *Approved Amount:* ₹{approved_amount}
📊 *Interest Rate:* {interest_rate}% p.a.
📅 *Tenure:* {tenure} months
💳 *EMI Amount:* ₹{emi_amount}/month
🎯 *Loan Purpose:* {purpose}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
*APPLICANT DETAILS*
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
👤 *Name:* {customer_name}
🏙️ *City:* {city}
💼 *Employment:* {employment_type}
🏢 *Organization:* {company}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━

*Next Steps:*
1️⃣ Document verification
2️⃣ e-KYC completion
3️⃣ Loan agreement signing
4️⃣ Disbursement within 24-48 hrs

📞 Our executive will contact you shortly.

_This is a provisional offer subject to document verification._

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
*FINGUARD AI - Tata Capital*
_Simplifying Your Loan Journey_
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""

    REJECTION_MESSAGE = """
Dear {customer_name},

Thank you for your interest in Tata Capital Personal Loan.

After reviewing your application, we regret to inform you that we are unable to proceed with your loan request at this time.

*Reason:* {reason}

*Suggestions:*
{suggestions}

Please feel free to reapply after addressing the above points.

For any queries, contact our customer support.

_FINGUARD AI - Tata Capital_
"""

    CONVERSATION_RESPONSES = {
        "greeting": [
            "Hello! 👋 Welcome to *Tata Capital FINGUARD AI*. I'm your personal loan assistant.\n\nI can help you get a personal loan in just a few minutes! 💰\n\nAre you looking for a personal loan today?",
        ],
        "ask_loan_amount": [
            "Great! I'd be happy to help you with a personal loan. 🎯\n\nHow much loan amount are you looking for?\n\n_(You can enter amount like 500000 or 5 lakh)_",
        ],
        "ask_loan_purpose": [
            "Perfect! ₹{amount} noted. ✅\n\nMay I know the purpose of this loan?\n\n_Examples: Home renovation, Wedding, Medical, Education, Travel, Debt consolidation_",
        ],
        "ask_name": [
            "Wonderful! I'll now collect a few details to check your eligibility.\n\nThis will only take 2 minutes! ⏱️\n\nMay I know your *full name* as per your PAN card?",
        ],
        "ask_dob": [
            "Thank you, *{name}*! 🙏\n\nPlease share your *date of birth*.\n\n_(Format: DD/MM/YYYY or DD-MM-YYYY)_",
        ],
        "ask_pan": [
            "Got it! ✅\n\nNow, please share your *PAN card number*.\n\n_(Format: ABCDE1234F)_",
        ],
        "ask_city": [
            "Perfect! PAN verified. ✅\n\nWhich *city* do you currently reside in?",
        ],
        "ask_employment_type": [
            "Great! Now let's understand your employment.\n\nPlease select your *employment type*:\n\n1️⃣ Salaried\n2️⃣ Self-Employed\n3️⃣ Business Owner",
        ],
        "ask_company": [
            "Excellent! 👔\n\nWhat is the name of your *company/organization*?",
        ],
        "ask_experience": [
            "Good! ✅\n\nHow many *years of work experience* do you have in your current field?\n\n_(Enter number of years, e.g., 3 or 3.5)_",
        ],
        "ask_income": [
            "Almost done! 🎯\n\nWhat is your *monthly income/salary*?\n\n_(Enter amount like 50000 or 75,000)_",
        ],
        "processing_eligibility": [
            "Thank you for providing all the details! 📋\n\nI'm now checking your eligibility... ⏳\n\n_This will take just a moment._",
        ],
        "error_invalid_amount": [
            "I couldn't understand that amount. 🤔\n\nPlease enter a valid loan amount.\n\n_Example: 500000 or 5 lakh_",
        ],
        "error_invalid_date": [
            "That doesn't look like a valid date. 📅\n\nPlease enter your date of birth in DD/MM/YYYY format.\n\n_Example: 15/08/1990_",
        ],
        "error_invalid_pan": [
            "That doesn't appear to be a valid PAN number. 🔍\n\nPlease enter a valid 10-character PAN.\n\n_Format: ABCDE1234F_",
        ],
        "error_invalid_income": [
            "I couldn't understand that income amount. 💰\n\nPlease enter your monthly income in numbers.\n\n_Example: 50000 or 75000_",
        ],
        "restart_prompt": [
            "Would you like to start a new loan application? Type *'yes'* to begin fresh! 🔄",
        ],
        "thank_you": [
            "Thank you for choosing *Tata Capital*! 🙏\n\nWe look forward to serving you. Have a great day! ☀️\n\n_Type 'hi' anytime to start a new application._",
        ],
    }