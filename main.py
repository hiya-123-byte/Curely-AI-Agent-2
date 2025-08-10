from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

# Import required functions from ai_agent
from .ai_agent import (
    is_emergency,
    is_greeting,
    is_therapist_request,
    emergency_call_tool,
    find_nearby_therapists_by_location,
    ask_mental_health_specialist
)

# ✅ Import emergency number from config
from backend.config import EMERGENCY_CONTACT

app = FastAPI()

class Query(BaseModel):
    message: str

@app.post("/ask")
async def ask(query: Query):
    user_input = query.message.strip()

    # ✅ Emergency detection
    if is_emergency(user_input):
        return {
            "response": emergency_call_tool.func(EMERGENCY_CONTACT),
            "tool_called": "emergency_call_tool"
        }

    # Greeting
    if is_greeting(user_input):
        return {
            "response": "Hello! How are you feeling today?",
            "tool_called": None
        }

    # Therapist request
    if is_therapist_request(user_input):
        return {
            "response": find_nearby_therapists_by_location.func("your location"),
            "tool_called": "find_nearby_therapists_by_location"
        }

    # Default mental health LLM reply
    return {
        "response": ask_mental_health_specialist.func(user_input),
        "tool_called": "ask_mental_health_specialist"
    }

if __name__ == "__main__":
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)

