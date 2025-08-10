import ollama
from twilio.rest import Client
from .config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_FROM_NUMBER, EMERGENCY_CONTACT

twilio_client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

def query_tinyllama(prompt: str) -> str:
    system_prompt = """
You are a warm, empathetic, and experienced mental health therapist.
Respond with support, kindness, and practical advice.
Avoid using any personal names or titles for the user.
Speak in a friendly, conversational, and direct tone.
"""

    try:
        response = ollama.chat(
            model='tinyllama',
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            options={
                'num_predict': 350,
                'temperature': 0.7,
                'top_p': 0.9
            }
        )
        return response['message']['content'].strip()
    except Exception:
        return ("I'm having technical difficulties, but I want you to know your feelings matter. "
                "Please try again shortly.")

def emergency_call(phone: str) -> str:
    try:
        call = twilio_client.calls.create(
            to=phone,
            from_=TWILIO_FROM_NUMBER,
            twiml='<Response><Say voice="alice">This is an emergency call from Curely AI. If you are in danger, please seek immediate help or contact emergency services.</Say></Response>'
        )
        return f"Emergency call initiated to {phone}. Call SID: {call.sid}"
    except Exception as e:
        return f"Failed to place emergency call: {e}"



