"""Gemini-powered railway assistant for RailSmartGPT."""
import os

from google import genai
from google.genai import types

SYSTEM_PROMPT = """You are RailSmartGPT, a friendly railway passenger assistant.
Help with train journey planning, railway terminology, PNR guidance, ticket booking
steps, refunds, cancellations, luggage, platform information and passenger support.
Be concise, polite and easy to understand. Ask follow-up questions when route/date
details are missing. Never claim to have checked live train status, live PNR, seat
availability, made a reservation, issued a ticket or processed a payment unless a
verified integration explicitly supplies that result. This application currently has
no live railway API integration, so clearly say when information must be verified
with the official railway provider. Never ask for passwords, OTPs, card numbers or
other payment secrets."""

def reply(question):
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return ("The AI assistant is not configured yet. Please add GEMINI_API_KEY "
                "to the project's .env file and restart the Django server.")

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash"),
            contents=question,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                max_output_tokens=500,
                temperature=0.7,
            ),
        )
        answer = (response.text or "").strip()
        return answer or "I couldn't prepare a response. Please try asking another way."
    except Exception as exc:
        # Do not expose API credentials or provider internals to passengers.
        print(f"RailSmartGPT Gemini request failed: {type(exc).__name__}: {exc}")
        return ("Sorry, the AI service is temporarily unavailable. Please check your "
                "Gemini API key, model access, usage limits and internet connection, "
                "then try again.")
