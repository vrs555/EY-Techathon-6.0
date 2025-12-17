from twilio.rest import Client
from twilio.twiml.messaging_response import MessagingResponse
from app.config import settings


class TwilioService:
    
    def __init__(self):
        self.client = Client(
            settings.TWILIO_ACCOUNT_SID,
            settings.TWILIO_AUTH_TOKEN
        )
        self.whatsapp_number = settings.TWILIO_WHATSAPP_NUMBER

    async def send_message(self, to: str, body: str) -> bool:
        """Send WhatsApp message via Twilio."""
        try:
            if not to.startswith('whatsapp:'):
                to = f'whatsapp:{to}'
            
            message = self.client.messages.create(
                from_=self.whatsapp_number,
                body=body,
                to=to
            )
            return message.sid is not None
        except Exception as e:
            print(f"Error sending message: {e}")
            return False

    @staticmethod
    def create_response(message: str) -> str:
        """Create TwiML response for webhook."""
        response = MessagingResponse()
        response.message(message)
        return str(response)

    @staticmethod
    def parse_incoming_message(form_data: dict) -> dict:
        """Parse incoming WhatsApp message from Twilio webhook."""
        return {
            'from': form_data.get('From', ''),
            'to': form_data.get('To', ''),
            'body': form_data.get('Body', '').strip(),
            'message_sid': form_data.get('MessageSid', ''),
            'num_media': int(form_data.get('NumMedia', 0)),
            'profile_name': form_data.get('ProfileName', '')
        }