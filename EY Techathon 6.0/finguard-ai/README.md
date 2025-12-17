# 🏦 FINGUARD AI - WhatsApp Loan Sales Chatbot

An AI-powered WhatsApp chatbot for automated loan sales, built for BFSI use cases (Tata Capital style).

## 🎯 Features

- **Agentic Architecture**: Master Agent orchestrating Sales, KYC, Credit, and Sanction agents
- **Complete Loan Journey**: From greeting to sanction letter generation
- **WhatsApp Integration**: Via Twilio WhatsApp API
- **AI-Powered Conversations**: Using Google Gemini API
- **Rule-Based Credit Assessment**: Income, employment, and experience-based eligibility
- **Instant Sanction Letter**: Auto-generated provisional approval

## 🏗️ Architecture
┌─────────────┐ ┌─────────────┐ ┌────────────────────┐
│ WhatsApp │────▶│ Twilio │────▶│ FastAPI Backend │
│ User │◀────│ Webhook │◀────│ │
└─────────────┘ └─────────────┘ └─────────┬──────────┘
│
┌──────────────┴──────────────┐
│ MASTER AGENT │
├──────────────┬──────────────┤
│ │ │
┌─────▼────┐ ┌────▼─────┐ ┌────▼─────┐
│ Sales │ │ KYC │ │ Credit │
│ Agent │ │ Agent │ │ Agent │
└──────────┘ └──────────┘ └────┬─────┘
│
┌─────▼─────┐
│ Sanction │
│ Agent │
└───────────┘

## 📋 Prerequisites

- Python 3.9+
- Twilio Account with WhatsApp Sandbox enabled
- Google Gemini API Key
- ngrok (for local testing)

## 🚀 Quick Setup

### 1. Clone and Setup Environment

```bash
# Clone the repository
git clone <repository-url>
cd finguard-ai

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt


2. Configure Environment Variables
Bash

# Copy sample env file
cp .env.sample .env

# Edit .env with your credentials
Edit .env:

env

TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
GEMINI_API_KEY=your_gemini_api_key
3. Start the Server
Bash

python run.py
Server will start at http://localhost:8000

4. Setup ngrok for Twilio Webhook
Bash

# In a new terminal
ngrok http 8000
Copy the HTTPS URL (e.g., https://abc123.ngrok.io)

5. Configure Twilio Webhook
Go to Twilio Console
Navigate to Messaging > Try it out > Send a WhatsApp message
Join the sandbox by sending the code to the sandbox number
Go to Sandbox Settings
Set webhook URL to: https://your-ngrok-url/webhook/whatsapp
Set method to POST
6. Test the Bot
Send a WhatsApp message to your Twilio sandbox number!

📱 Sample Conversation
text

👤 User: Hi

🤖 Bot: Hello! 👋 Welcome to *Tata Capital FINGUARD AI*. I'm your personal 
       loan assistant.
       
       I can help you get a personal loan in just a few minutes! 💰
       
       Are you looking for a personal loan today?

👤 User: Yes

🤖 Bot: Great! I'd be happy to help you with a personal loan. 🎯
       
       How much loan amount are you looking for?
       
       _(You can enter amount like 500000 or 5 lakh)_

👤 User: 5 lakh

🤖 Bot: Perfect! ₹5,00,000 noted. ✅
       
       May I know the purpose of this loan?
       
       _Examples: Home renovation, Wedding, Medical, Education, Travel_

👤 User: Home renovation

🤖 Bot: Wonderful! I'll now collect a few details to check your eligibility.
       
       This will only take 2 minutes! ⏱️
       
       May I know your *full name* as per your PAN card?

👤 User: Rajesh Kumar

🤖 Bot: Thank you, *Rajesh Kumar*! 🙏
       
       Please share your *date of birth*.
       
       _(Format: DD/MM/YYYY or DD-MM-YYYY)_

👤 User: 15/05/1985

🤖 Bot: Got it! ✅
       
       Now, please share your *PAN card number*.
       
       _(Format: ABCDE1234F)_

👤 User: ABCDE1234F

🤖 Bot: Perfect! PAN verified. ✅
       
       Which *city* do you currently reside in?

👤 User: Mumbai

🤖 Bot: Great! Now let's understand your employment.
       
       Please select your *employment type*:
       
       1️⃣ Salaried
       2️⃣ Self-Employed
       3️⃣ Business Owner

👤 User: 1

🤖 Bot: Excellent! 👔
       
       What is the name of your *company/organization*?

👤 User: Infosys

🤖 Bot: Good! ✅
       
       How many *years of work experience* do you have?
       
       _(Enter number of years, e.g., 3 or 3.5)_

👤 User: 5

🤖 Bot: Almost done! 🎯
       
       What is your *monthly income/salary*?
       
       _(Enter amount like 50000 or 75,000)_

👤 User: 75000

🤖 Bot: Thank you for providing all the details! 📋
       
       I'm now checking your eligibility... ⏳

🤖 Bot: 🎉 *Great News, Rajesh Kumar!*

       Your loan eligibility check is complete!
       
       ✅ *You are ELIGIBLE!*
       
       📊 *Quick Summary:*
       ━━━━━━━━━━━━━━━━━
       💰 Approved Amount: *₹5,00,000*
       📅 Tenure: *48 months*
       📈 Interest Rate: *9.75% p.a.*
       💳 Monthly EMI: *₹12,580*
       ━━━━━━━━━━━━━━━━━
       
       Generating your *Provisional Sanction Letter*... 📄

🤖 Bot: ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
           🏦 *TATA CAPITAL*
           _Provisional Sanction Letter_
       ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
       
       📋 *Reference No:* TC20240115ABC123
       📅 *Date:* 15 January 2024
       
       Dear *Rajesh Kumar*,
       
       Congratulations! 🎉
       
       We are pleased to inform you that your Personal Loan 
       application has been *provisionally approved*.
       
       ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
       *LOAN DETAILS*
       ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
       💰 *Approved Amount:* ₹5,00,000
       📊 *Interest Rate:* 9.75% p.a.
       📅 *Tenure:* 48 months
       💳 *EMI Amount:* ₹12,580/month
       🎯 *Loan Purpose:* Home Renovation
       ...

🧪 Testing Without Twilio
Use the test endpoint:

Bash

curl -X POST "http://localhost:8000/webhook/test" \
  -d "phone=+919876543210" \
  -d "message=Hi"

📁 Project Structure
text

finguard-ai/
├── app/
│   ├── agents/           # AI agents
│   ├── handlers/         # Webhook handlers
│   ├── models/           # Data models
│   ├── prompts/          # Prompt templates
│   ├── services/         # External services
│   └── utils/            # Utilities
├── database/             # SQLite database
├── requirements.txt
├── .env
└── run.py

🔧 Configuration
Variable	Description
TWILIO_ACCOUNT_SID	Twilio Account SID
TWILIO_AUTH_TOKEN	Twilio Auth Token
TWILIO_WHATSAPP_NUMBER	Twilio WhatsApp number
GEMINI_API_KEY	Google Gemini API Key
MIN_INCOME	Minimum income for eligibility (default: 25000)
BASE_INTEREST_RATE	Base interest rate (default: 10.5)

📜 Credit Rules
Rule	Salaried	Self-Employed
Min Income	₹25,000	₹25,000
Min Experience	1 year	2 years
Max Loan Multiplier	15x income	10x income

🛠️ API Endpoints
Endpoint	Method	Description
/	GET	Health check
/webhook/whatsapp	POST	Twilio webhook
/webhook/test	POST	Test endpoint

