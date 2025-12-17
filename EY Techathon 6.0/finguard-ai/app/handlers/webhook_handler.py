from fastapi import APIRouter, Request, Response, Form
from fastapi.responses import PlainTextResponse
from typing import Optional

from app.services.twilio_service import TwilioService
from app.models.session import SessionManager
from app.agents.master_agent import MasterAgent

router = APIRouter()

twilio_service = TwilioService()
master_agent = MasterAgent()


@router.post("/whatsapp")
async def whatsapp_webhook(
    request: Request,
    From: str = Form(...),
    Body: str = Form(...),
    To: str = Form(None),
    MessageSid: str = Form(None),
    ProfileName: str = Form(None),
    NumMedia: int = Form(0)
):
    """
    Handle incoming WhatsApp messages from Twilio.
    """
    try:
        phone_number = From.replace('whatsapp:', '')
        message = Body.strip()
        
        # Log incoming message
        await SessionManager.log_conversation(phone_number, "incoming", message)
        
        # Get or create session
        customer = await SessionManager.get_session(phone_number)
        if not customer:
            customer = await SessionManager.create_new_session(phone_number)
        
        # Process through master agent
        customer, response = await master_agent.process(customer, message)
        
        # Log outgoing message
        await SessionManager.log_conversation(phone_number, "outgoing", response)
        
        # Return TwiML response
        twiml_response = twilio_service.create_response(response)
        
        return Response(
            content=twiml_response,
            media_type="application/xml"
        )
        
    except Exception as e:
        print(f"Webhook error: {e}")
        error_response = twilio_service.create_response(
            "I apologize, but I encountered an error. Please try again or type 'restart' to begin fresh."
        )
        return Response(
            content=error_response,
            media_type="application/xml"
        )


@router.get("/whatsapp")
async def whatsapp_webhook_verify():
    """Verification endpoint for Twilio webhook setup."""
    return PlainTextResponse("FINGUARD AI WhatsApp Webhook is active!")


@router.post("/test")
async def test_conversation(
    phone: str = Form(...),
    message: str = Form(...)
):
    """
    Test endpoint to simulate WhatsApp conversation without Twilio.
    """
    try:
        customer = await SessionManager.get_session(phone)
        if not customer:
            customer = await SessionManager.create_new_session(phone)
        
        customer, response = await master_agent.process(customer, message)
        
        return {
            "status": "success",
            "phone": phone,
            "message_received": message,
            "response": response,
            "current_state": customer.current_state,
            "customer_data": customer.model_dump()
        }
        
    except Exception as e:
        return {
            "status": "error",
            "error": str(e)
        }