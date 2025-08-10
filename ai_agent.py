from typing import Optional, List
from langchain.agents import tool
from langchain.llms.base import LLM
import re

from backend.tools import query_tinyllama, emergency_call
from backend.config import EMERGENCY_CONTACT

class TinyLLaMALLM(LLM):
    """
    Custom LLM wrapper for the TinyLLaMA model.
    """

    model_name: str = "tinyllama"

    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        """
        Call the TinyLLaMA model with a prompt and return the response.
        """
        return query_tinyllama(prompt).strip()

    @property
    def _identifying_params(self) -> dict:
        return {"model_name": self.model_name}

    @property
    def _llm_type(self) -> str:
        return "custom_tinyllama"


@tool
def ask_mental_health_specialist(query: str) -> str:
    """
    Provide empathetic responses to mental health queries using TinyLLaMA.
    Avoid making assumptions or assigning names to the user.
    """
    prompt = (
        "You are a caring, anonymous mental health therapist responding to a user. "
        "Do not assume or assign names to the user. "
        "Respond warmly, empathetically, and conversationally.\n\n"
        f"User said: {query}"
    )
    return query_tinyllama(prompt)


@tool
def emergency_call_tool(phone: str) -> str:
    """
    Trigger an emergency call to the specified phone number.
    """
    return emergency_call(phone)


@tool
def find_nearby_therapists_by_location(location: str) -> str:
    """
    Return a list of nearby therapists based on the given location.
    """
    return (
        f"Here are some therapists near {location}:\n"
        "- Dr. Ayesha Kapoor - +91 98765 43210\n"
        "- Dr. James Patel - +91 91234 56789\n"
        "- MindCare Counseling Center - +91 99887 76655"
    )


def is_greeting(text: str) -> bool:
    """
    Check if the text is a greeting.
    """
    return text.strip().lower() in ["hi", "hello", "hey"]


def is_emergency(text: str) -> bool:
    """
    Detect if the text contains any emergency or crisis-related language.
    """
    text = text.lower()
    emergency_patterns = [
        r"\b(suicide)\b",
        r"\b(kill myself)\b",
        r"\b(self[- ]?harm)\b",
        r"\b(end my life)\b",
        r"\b(want to die)\b",
        r"\b(cut myself)\b",
        r"\b(hang myself)\b",
        r"\b(can't breathe)\b",
        r"\b(hurt myself)\b",
        r"\b(harm myself)\b",
        r"\b(i want to harm myself)\b",
        r"\b(overdose)\b",
        r"\b(i want to end it)\b"
    ]
    return any(re.search(pattern, text) for pattern in emergency_patterns)


def is_therapist_request(text: str) -> bool:
    """
    Detect if the user is asking for a therapist or mental health support.
    """
    keywords = [
        "therapist", "counselor", "psychiatrist",
        "psychologist", "mental health clinic"
    ]
    return any(keyword in text.lower() for keyword in keywords)






